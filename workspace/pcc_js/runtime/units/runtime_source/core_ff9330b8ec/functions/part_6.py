# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsNull_15899____123f83af2e = False
def fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state):
    "Generated function: fn_t2p_rt_core_ts_jsNull_15899____123f83af2e"
    global _linked_fn_t2p_rt_core_ts_jsNull_15899____123f83af2e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNull_15899____123f83af2e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNull_15899____123f83af2e = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20 = False
def fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, local_t2p_l68_7c1e8a52bd_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20"
    if not _by_value:
        local_t2p_l68_7c1e8a52bd_0 = local_t2p_l68_7c1e8a52bd_0._value if not local_t2p_l68_7c1e8a52bd_0._state else local_t2p_l68_7c1e8a52bd_0.get()
    global _linked_fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20 = True
    _leaf_result = None
    value_2 = local_t2p_l68_7c1e8a52bd_0
    value_3 = value_2
    value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
    _leaf_result = value_4
    return _leaf_result

_linked_fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_793742a1ec = False
def fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_793742a1ec(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_793742a1ec"
    if not _by_value:
        local_t2p_l77_93acd82ba8_0 = local_t2p_l77_93acd82ba8_0._value if not local_t2p_l77_93acd82ba8_0._state else local_t2p_l77_93acd82ba8_0.get()
        local_t2p_l78_74f2c69a00_1 = local_t2p_l78_74f2c69a00_1._value if not local_t2p_l78_74f2c69a00_1._state else local_t2p_l78_74f2c69a00_1.get()
    global _linked_fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_793742a1ec, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_793742a1ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_793742a1ec = True
    try:
        value_3 = local_t2p_l78_74f2c69a00_1
        value_4 = value_3 == ""
        if value_4:
            value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsFaultObject_17748____9c379c4e9c(state, "t2p: an unproved prototype needs its provider identity", True)
            return value_5
        else:
            pass
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_7 = local_t2p_l77_93acd82ba8_0
        value_8 = _storage._copy_f170232bf178d6(value_7, False)
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_6, value_8, True)
        local_t2p_l79_e582939d8a_9 = value_9
        value_11 = None
        try:
            value_13 = local_t2p_l79_e582939d8a_9
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_12 = value_14
        except PortableFault as value_15:
            value_11 = value_15
            value_12 = None
        value_16 = local_t2p_l78_74f2c69a00_1
        if value_11 is not None:
            raise value_11
        value_12._cell(1).value = value_16
        value_17 = local_t2p_l79_e582939d8a_9
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsIndexedCollection_28249_724c86f9a3 = False
def fn_t2p_rt_core_ts_jsIndexedCollection_28249_724c86f9a3(state, local_t2p_l184_b59a86a168_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsIndexedCollection_28249_724c86f9a3"
    if not _by_value:
        local_t2p_l184_b59a86a168_0 = local_t2p_l184_b59a86a168_0._value if not local_t2p_l184_b59a86a168_0._state else local_t2p_l184_b59a86a168_0.get()
    global _linked_fn_t2p_rt_core_ts_jsIndexedCollection_28249_724c86f9a3, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsIndexedCollection_28249_724c86f9a3:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsIndexedCollection_28249_724c86f9a3 = True
    try:
        value_2 = state.global_t2p_rt_core_ts_indexedCollections_28171__2c642165b1
        value_2 = value_2._value if not value_2._state else value_2.get()
        value_3 = local_t2p_l184_b59a86a168_0
        if not isinstance(value_2, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_2.check(state._heap, value_3, 1, "t2p: invalid weak-table handle")
        value_2.set_entry(value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54 = False
def fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54(state, local_t2p_l356_bd67c8ae33_0, local_t2p_l357_942e417ea2_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54"
    if not _by_value:
        local_t2p_l356_bd67c8ae33_0 = local_t2p_l356_bd67c8ae33_0._value if not local_t2p_l356_bd67c8ae33_0._state else local_t2p_l356_bd67c8ae33_0.get()
        local_t2p_l357_942e417ea2_1 = local_t2p_l357_942e417ea2_1._value if not local_t2p_l357_942e417ea2_1._state else local_t2p_l357_942e417ea2_1.get()
    global _linked_fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54, unit_3d0c4d3b503e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54 = True
    try:
        value_3 = local_t2p_l357_942e417ea2_1
        value_4 = value_3 >= 0.0
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l356_bd67c8ae33_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
            value_9 = value_8 > 0.0
            value_5 = value_9
        if value_5:
            value_10 = local_t2p_l356_bd67c8ae33_0
            value_11 = local_t2p_l357_942e417ea2_1
            value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_wideRead_53920____dd6911182b(state, value_10, value_11, True)
            value_13 = value_12
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_13,))
            return value_14
        else:
            pass
        value_15 = local_t2p_l357_942e417ea2_1
        value_16 = value_15 < 0.0
        if value_16:
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_17 = value_18
        else:
            value_19 = local_t2p_l356_bd67c8ae33_0
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = local_t2p_l356_bd67c8ae33_0
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
            value_28 = local_t2p_l357_942e417ea2_1
            value_29 = value_27 + value_28
            value_30 = value_29
            if math.isnan(value_30):
                value_30 = 0
            elif math.isinf(value_30):
                value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
            else:
                value_30 = int(value_30)
            value_31 = int(value_30) & ((1 << 64) - 1)
            if value_31 < 0 or value_31 >= len(value_24.cells):
                raise PortableFault(1, None)
            value_32 = value_24.cells[value_31]
            value_32 = value_32._value if not value_32._state else value_32.get()
            value_33 = value_32
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_33,))
            value_17 = value_34
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27 = False
def fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27(state, local_t2p_l469_aa49a37ac2_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27"
    if not _by_value:
        local_t2p_l469_aa49a37ac2_0 = local_t2p_l469_aa49a37ac2_0._value if not local_t2p_l469_aa49a37ac2_0._state else local_t2p_l469_aa49a37ac2_0.get()
    global _linked_fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27 = True
    try:
        value_2 = local_t2p_l469_aa49a37ac2_0
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_isIntegral_51758____9264900b58(state, value_2, True)
        value_4 = not (value_3)
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l469_aa49a37ac2_0
            value_7 = value_6 < 0.0
            value_5 = value_7
        value_8 = value_5
        if not value_5:
            value_9 = local_t2p_l469_aa49a37ac2_0
            value_10 = value_9 > 4294967295.0
            value_8 = value_10
        if value_8:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_11, "Invalid array length", True)
            value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_12, True)
            return value_13
        else:
            pass
        value_14 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_14, True)
        value_16 = _Vector([], 0)
        local_t2p_l470_0dc2b312c2_16 = _Cell(value_16)
        value_18 = local_t2p_l470_0dc2b312c2_16
        value_19 = value_18
        value_20 = value_19
        value_21 = _Vector([], 0)
        local_t2p_l471_c83676c4ec_21 = _Cell(value_21)
        value_23 = local_t2p_l471_c83676c4ec_21
        value_24 = value_23
        value_25 = value_24
        value_26 = local_t2p_l469_aa49a37ac2_0
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db(value_26, False, False, False, True)
        local_t2p_l472_0e053d156a_27 = _Cell(value_27)
        value_29 = local_t2p_l472_0e053d156a_27
        value_30 = value_29
        value_31 = value_30
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, (value_20, value_25, value_31,))
        value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_15, value_32, True)
        value_34 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_33, True)
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsArrayLiteralElement_653_a7cab23bda = False
def fn_t2p_rt_core_ts_jsArrayLiteralElement_653_a7cab23bda(state, local_t2p_l482_951451dd01_0, local_t2p_l483_22f2ebc3d5_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArrayLiteralElement_653_a7cab23bda"
    if not _by_value:
        local_t2p_l482_951451dd01_0 = local_t2p_l482_951451dd01_0._value if not local_t2p_l482_951451dd01_0._state else local_t2p_l482_951451dd01_0.get()
        local_t2p_l483_22f2ebc3d5_1 = local_t2p_l483_22f2ebc3d5_1._value if not local_t2p_l483_22f2ebc3d5_1._state else local_t2p_l483_22f2ebc3d5_1.get()
    global _linked_fn_t2p_rt_core_ts_jsArrayLiteralElement_653_a7cab23bda, unit_7b3fe7ddb961, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsArrayLiteralElement_653_a7cab23bda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsArrayLiteralElement_653_a7cab23bda = True
    try:
        value_3 = local_t2p_l482_951451dd01_0
        value_4 = local_t2p_l482_951451dd01_0
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_4, True)
        local_t2p_l484_6f79ce13b2_5 = value_5
        value_7 = local_t2p_l484_6f79ce13b2_5
        value_8 = value_7 == 0.0
        if value_8:
            value_9 = "0"
        else:
            value_10 = local_t2p_l484_6f79ce13b2_5
            value_11 = _t2p_float_text(value_10, 64, "Decimal")
            value_9 = value_11
        value_12 = value_9
        value_13 = "" + value_12
        value_14 = local_t2p_l483_22f2ebc3d5_1
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_3, value_13, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsModuleFunction_71558____6604937d25 = False
def fn_t2p_rt_core_ts_jsModuleFunction_71558____6604937d25(state, local_t2p_l535_ce7ac7303c_0, local_t2p_l536_9efe786c56_1, local_t2p_l537_b6bbef3564_2, local_t2p_l538_5b7157ca52_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsModuleFunction_71558____6604937d25"
    if not _by_value:
        local_t2p_l535_ce7ac7303c_0 = local_t2p_l535_ce7ac7303c_0._value if not local_t2p_l535_ce7ac7303c_0._state else local_t2p_l535_ce7ac7303c_0.get()
        local_t2p_l536_9efe786c56_1 = local_t2p_l536_9efe786c56_1._value if not local_t2p_l536_9efe786c56_1._state else local_t2p_l536_9efe786c56_1.get()
        local_t2p_l537_b6bbef3564_2 = local_t2p_l537_b6bbef3564_2._value if not local_t2p_l537_b6bbef3564_2._state else local_t2p_l537_b6bbef3564_2.get()
        local_t2p_l538_5b7157ca52_3 = local_t2p_l538_5b7157ca52_3._value if not local_t2p_l538_5b7157ca52_3._state else local_t2p_l538_5b7157ca52_3.get()
    global _linked_fn_t2p_rt_core_ts_jsModuleFunction_71558____6604937d25, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsModuleFunction_71558____6604937d25:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsModuleFunction_71558____6604937d25 = True
    try:
        value_5 = state.global_t2p_rt_core_ts_moduleFunctionNames_71291_b27ea92ace
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = local_t2p_l535_ce7ac7303c_0
        value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_5, value_6, True)
        local_t2p_l539_8d81df9e6d_7 = value_7
        value_9 = local_t2p_l539_8d81df9e6d_7
        value_10 = value_9 >= 0.0
        if value_10:
            value_11 = state.global_t2p_rt_core_ts_moduleFunctionValues_7135_fd222a04d0
            value_11 = value_11._value if not value_11._state else value_11.get()
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = local_t2p_l539_8d81df9e6d_7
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
            value_16 = value_12.cells[value_15]
            value_16 = value_16._value if not value_16._state else value_16.get()
            return value_16
        else:
            pass
        value_17 = local_t2p_l536_9efe786c56_1
        value_18 = local_t2p_l538_5b7157ca52_3
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, value_17, value_18, True)
        local_t2p_l540_bee0969299_19 = value_19
        value_21 = local_t2p_l540_bee0969299_19
        value_22 = value_21.tag
        value_23 = value_22 == 7
        if value_23:
            value_24 = local_t2p_l540_bee0969299_19
            if value_24.tag != 7:
                raise PortableFault(1, None)
            value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
            value_26 = local_t2p_l537_b6bbef3564_2
            value_27 = value_26
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_25, "length", value_28, False, False, True, True)
        else:
            pass
        value_30 = state.global_t2p_rt_core_ts_moduleFunctionNames_71291_b27ea92ace
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = local_t2p_l535_ce7ac7303c_0
        value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c(state, value_30, value_31, True)
        value_33 = state.global_t2p_rt_core_ts_moduleFunctionValues_7135_fd222a04d0
        value_33 = value_33._value if not value_33._state else value_33.get()
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = local_t2p_l540_bee0969299_19
        value_36 = value_34.capacity
        try:
            value_34.cells.append(_Cell(value_35))
            value_37 = len(value_34.cells)
            value_34.capacity = value_36 if value_37 <= value_36 else max(value_37, max(1, value_36 * 2))
            if value_34.capacity != value_36:
                value_34.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_38 = local_t2p_l540_bee0969299_19
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_functionHasInstance_10118_7fe97f9d6e = False
def fn_t2p_rt_core_ts_functionHasInstance_10118_7fe97f9d6e(state, local_t2p_l778_53aa33fb10_0, local_t2p_l779_c8c1da2317_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_functionHasInstance_10118_7fe97f9d6e"
    if not _by_value:
        local_t2p_l778_53aa33fb10_0 = local_t2p_l778_53aa33fb10_0._value if not local_t2p_l778_53aa33fb10_0._state else local_t2p_l778_53aa33fb10_0.get()
        local_t2p_l779_c8c1da2317_1 = local_t2p_l779_c8c1da2317_1._value if not local_t2p_l779_c8c1da2317_1._state else local_t2p_l779_c8c1da2317_1.get()
    global _linked_fn_t2p_rt_core_ts_functionHasInstance_10118_7fe97f9d6e, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_functionHasInstance_10118_7fe97f9d6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_functionHasInstance_10118_7fe97f9d6e = True
    try:
        value_3 = local_t2p_l778_53aa33fb10_0
        value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_3, True)
        value_5 = not (value_4)
        if value_5:
            value_6 = False
            value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_6,))
            return value_7
        else:
            pass
        value_8 = local_t2p_l779_c8c1da2317_1
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = local_t2p_l778_53aa33fb10_0
        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_ordinaryInstanceOf_101376_f49750cc91(state, value_9, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1 = False
def fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1(state, local_t2p_l798_4cfe301086_0, local_t2p_l799_63244c57b8_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1"
    if not _by_value:
        local_t2p_l798_4cfe301086_0 = local_t2p_l798_4cfe301086_0._value if not local_t2p_l798_4cfe301086_0._state else local_t2p_l798_4cfe301086_0.get()
        local_t2p_l799_63244c57b8_1 = local_t2p_l799_63244c57b8_1._value if not local_t2p_l799_63244c57b8_1._state else local_t2p_l799_63244c57b8_1.get()
    global _linked_fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1 = True
    try:
        value_3 = local_t2p_l798_4cfe301086_0
        value_4 = local_t2p_l799_63244c57b8_1
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsErrorInitialize_104107__f689a5039a(state, value_3, value_4, True)
        value_6 = local_t2p_l798_4cfe301086_0
        value_7 = value_6.tag
        value_8 = value_7 == 7
        if value_8:
            value_9 = local_t2p_l798_4cfe301086_0
            if value_9.tag != 7:
                raise PortableFault(1, None)
            value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
            value_11 = local_t2p_l798_4cfe301086_0
            value_12 = _Vector([], 0)
            local_t2p_l800_01416cdfca_12 = _Cell(value_12)
            value_14 = local_t2p_l800_01416cdfca_12
            value_15 = value_14
            value_16 = _Cell(value_15)
            value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517(state, value_11, value_16, True)
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_installErrorStack_108939__c6428cc8b7(state, value_10, value_17, True)
            value_19 = local_t2p_l798_4cfe301086_0
            if value_19.tag != 7:
                raise PortableFault(1, None)
            value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
            value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_20, "Error.instance", True)
        else:
            pass
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327 = False
def fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state):
    "Generated function: fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327"
    global _linked_fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 1
        if value_3:
            value_4 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590
            value_4 = value_4._value if not value_4._state else value_4.get()
            if value_4.tag != 1:
                raise PortableFault(1, None)
            value_5 = (value_4._payload[0] if type(value_4._payload) is tuple else value_4._payload[0].get())
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5.invoke("SyntaxError")
            return value_6
        else:
            pass
        value_7 = state.global_t2p_rt_core_ts_syntaxErrorClassCache_147_360e282f8e
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = value_7.tag
        value_9 = value_8 == 0
        if value_9:
            value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb(state, "SyntaxError", True)
            state.global_t2p_rt_core_ts_syntaxErrorClassCache_147_360e282f8e.value = value_10
        else:
            pass
        value_11 = state.global_t2p_rt_core_ts_syntaxErrorClassCache_147_360e282f8e
        value_11 = value_11._value if not value_11._state else value_11.get()
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee = False
def fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, local_t2p_l871_93477ab4a2_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee"
    if not _by_value:
        local_t2p_l871_93477ab4a2_0 = local_t2p_l871_93477ab4a2_0._value if not local_t2p_l871_93477ab4a2_0._state else local_t2p_l871_93477ab4a2_0.get()
    global _linked_fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee, unit_8bbb157562b1, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee = True
    try:
        value_2 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445(state)
        value_3 = local_t2p_l871_93477ab4a2_0
        value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_2, value_3, True)
        value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_4, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392 = False
def fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, local_t2p_l885_4a798794b6_0, local_t2p_l886_1e2d09f06c_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392"
    if not _by_value:
        local_t2p_l885_4a798794b6_0 = local_t2p_l885_4a798794b6_0._value if not local_t2p_l885_4a798794b6_0._state else local_t2p_l885_4a798794b6_0.get()
        local_t2p_l886_1e2d09f06c_1 = local_t2p_l886_1e2d09f06c_1._value if not local_t2p_l886_1e2d09f06c_1._state else local_t2p_l886_1e2d09f06c_1.get()
    global _linked_fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392 = True
    try:
        value_3 = local_t2p_l885_4a798794b6_0
        value_4 = local_t2p_l886_1e2d09f06c_1
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPrimitiveEqual_116942___1296138085(state, value_3, value_4, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663 = False
def fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663(state, local_t2p_l908_7db36b2428_0, local_t2p_l909_909fbe256a_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663"
    if not _by_value:
        local_t2p_l909_909fbe256a_1 = local_t2p_l909_909fbe256a_1._value if not local_t2p_l909_909fbe256a_1._state else local_t2p_l909_909fbe256a_1.get()
    global _linked_fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663, unit_51fda80c043a, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663 = True
    try:
        value_3 = local_t2p_l909_909fbe256a_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l910_a5cac83124_4 = value_4
        value_6 = local_t2p_l910_a5cac83124_4
        value_7 = value_6.tag
        value_8 = value_7 != 6
        if value_8:
            value_9 = local_t2p_l910_a5cac83124_4
            value_10 = value_9.tag
            value_11 = value_10 == 7
            if value_11:
                value_12 = "#<Object>"
            else:
                value_13 = local_t2p_l910_a5cac83124_4
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_13, True)
                value_12 = value_14
            local_t2p_l911_219720eed0_14 = value_12
            value_16 = local_t2p_l910_a5cac83124_4
            value_17 = value_16.tag
            value_18 = value_17 == 7
            if value_18:
                value_19 = local_t2p_l910_a5cac83124_4
                if value_19.tag != 7:
                    raise PortableFault(1, None)
                value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[6].get() if value_21._addressed & (1 << 6) else value_21._fields[6])
                value_23 = _storage._copy_f170232bf178d6(value_22, False)
                local_t2p_l912_0f23a44815_23 = value_23
                value_25 = local_t2p_l910_a5cac83124_4
                if value_25.tag != 7:
                    raise PortableFault(1, None)
                value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
                value_27 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558
                value_27 = value_27._value if not value_27._state else value_27.get()
                value_28 = _reference_identity(value_26) == _reference_identity(value_27)
                value_29 = value_28
                if not value_28:
                    value_30 = local_t2p_l912_0f23a44815_23
                    value_31 = _storage._read_tag_f170232bf178d6(value_30, None)
                    value_32 = value_31 == 21
                    value_33 = value_32
                    if value_32:
                        value_34 = local_t2p_l912_0f23a44815_23
                        if value_34.tag != 21:
                            raise PortableFault(1, None)
                        value_35 = (value_34._payload[0] if type(value_34._payload) is tuple else value_34._payload[0].get())
                        value_36 = value_35.tag
                        value_37 = value_36 == 6
                        value_33 = value_37
                    value_29 = value_33
                if value_29:
                    local_t2p_l911_219720eed0_14 = "[object Symbol]"
                else:
                    pass
            else:
                pass
            value_38 = local_t2p_l911_219720eed0_14
            value_39 = value_38 + " is not a symbol"
            value_40 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_39, True)
            return value_40
        else:
            pass
        local_t2p_l913_fad8ad5d81_40 = 0.0
        while True:
            value_42 = local_t2p_l913_fad8ad5d81_40
            value_43 = state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b
            value_43 = value_43._value if not value_43._state else value_43.get()
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_45 = len(value_44.cells)
            value_46 = int(value_45) & ((1 << 64) - 1)
            value_47 = float(value_46)
            value_48 = value_42 < value_47
            value_49 = value_48
            if not value_49:
                break
            try:
                value_50 = state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b
                value_50 = value_50._value if not value_50._state else value_50.get()
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = local_t2p_l913_fad8ad5d81_40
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
                value_55 = value_51.cells[value_54]
                value_55 = value_55._value if not value_55._state else value_55.get()
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                value_58 = local_t2p_l910_a5cac83124_4
                value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_57, value_58, True)
                if value_59:
                    value_60 = state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b
                    value_60 = value_60._value if not value_60._state else value_60.get()
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_62 = local_t2p_l913_fad8ad5d81_40
                    value_63 = value_62
                    if math.isnan(value_63):
                        value_63 = 0
                    elif math.isinf(value_63):
                        value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                    else:
                        value_63 = int(value_63)
                    value_64 = int(value_63) & ((1 << 64) - 1)
                    if value_64 < 0 or value_64 >= len(value_61.cells):
                        raise PortableFault(1, None)
                    value_65 = value_61.cells[value_64]
                    value_65 = value_65._value if not value_65._state else value_65.get()
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65._value if not value_65._state else value_65.get()
                    value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                    value_68 = value_67
                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                    return value_69
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_70 = local_t2p_l913_fad8ad5d81_40
                value_71 = value_70 + 1.0
                local_t2p_l913_fad8ad5d81_40 = value_71
            except _Continue:
                continue
            except _Break:
                break
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_72
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755 = False
def fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755(state, local_t2p_l941_c4eb588b19_0, local_t2p_l942_ac09700e8a_1, local_t2p_l943_4bfd2f2df0_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755"
    if not _by_value:
        local_t2p_l941_c4eb588b19_0 = local_t2p_l941_c4eb588b19_0._value if not local_t2p_l941_c4eb588b19_0._state else local_t2p_l941_c4eb588b19_0.get()
        local_t2p_l942_ac09700e8a_1 = local_t2p_l942_ac09700e8a_1._value if not local_t2p_l942_ac09700e8a_1._state else local_t2p_l942_ac09700e8a_1.get()
        local_t2p_l943_4bfd2f2df0_2 = local_t2p_l943_4bfd2f2df0_2._value if not local_t2p_l943_4bfd2f2df0_2._state else local_t2p_l943_4bfd2f2df0_2.get()
    global _linked_fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755 = True
    try:
        value_4 = local_t2p_l941_c4eb588b19_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            value_7 = local_t2p_l941_c4eb588b19_0
            return value_7
        else:
            pass
        value_8 = local_t2p_l941_c4eb588b19_0
        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toPrimitive", True)
        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_8, value_9, True)
        local_t2p_l944_216d3a158f_10 = value_10
        value_12 = local_t2p_l944_216d3a158f_10
        value_13 = value_12.tag
        value_14 = value_13 != 0
        value_15 = value_14
        if value_14:
            value_16 = local_t2p_l944_216d3a158f_10
            value_17 = value_16.tag
            value_18 = value_17 != 1
            value_15 = value_18
        if value_15:
            value_19 = local_t2p_l944_216d3a158f_10
            value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_19, True)
            value_21 = not (value_20)
            if value_21:
                value_22 = local_t2p_l943_4bfd2f2df0_2
                value_23 = local_t2p_l944_216d3a158f_10
                value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0(state, value_23, True)
                value_25 = value_22 + value_24
                value_26 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_25, True)
                return value_26
            else:
                pass
            value_27 = local_t2p_l944_216d3a158f_10
            value_28 = local_t2p_l941_c4eb588b19_0
            value_29 = local_t2p_l942_ac09700e8a_1
            value_30 = value_29
            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
            value_32 = _Cell(value_31)
            value_33 = _Vector([value_32], 1)
            local_t2p_l945_8ae1cd3c16_33 = _Cell(value_33)
            value_35 = local_t2p_l945_8ae1cd3c16_33
            value_36 = value_35
            value_37 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_27, value_28, value_36, True)
            local_t2p_l946_98d75d0a2a_37 = value_37
            value_39 = local_t2p_l946_98d75d0a2a_37
            value_40 = value_39.tag
            value_41 = value_40 != 7
            if value_41:
                value_42 = local_t2p_l946_98d75d0a2a_37
                return value_42
            else:
                pass
            value_43 = local_t2p_l943_4bfd2f2df0_2
            value_44 = value_43 + "Cannot convert object to primitive value"
            value_45 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_44, True)
            return value_45
        else:
            pass
        value_46 = local_t2p_l941_c4eb588b19_0
        value_47 = local_t2p_l942_ac09700e8a_1
        value_48 = value_47 == "string"
        value_49 = local_t2p_l943_4bfd2f2df0_2
        value_50 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_ordinaryPrimitive_372447__62bfabb4bd(state, value_46, value_48, value_49, True)
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c = False
def fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c(state, local_t2p_l1002_a29de88e82_0, local_t2p_l1003_db9667e87b_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c"
    if not _by_value:
        local_t2p_l1003_db9667e87b_1 = local_t2p_l1003_db9667e87b_1._value if not local_t2p_l1003_db9667e87b_1._state else local_t2p_l1003_db9667e87b_1.get()
    global _linked_fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c = True
    try:
        value_3 = local_t2p_l1003_db9667e87b_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_4, True)
        value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0(state, value_5, False, True)
        local_t2p_l1004_c427ada3bf_6 = value_6
        value_8 = _Vector([], 0)
        local_t2p_l1005_b9cccd6e93_8 = _Cell(value_8)
        value_10 = local_t2p_l1005_b9cccd6e93_8
        value_11 = value_10
        local_t2p_l1006_14395d4aad_11 = value_11
        local_t2p_l1007_cf393ce8a8_12 = 0.0
        while True:
            value_14 = local_t2p_l1007_cf393ce8a8_12
            value_15 = local_t2p_l1004_c427ada3bf_6
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = len(value_16.cells)
            value_18 = int(value_17) & ((1 << 64) - 1)
            value_19 = float(value_18)
            value_20 = value_14 < value_19
            value_21 = value_20
            if not value_21:
                break
            try:
                value_22 = local_t2p_l1006_14395d4aad_11
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l1004_c427ada3bf_6
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l1007_cf393ce8a8_12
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
                value_29 = value_25.cells[value_28]
                value_29 = value_29._value if not value_29._state else value_29.get()
                value_30 = value_29
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                value_32 = value_23.capacity
                try:
                    value_23.cells.append(_Cell(value_31))
                    value_33 = len(value_23.cells)
                    value_23.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                    if value_23.capacity != value_32:
                        value_23.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_34 = local_t2p_l1007_cf393ce8a8_12
                value_35 = value_34 + 1.0
                local_t2p_l1007_cf393ce8a8_12 = value_35
            except _Continue:
                continue
            except _Break:
                break
        value_36 = local_t2p_l1006_14395d4aad_11
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_36, True)
        return value_37
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22 = False
def fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, local_t2p_l1038_e517f62b16_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22"
    if not _by_value:
        local_t2p_l1038_e517f62b16_0 = local_t2p_l1038_e517f62b16_0._value if not local_t2p_l1038_e517f62b16_0._state else local_t2p_l1038_e517f62b16_0.get()
    global _linked_fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22 = True
    try:
        value_2 = local_t2p_l1038_e517f62b16_0
        value_3 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_2, True)
        local_t2p_l1039_1785849b0e_3 = value_3
        value_5 = local_t2p_l1039_1785849b0e_3
        value_6 = local_t2p_l1039_1785849b0e_3
        value_7 = value_5 != value_6
        if value_7:
            return 0.0
        else:
            pass
        value_8 = local_t2p_l1039_1785849b0e_3
        if 0.0 == 0.0:
            value_9 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
        else:
            value_9 = 1.0 / 0.0
        value_10 = value_8 == value_9
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l1039_1785849b0e_3
            value_13 = -(1.0)
            if 0.0 == 0.0:
                value_14 = float('nan') if value_13 == 0.0 or math.isnan(value_13) else math.copysign(float('inf'), value_13 * math.copysign(1.0, 0.0))
            else:
                value_14 = value_13 / 0.0
            value_15 = value_12 == value_14
            value_11 = value_15
        if value_11:
            value_16 = local_t2p_l1039_1785849b0e_3
            return value_16
        else:
            pass
        value_17 = local_t2p_l1039_1785849b0e_3
        value_18 = local_t2p_l1039_1785849b0e_3
        if 1.0 == 0.0:
            value_19 = float('nan')
        else:
            try:
                value_19 = math.fmod(value_18, 1.0)
            except ValueError:
                value_19 = float('nan')
        value_20 = value_17 - value_19
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintMake_149746____d010365a96 = False
def fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, local_t2p_l1150_5c304d2740_0, local_t2p_l1151_df4acaaa09_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_bigintMake_149746____d010365a96"
    if not _by_value:
        local_t2p_l1150_5c304d2740_0 = local_t2p_l1150_5c304d2740_0._value if not local_t2p_l1150_5c304d2740_0._state else local_t2p_l1150_5c304d2740_0.get()
        local_t2p_l1151_df4acaaa09_1 = local_t2p_l1151_df4acaaa09_1._value if not local_t2p_l1151_df4acaaa09_1._state else local_t2p_l1151_df4acaaa09_1.get()
    global _linked_fn_t2p_rt_core_ts_bigintMake_149746____d010365a96, unit_524762336638, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_bigintMake_149746____d010365a96:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_bigintMake_149746____d010365a96 = True
    try:
        value_3 = local_t2p_l1150_5c304d2740_0
        value_4 = local_t2p_l1151_df4acaaa09_1
        value_5 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magToDigits_2296_98ad26e891(state, value_4, 10.0, True)
        value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintFromDigits_139385___cee58eaf79(state, value_3, value_5, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce = False
def fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce(state, local_t2p_l1154_e0e91b4285_0, local_t2p_l1155_4e1c5f6b6a_1, local_t2p_l1156_b2736ff5fa_2, local_t2p_l1157_6c11c070c5_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce"
    if not _by_value:
        local_t2p_l1154_e0e91b4285_0 = local_t2p_l1154_e0e91b4285_0._value if not local_t2p_l1154_e0e91b4285_0._state else local_t2p_l1154_e0e91b4285_0.get()
        local_t2p_l1155_4e1c5f6b6a_1 = local_t2p_l1155_4e1c5f6b6a_1._value if not local_t2p_l1155_4e1c5f6b6a_1._state else local_t2p_l1155_4e1c5f6b6a_1.get()
        local_t2p_l1156_b2736ff5fa_2 = local_t2p_l1156_b2736ff5fa_2._value if not local_t2p_l1156_b2736ff5fa_2._state else local_t2p_l1156_b2736ff5fa_2.get()
        local_t2p_l1157_6c11c070c5_3 = local_t2p_l1157_6c11c070c5_3._value if not local_t2p_l1157_6c11c070c5_3._state else local_t2p_l1157_6c11c070c5_3.get()
    global _linked_fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce, unit_524762336638, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce = True
    try:
        value_5 = local_t2p_l1155_4e1c5f6b6a_1
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = len(value_6.cells)
        value_8 = int(value_7) & ((1 << 64) - 1)
        value_9 = float(value_8)
        value_10 = value_9 == 0.0
        if value_10:
            value_11 = local_t2p_l1156_b2736ff5fa_2
            value_12 = local_t2p_l1157_6c11c070c5_3
            value_13 = fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_11, value_12, True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l1157_6c11c070c5_3
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = len(value_15.cells)
        value_17 = int(value_16) & ((1 << 64) - 1)
        value_18 = float(value_17)
        value_19 = value_18 == 0.0
        if value_19:
            value_20 = local_t2p_l1154_e0e91b4285_0
            value_21 = local_t2p_l1155_4e1c5f6b6a_1
            value_22 = fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_20, value_21, True)
            return value_22
        else:
            pass
        value_23 = local_t2p_l1154_e0e91b4285_0
        value_24 = local_t2p_l1156_b2736ff5fa_2
        value_25 = value_23 == value_24
        if value_25:
            value_26 = local_t2p_l1155_4e1c5f6b6a_1
            value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_digits64_149884____3f83515717(state, value_26, True)
            local_t2p_l1158_8d21511e14_27 = value_27
            value_29 = local_t2p_l1157_6c11c070c5_3
            value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_digits64_149884____3f83515717(state, value_29, True)
            local_t2p_l1159_12f04476ea_30 = value_30
            value_32 = local_t2p_l1158_8d21511e14_27
            value_33 = local_t2p_l1159_12f04476ea_30
            value_34 = value_32 > value_33
            if value_34:
                value_36 = local_t2p_l1158_8d21511e14_27
                value_35 = value_36
            else:
                value_37 = local_t2p_l1159_12f04476ea_30
                value_35 = value_37
            value_38 = value_35 + 1.0
            value_39 = state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__1f5d2e0577
            value_39 = value_39._value if not value_39._state else value_39.get()
            value_40 = value_38 > value_39
            if value_40:
                value_41 = unit_de618a50001c.fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37(state)
                return value_41
            else:
                pass
            value_42 = local_t2p_l1154_e0e91b4285_0
            value_43 = local_t2p_l1155_4e1c5f6b6a_1
            value_44 = local_t2p_l1157_6c11c070c5_3
            value_45 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magAdd_3331____1ff7b303bb(state, value_43, value_44, True)
            value_46 = fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_42, value_45, True)
            return value_46
        else:
            pass
        value_47 = local_t2p_l1155_4e1c5f6b6a_1
        value_48 = local_t2p_l1157_6c11c070c5_3
        value_49 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, value_47, value_48, True)
        local_t2p_l1160_6c8c034605_49 = value_49
        value_51 = local_t2p_l1160_6c8c034605_49
        value_52 = value_51 == 0.0
        if value_52:
            value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c(state)
            return value_53
        else:
            pass
        value_54 = local_t2p_l1160_6c8c034605_49
        value_55 = value_54 > 0.0
        if value_55:
            value_57 = local_t2p_l1154_e0e91b4285_0
            value_58 = local_t2p_l1155_4e1c5f6b6a_1
            value_59 = local_t2p_l1157_6c11c070c5_3
            value_60 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magSub_3760____c5cc2fe9e2(state, value_58, value_59, True)
            value_61 = fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_57, value_60, True)
            value_56 = value_61
        else:
            value_62 = local_t2p_l1156_b2736ff5fa_2
            value_63 = local_t2p_l1157_6c11c070c5_3
            value_64 = local_t2p_l1155_4e1c5f6b6a_1
            value_65 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magSub_3760____c5cc2fe9e2(state, value_63, value_64, True)
            value_66 = fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_62, value_65, True)
            value_56 = value_66
        return value_56
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_wellFormedText_160319____a7f5550946 = False
def fn_t2p_rt_core_ts_wellFormedText_160319____a7f5550946(state, local_t2p_l1249_20ebb28f4c_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_wellFormedText_160319____a7f5550946"
    if not _by_value:
        local_t2p_l1249_20ebb28f4c_0 = local_t2p_l1249_20ebb28f4c_0._value if not local_t2p_l1249_20ebb28f4c_0._state else local_t2p_l1249_20ebb28f4c_0.get()
    global _linked_fn_t2p_rt_core_ts_wellFormedText_160319____a7f5550946, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_wellFormedText_160319____a7f5550946:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_wellFormedText_160319____a7f5550946 = True
    try:
        local_t2p_l1250_b33f2a40c3_1 = 0.0
        while True:
            value_3 = local_t2p_l1250_b33f2a40c3_1
            value_4 = local_t2p_l1249_20ebb28f4c_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_6 = len(value_5.cells)
            value_7 = int(value_6) & ((1 << 64) - 1)
            value_8 = float(value_7)
            value_9 = value_3 < value_8
            value_10 = value_9
            if not value_10:
                break
            try:
                value_11 = local_t2p_l1249_20ebb28f4c_0
                value_12 = local_t2p_l1250_b33f2a40c3_1
                value_13 = local_t2p_l1249_20ebb28f4c_0
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = len(value_14.cells)
                value_16 = int(value_15) & ((1 << 64) - 1)
                value_17 = float(value_16)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_unpaired_160080____39e68c669e(state, value_11, value_12, value_17, True)
                if value_18:
                    value_19 = None
                    try:
                        value_21 = local_t2p_l1249_20ebb28f4c_0
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21._value if not value_21._state else value_21.get()
                        value_20 = value_22
                    except PortableFault as value_23:
                        value_19 = value_23
                        value_20 = None
                    value_24 = local_t2p_l1250_b33f2a40c3_1
                    value_25 = value_24
                    if math.isnan(value_25):
                        value_25 = 0
                    elif math.isinf(value_25):
                        value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                    else:
                        value_25 = int(value_25)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    if value_19 is not None:
                        raise value_19
                    if value_26 < 0 or value_26 >= len(value_20.cells):
                        raise PortableFault(1, None)
                    value_20.cells[value_26].value = 65533.0
                else:
                    value_27 = local_t2p_l1249_20ebb28f4c_0
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = local_t2p_l1250_b33f2a40c3_1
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
                    value_32 = value_28.cells[value_31]
                    value_32 = value_32._value if not value_32._state else value_32.get()
                    value_33 = value_32 >= 55296.0
                    value_34 = value_33
                    if value_33:
                        value_35 = local_t2p_l1249_20ebb28f4c_0
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35._value if not value_35._state else value_35.get()
                        value_37 = local_t2p_l1250_b33f2a40c3_1
                        value_38 = value_37
                        if math.isnan(value_38):
                            value_38 = 0
                        elif math.isinf(value_38):
                            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                        else:
                            value_38 = int(value_38)
                        value_39 = int(value_38) & ((1 << 64) - 1)
                        if value_39 < 0 or value_39 >= len(value_36.cells):
                            raise PortableFault(1, None)
                        value_40 = value_36.cells[value_39]
                        value_40 = value_40._value if not value_40._state else value_40.get()
                        value_41 = value_40 <= 56319.0
                        value_34 = value_41
                    if value_34:
                        value_42 = local_t2p_l1250_b33f2a40c3_1
                        value_43 = value_42 + 1.0
                        local_t2p_l1250_b33f2a40c3_1 = value_43
                    else:
                        pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_44 = local_t2p_l1250_b33f2a40c3_1
                value_45 = value_44 + 1.0
                local_t2p_l1250_b33f2a40c3_1 = value_45
            except _Continue:
                continue
            except _Break:
                break
        value_46 = local_t2p_l1249_20ebb28f4c_0
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = 0.0
        if math.isnan(value_48):
            value_48 = 0
        elif math.isinf(value_48):
            value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
        else:
            value_48 = int(value_48)
        value_49 = int(value_48) & ((1 << 64) - 1)
        value_50 = local_t2p_l1249_20ebb28f4c_0
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = len(value_51.cells)
        value_53 = int(value_52) & ((1 << 64) - 1)
        value_54 = float(value_53)
        value_55 = value_54
        if math.isnan(value_55):
            value_55 = 0
        elif math.isinf(value_55):
            value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
        else:
            value_55 = int(value_55)
        value_56 = int(value_55) & ((1 << 64) - 1)
        if value_49 < 0 or value_56 < value_49 or value_56 > len(value_47.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_57 = bytearray()
        for value_58 in range(value_49, value_56):
            value_59 = value_47.cells[value_58]
            value_59 = value_59._value if not value_59._state else value_59.get()
            if not (0 <= value_59 <= 65535) or int(value_59) != value_59:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_60 = int(value_59)
            value_57.append(value_60 & 255)
            value_57.append(value_60 >> 8)
        try:
            value_61 = value_57.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        return value_61
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e(state, local_t2p_l1260_54ede439a7_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e"
    if not _by_value:
        local_t2p_l1260_54ede439a7_0 = local_t2p_l1260_54ede439a7_0._value if not local_t2p_l1260_54ede439a7_0._state else local_t2p_l1260_54ede439a7_0.get()
    _leaf_result = None
    value_2 = local_t2p_l1260_54ede439a7_0
    value_3 = len(value_2.encode('utf-16-le')) // 2
    value_4 = int(value_3) & ((1 << 64) - 1)
    value_5 = float(value_4)
    _leaf_result = value_5
    return _leaf_result

_linked_fn_t2p_rt_core_ts_jsStringIndex_162697____c0837ad33c = False
def fn_t2p_rt_core_ts_jsStringIndex_162697____c0837ad33c(state, local_t2p_l1266_4b898b4f34_0, local_t2p_l1267_d33e6ac9cb_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsStringIndex_162697____c0837ad33c"
    if not _by_value:
        local_t2p_l1266_4b898b4f34_0 = local_t2p_l1266_4b898b4f34_0._value if not local_t2p_l1266_4b898b4f34_0._state else local_t2p_l1266_4b898b4f34_0.get()
        local_t2p_l1267_d33e6ac9cb_1 = local_t2p_l1267_d33e6ac9cb_1._value if not local_t2p_l1267_d33e6ac9cb_1._state else local_t2p_l1267_d33e6ac9cb_1.get()
    global _linked_fn_t2p_rt_core_ts_jsStringIndex_162697____c0837ad33c, unit_73e301235121, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsStringIndex_162697____c0837ad33c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsStringIndex_162697____c0837ad33c = True
    try:
        value_3 = local_t2p_l1266_4b898b4f34_0
        value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_readUnits_162217____5c2dc0bcc1(state, value_3, True)
        local_t2p_l1268_099379b84d_4 = value_4
        value_6 = local_t2p_l1267_d33e6ac9cb_1
        value_7 = value_6 < 0.0
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l1267_d33e6ac9cb_1
            value_10 = local_t2p_l1268_099379b84d_4
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = len(value_11.cells)
            value_13 = int(value_12) & ((1 << 64) - 1)
            value_14 = float(value_13)
            value_15 = value_9 >= value_14
            value_8 = value_15
        value_16 = value_8
        if not value_8:
            value_17 = local_t2p_l1267_d33e6ac9cb_1
            value_18 = unit_73e301235121.fn_t2p_rt_core_ts_isIntegral_51758____9264900b58(state, value_17, True)
            value_19 = not (value_18)
            value_16 = value_19
        if value_16:
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_20
        else:
            pass
        value_21 = local_t2p_l1268_099379b84d_4
        value_22 = local_t2p_l1267_d33e6ac9cb_1
        value_23 = local_t2p_l1267_d33e6ac9cb_1
        value_24 = value_23 + 1.0
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_21, value_22, value_24, True)
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_replaceUnits_176448____21cf11f98e = False
def fn_t2p_rt_core_ts_replaceUnits_176448____21cf11f98e(state, local_t2p_l1458_85e10000f8_0, local_t2p_l1459_5bea5bb229_1, local_t2p_l1460_7bb92ece33_2, local_t2p_l1461_aebc4dd60f_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_replaceUnits_176448____21cf11f98e"
    if not _by_value:
        local_t2p_l1458_85e10000f8_0 = local_t2p_l1458_85e10000f8_0._value if not local_t2p_l1458_85e10000f8_0._state else local_t2p_l1458_85e10000f8_0.get()
        local_t2p_l1459_5bea5bb229_1 = local_t2p_l1459_5bea5bb229_1._value if not local_t2p_l1459_5bea5bb229_1._state else local_t2p_l1459_5bea5bb229_1.get()
        local_t2p_l1460_7bb92ece33_2 = local_t2p_l1460_7bb92ece33_2._value if not local_t2p_l1460_7bb92ece33_2._state else local_t2p_l1460_7bb92ece33_2.get()
        local_t2p_l1461_aebc4dd60f_3 = local_t2p_l1461_aebc4dd60f_3._value if not local_t2p_l1461_aebc4dd60f_3._state else local_t2p_l1461_aebc4dd60f_3.get()
    global _linked_fn_t2p_rt_core_ts_replaceUnits_176448____21cf11f98e, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_replaceUnits_176448____21cf11f98e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_replaceUnits_176448____21cf11f98e = True
    try:
        value_5 = local_t2p_l1458_85e10000f8_0
        value_6 = local_t2p_l1460_7bb92ece33_2
        value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_5, value_6, True)
        local_t2p_l1462_2b7c72c32e_7 = value_7
        value_9 = local_t2p_l1459_5bea5bb229_1
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 0.0, True)
        local_t2p_l1463_1d138152f1_10 = value_10
        value_12 = local_t2p_l1462_2b7c72c32e_7
        value_13 = value_12.encode('utf-16-le')
        def value_14(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_15 = value_14(value_13)
        local_t2p_l1464_3128207296_15 = _Cell(value_15)
        value_17 = local_t2p_l1464_3128207296_15
        value_18 = value_17
        local_t2p_l1465_f4a0fcda21_18 = value_18
        value_20 = local_t2p_l1463_1d138152f1_10
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_20, True)
        value_22 = value_21.encode('utf-16-le')
        def value_23(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_24 = value_23(value_22)
        local_t2p_l1466_d158c475a8_24 = _Cell(value_24)
        value_26 = local_t2p_l1466_d158c475a8_24
        value_27 = value_26
        local_t2p_l1467_43e691ddd3_27 = value_27
        value_29 = local_t2p_l1459_5bea5bb229_1
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_29, 1.0, True)
        local_t2p_l1468_99361554e0_30 = value_30
        value_32 = local_t2p_l1468_99361554e0_30
        value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_32, True)
        local_t2p_l1469_c888454b4f_33 = value_33
        value_35 = _Vector([], 0)
        local_t2p_l1470_f9526dd42e_35 = _Cell(value_35)
        value_37 = local_t2p_l1470_f9526dd42e_35
        value_38 = value_37
        local_t2p_l1471_c1b24d0379_38 = _Cell(value_38)
        value_40 = local_t2p_l1469_c888454b4f_33
        value_41 = not (value_40)
        if value_41:
            value_42 = local_t2p_l1468_99361554e0_30
            value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_42, True)
            value_44 = value_43.encode('utf-16-le')
            def value_45(raw):
                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
            value_46 = value_45(value_44)
            local_t2p_l1472_3e9a4efca9_46 = _Cell(value_46)
            value_48 = local_t2p_l1472_3e9a4efca9_46
            value_49 = value_48
            local_t2p_l1471_c1b24d0379_38._value = value_49
            local_t2p_l1471_c1b24d0379_38._state = 0
        else:
            pass
        value_50 = _Vector([], 0)
        local_t2p_l1473_33b15d7068_50 = _Cell(value_50)
        value_52 = local_t2p_l1473_33b15d7068_50
        value_53 = value_52
        local_t2p_l1474_7692a397d6_53 = value_53
        value_55 = local_t2p_l1467_43e691ddd3_27
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = len(value_56.cells)
        value_58 = int(value_57) & ((1 << 64) - 1)
        value_59 = float(value_58)
        value_60 = value_59 > 0.0
        if value_60:
            value_62 = local_t2p_l1467_43e691ddd3_27
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_64 = len(value_63.cells)
            value_65 = int(value_64) & ((1 << 64) - 1)
            value_66 = float(value_65)
            value_61 = value_66
        else:
            value_61 = 1.0
        local_t2p_l1475_3ec11760ae_66 = value_61
        value_68 = local_t2p_l1465_f4a0fcda21_18
        value_69 = local_t2p_l1467_43e691ddd3_27
        value_70 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1(state, value_68, value_69, 0.0, True)
        local_t2p_l1476_18da7eec56_70 = value_70
        while True:
            value_72 = local_t2p_l1476_18da7eec56_70
            value_73 = value_72 >= 0.0
            value_74 = value_73
            if not value_74:
                break
            try:
                value_75 = local_t2p_l1474_7692a397d6_53
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75._value if not value_75._state else value_75.get()
                value_77 = local_t2p_l1476_18da7eec56_70
                value_78 = value_76.capacity
                try:
                    value_76.cells.append(_Cell(value_77))
                    value_79 = len(value_76.cells)
                    value_76.capacity = value_78 if value_79 <= value_78 else max(value_79, max(1, value_78 * 2))
                    if value_76.capacity != value_78:
                        value_76.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_80 = local_t2p_l1461_aebc4dd60f_3
                value_81 = not (value_80)
                if value_81:
                    raise _Break()
                else:
                    pass
                value_82 = local_t2p_l1465_f4a0fcda21_18
                value_83 = local_t2p_l1467_43e691ddd3_27
                value_84 = local_t2p_l1476_18da7eec56_70
                value_85 = local_t2p_l1475_3ec11760ae_66
                value_86 = value_84 + value_85
                value_87 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1(state, value_82, value_83, value_86, True)
                local_t2p_l1476_18da7eec56_70 = value_87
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
        value_88 = local_t2p_l1474_7692a397d6_53
        if value_88 is None:
            raise PortableFault(1, None)
        value_89 = value_88._value if not value_88._state else value_88.get()
        value_90 = len(value_89.cells)
        value_91 = int(value_90) & ((1 << 64) - 1)
        value_92 = float(value_91)
        value_93 = value_92 == 0.0
        if value_93:
            value_94 = local_t2p_l1462_2b7c72c32e_7
            value_95 = value_94
            value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
            return value_96
        else:
            pass
        value_97 = _Vector([], 0)
        local_t2p_l1477_e6f7eae089_97 = _Cell(value_97)
        value_99 = local_t2p_l1477_e6f7eae089_97
        value_100 = value_99
        local_t2p_l1478_9de4f182bf_100 = value_100
        local_t2p_l1479_a540d97b25_101 = 0.0
        local_t2p_l1480_981f205935_102 = 0.0
        while True:
            value_104 = local_t2p_l1480_981f205935_102
            value_105 = local_t2p_l1474_7692a397d6_53
            if value_105 is None:
                raise PortableFault(1, None)
            value_106 = value_105._value if not value_105._state else value_105.get()
            value_107 = len(value_106.cells)
            value_108 = int(value_107) & ((1 << 64) - 1)
            value_109 = float(value_108)
            value_110 = value_104 < value_109
            value_111 = value_110
            if not value_111:
                break
            try:
                value_112 = local_t2p_l1474_7692a397d6_53
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112._value if not value_112._state else value_112.get()
                value_114 = local_t2p_l1480_981f205935_102
                value_115 = value_114
                if math.isnan(value_115):
                    value_115 = 0
                elif math.isinf(value_115):
                    value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                else:
                    value_115 = int(value_115)
                value_116 = int(value_115) & ((1 << 64) - 1)
                if value_116 < 0 or value_116 >= len(value_113.cells):
                    raise PortableFault(1, None)
                value_117 = value_113.cells[value_116]
                value_117 = value_117._value if not value_117._state else value_117.get()
                local_t2p_l1481_4fb054f1df_117 = value_117
                value_119 = local_t2p_l1479_a540d97b25_101
                local_t2p_l1482_aa6db7a8dd_119 = value_119
                while True:
                    value_121 = local_t2p_l1482_aa6db7a8dd_119
                    value_122 = local_t2p_l1481_4fb054f1df_117
                    value_123 = value_121 < value_122
                    value_124 = value_123
                    if not value_124:
                        break
                    try:
                        value_125 = local_t2p_l1478_9de4f182bf_100
                        if value_125 is None:
                            raise PortableFault(1, None)
                        value_126 = value_125._value if not value_125._state else value_125.get()
                        value_127 = local_t2p_l1465_f4a0fcda21_18
                        if value_127 is None:
                            raise PortableFault(1, None)
                        value_128 = value_127._value if not value_127._state else value_127.get()
                        value_129 = local_t2p_l1482_aa6db7a8dd_119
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
                        value_132 = value_128.cells[value_131]
                        value_132 = value_132._value if not value_132._state else value_132.get()
                        value_133 = value_126.capacity
                        try:
                            value_126.cells.append(_Cell(value_132))
                            value_134 = len(value_126.cells)
                            value_126.capacity = value_133 if value_134 <= value_133 else max(value_134, max(1, value_133 * 2))
                            if value_126.capacity != value_133:
                                value_126.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_135 = local_t2p_l1482_aa6db7a8dd_119
                        value_136 = value_135 + 1.0
                        local_t2p_l1482_aa6db7a8dd_119 = value_136
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_137 = local_t2p_l1469_c888454b4f_33
                if value_137:
                    value_138 = local_t2p_l1468_99361554e0_30
                    value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_140 = local_t2p_l1467_43e691ddd3_27
                    value_141 = local_t2p_l1467_43e691ddd3_27
                    if value_141 is None:
                        raise PortableFault(1, None)
                    value_142 = value_141._value if not value_141._state else value_141.get()
                    value_143 = len(value_142.cells)
                    value_144 = int(value_143) & ((1 << 64) - 1)
                    value_145 = float(value_144)
                    value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_140, 0.0, value_145, True)
                    value_147 = _Cell(value_146)
                    value_148 = local_t2p_l1481_4fb054f1df_117
                    value_149 = value_148
                    value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_149,))
                    value_151 = _Cell(value_150)
                    value_152 = local_t2p_l1462_2b7c72c32e_7
                    value_153 = value_152
                    value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                    value_155 = _Cell(value_154)
                    value_156 = _Vector([value_147, value_151, value_155], 3)
                    local_t2p_l1483_6c868bb847_156 = _Cell(value_156)
                    value_158 = local_t2p_l1483_6c868bb847_156
                    value_159 = value_158
                    value_160 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_138, value_139, value_159, True)
                    local_t2p_l1484_3f2dd37de8_160 = value_160
                    value_162 = local_t2p_l1484_3f2dd37de8_160
                    value_163 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_162, True)
                    value_164 = value_163.encode('utf-16-le')
                    def value_165(raw):
                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                    value_166 = value_165(value_164)
                    local_t2p_l1485_573a8904c7_166 = _Cell(value_166)
                    value_168 = local_t2p_l1485_573a8904c7_166
                    value_169 = value_168
                    local_t2p_l1486_be99b795f5_169 = value_169
                    local_t2p_l1487_b1015d86fd_170 = 0.0
                    while True:
                        value_172 = local_t2p_l1487_b1015d86fd_170
                        value_173 = local_t2p_l1486_be99b795f5_169
                        if value_173 is None:
                            raise PortableFault(1, None)
                        value_174 = value_173._value if not value_173._state else value_173.get()
                        value_175 = len(value_174.cells)
                        value_176 = int(value_175) & ((1 << 64) - 1)
                        value_177 = float(value_176)
                        value_178 = value_172 < value_177
                        value_179 = value_178
                        if not value_179:
                            break
                        try:
                            value_180 = local_t2p_l1478_9de4f182bf_100
                            if value_180 is None:
                                raise PortableFault(1, None)
                            value_181 = value_180._value if not value_180._state else value_180.get()
                            value_182 = local_t2p_l1486_be99b795f5_169
                            if value_182 is None:
                                raise PortableFault(1, None)
                            value_183 = value_182._value if not value_182._state else value_182.get()
                            value_184 = local_t2p_l1487_b1015d86fd_170
                            value_185 = value_184
                            if math.isnan(value_185):
                                value_185 = 0
                            elif math.isinf(value_185):
                                value_185 = ((1 << 64) - 1) if value_185 > 0 else 0
                            else:
                                value_185 = int(value_185)
                            value_186 = int(value_185) & ((1 << 64) - 1)
                            if value_186 < 0 or value_186 >= len(value_183.cells):
                                raise PortableFault(1, None)
                            value_187 = value_183.cells[value_186]
                            value_187 = value_187._value if not value_187._state else value_187.get()
                            value_188 = value_181.capacity
                            try:
                                value_181.cells.append(_Cell(value_187))
                                value_189 = len(value_181.cells)
                                value_181.capacity = value_188 if value_189 <= value_188 else max(value_189, max(1, value_188 * 2))
                                if value_181.capacity != value_188:
                                    value_181.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_190 = local_t2p_l1487_b1015d86fd_170
                            value_191 = value_190 + 1.0
                            local_t2p_l1487_b1015d86fd_170 = value_191
                        except _Continue:
                            continue
                        except _Break:
                            break
                else:
                    value_192 = local_t2p_l1467_43e691ddd3_27
                    value_193 = local_t2p_l1465_f4a0fcda21_18
                    value_194 = local_t2p_l1481_4fb054f1df_117
                    value_195 = local_t2p_l1471_c1b24d0379_38._value if not local_t2p_l1471_c1b24d0379_38._state else local_t2p_l1471_c1b24d0379_38.get()
                    value_196 = local_t2p_l1478_9de4f182bf_100
                    value_197 = unit_de618a50001c.fn_t2p_rt_core_ts_substitution_175623____ac251c0822(state, value_192, value_193, value_194, value_195, value_196, True)
                value_198 = local_t2p_l1481_4fb054f1df_117
                value_199 = local_t2p_l1467_43e691ddd3_27
                if value_199 is None:
                    raise PortableFault(1, None)
                value_200 = value_199._value if not value_199._state else value_199.get()
                value_201 = len(value_200.cells)
                value_202 = int(value_201) & ((1 << 64) - 1)
                value_203 = float(value_202)
                value_204 = value_198 + value_203
                local_t2p_l1479_a540d97b25_101 = value_204
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_205 = local_t2p_l1480_981f205935_102
                value_206 = value_205 + 1.0
                local_t2p_l1480_981f205935_102 = value_206
            except _Continue:
                continue
            except _Break:
                break
        value_207 = local_t2p_l1479_a540d97b25_101
        local_t2p_l1488_22110936e9_207 = value_207
        while True:
            value_209 = local_t2p_l1488_22110936e9_207
            value_210 = local_t2p_l1465_f4a0fcda21_18
            if value_210 is None:
                raise PortableFault(1, None)
            value_211 = value_210._value if not value_210._state else value_210.get()
            value_212 = len(value_211.cells)
            value_213 = int(value_212) & ((1 << 64) - 1)
            value_214 = float(value_213)
            value_215 = value_209 < value_214
            value_216 = value_215
            if not value_216:
                break
            try:
                value_217 = local_t2p_l1478_9de4f182bf_100
                if value_217 is None:
                    raise PortableFault(1, None)
                value_218 = value_217._value if not value_217._state else value_217.get()
                value_219 = local_t2p_l1465_f4a0fcda21_18
                if value_219 is None:
                    raise PortableFault(1, None)
                value_220 = value_219._value if not value_219._state else value_219.get()
                value_221 = local_t2p_l1488_22110936e9_207
                value_222 = value_221
                if math.isnan(value_222):
                    value_222 = 0
                elif math.isinf(value_222):
                    value_222 = ((1 << 64) - 1) if value_222 > 0 else 0
                else:
                    value_222 = int(value_222)
                value_223 = int(value_222) & ((1 << 64) - 1)
                if value_223 < 0 or value_223 >= len(value_220.cells):
                    raise PortableFault(1, None)
                value_224 = value_220.cells[value_223]
                value_224 = value_224._value if not value_224._state else value_224.get()
                value_225 = value_218.capacity
                try:
                    value_218.cells.append(_Cell(value_224))
                    value_226 = len(value_218.cells)
                    value_218.capacity = value_225 if value_226 <= value_225 else max(value_226, max(1, value_225 * 2))
                    if value_218.capacity != value_225:
                        value_218.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_227 = local_t2p_l1488_22110936e9_207
                value_228 = value_227 + 1.0
                local_t2p_l1488_22110936e9_207 = value_228
            except _Continue:
                continue
            except _Break:
                break
        value_229 = local_t2p_l1478_9de4f182bf_100
        value_230 = local_t2p_l1478_9de4f182bf_100
        if value_230 is None:
            raise PortableFault(1, None)
        value_231 = value_230._value if not value_230._state else value_230.get()
        value_232 = len(value_231.cells)
        value_233 = int(value_232) & ((1 << 64) - 1)
        value_234 = float(value_233)
        value_235 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_229, 0.0, value_234, True)
        return value_235
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48 = False
def fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48(state, local_t2p_l1691_5103abea50_0, local_t2p_l1692_eda90cdc6e_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48"
    if not _by_value:
        local_t2p_l1691_5103abea50_0 = local_t2p_l1691_5103abea50_0._value if not local_t2p_l1691_5103abea50_0._state else local_t2p_l1691_5103abea50_0.get()
        local_t2p_l1692_eda90cdc6e_1 = local_t2p_l1692_eda90cdc6e_1._value if not local_t2p_l1692_eda90cdc6e_1._state else local_t2p_l1692_eda90cdc6e_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48, unit_51fda80c043a, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48 = True
    try:
        value_3 = local_t2p_l1691_5103abea50_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1693_155f42afa1_4 = value_4
        value_6 = local_t2p_l1692_eda90cdc6e_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l1694_652d4f0a7a_7 = value_7
        value_9 = local_t2p_l1694_652d4f0a7a_7
        value_10 = value_9.tag
        value_11 = value_10 == 0
        if value_11:
            value_12 = ","
        else:
            value_13 = local_t2p_l1694_652d4f0a7a_7
            value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_13, True)
            value_12 = value_14
        local_t2p_l1695_0aae7a2891_14 = value_12
        value_16 = local_t2p_l1691_5103abea50_0
        value_17 = value_16.tag
        value_18 = value_17 != 7
        if value_18:
            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing array join receiver", True)
            raise _Return(value_19)
        else:
            pass
        local_t2p_l1696_7c082f9cd6_19 = 0.0
        while True:
            value_21 = local_t2p_l1696_7c082f9cd6_19
            value_22 = state.global_t2p_rt_core_ts_joiningArrays_198200____7f723c3e5c
            value_22 = value_22._value if not value_22._state else value_22.get()
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_21 < value_26
            value_28 = value_27
            if not value_28:
                break
            try:
                value_29 = state.global_t2p_rt_core_ts_joiningArrays_198200____7f723c3e5c
                value_29 = value_29._value if not value_29._state else value_29.get()
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = local_t2p_l1696_7c082f9cd6_19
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
                value_34 = value_30.cells[value_33]
                value_34 = value_34._value if not value_34._state else value_34.get()
                value_35 = local_t2p_l1691_5103abea50_0
                if value_35.tag != 7:
                    raise PortableFault(1, None)
                value_36 = (value_35._payload[0] if type(value_35._payload) is tuple else value_35._payload[0].get())
                value_37 = _reference_identity(value_34) == _reference_identity(value_36)
                if value_37:
                    value_38 = ""
                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                    raise _Return(value_39)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_40 = local_t2p_l1696_7c082f9cd6_19
                value_41 = value_40 + 1.0
                local_t2p_l1696_7c082f9cd6_19 = value_41
            except _Continue:
                continue
            except _Break:
                break
        value_42 = state.global_t2p_rt_core_ts_joiningArrays_198200____7f723c3e5c
        value_42 = value_42._value if not value_42._state else value_42.get()
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        value_44 = local_t2p_l1691_5103abea50_0
        if value_44.tag != 7:
            raise PortableFault(1, None)
        value_45 = (value_44._payload[0] if type(value_44._payload) is tuple else value_44._payload[0].get())
        value_46 = value_43.capacity
        try:
            value_43.cells.append(_Cell(value_45))
            value_47 = len(value_43.cells)
            value_43.capacity = value_46 if value_47 <= value_46 else max(value_47, max(1, value_46 * 2))
            if value_43.capacity != value_46:
                value_43.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_48 = None
        try:
            try:
                local_t2p_l1697_c311290fba_49 = ""
                local_t2p_l1698_874b103f2b_50 = 0.0
                while True:
                    value_52 = local_t2p_l1698_874b103f2b_50
                    value_53 = local_t2p_l1693_155f42afa1_4
                    value_54 = value_52 < value_53
                    value_55 = value_54
                    if not value_55:
                        break
                    try:
                        def value_56():
                            nonlocal local_t2p_l1691_5103abea50_0, local_t2p_l1692_eda90cdc6e_1, local_t2p_l1693_155f42afa1_4, local_t2p_l1695_0aae7a2891_14, local_t2p_l1697_c311290fba_49, local_t2p_l1698_874b103f2b_50
                            value_57 = local_t2p_l1698_874b103f2b_50
                            value_58 = value_57 > 0.0
                            if value_58:
                                value_59 = local_t2p_l1697_c311290fba_49
                                value_60 = local_t2p_l1695_0aae7a2891_14
                                value_61 = value_59 + value_60
                                local_t2p_l1697_c311290fba_49 = value_61
                            else:
                                pass
                            value_62 = local_t2p_l1691_5103abea50_0
                            value_63 = local_t2p_l1698_874b103f2b_50
                            value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_62, value_63, True)
                            local_t2p_l1699_9ba02651eb_64 = value_64
                            value_66 = local_t2p_l1699_9ba02651eb_64
                            value_67 = value_66.tag
                            value_68 = value_67 != 0
                            value_69 = value_68
                            if value_68:
                                value_70 = local_t2p_l1699_9ba02651eb_64
                                value_71 = value_70.tag
                                value_72 = value_71 != 1
                                value_69 = value_72
                            if value_69:
                                value_73 = local_t2p_l1697_c311290fba_49
                                value_74 = local_t2p_l1699_9ba02651eb_64
                                value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_74, True)
                                value_76 = value_73 + value_75
                                local_t2p_l1697_c311290fba_49 = value_76
                            else:
                                pass
                        value_56()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_77():
                            nonlocal local_t2p_l1691_5103abea50_0, local_t2p_l1692_eda90cdc6e_1, local_t2p_l1693_155f42afa1_4, local_t2p_l1695_0aae7a2891_14, local_t2p_l1697_c311290fba_49, local_t2p_l1698_874b103f2b_50
                            value_78 = local_t2p_l1698_874b103f2b_50
                            value_79 = value_78 + 1.0
                            local_t2p_l1698_874b103f2b_50 = value_79
                        value_77()
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_80 = local_t2p_l1697_c311290fba_49
                value_81 = value_80
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
                raise _Return(value_82)
            except _Thrown as value_49:
                raise
        except BaseException as value_49:
            value_48 = value_49
        if not isinstance(value_48, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_48):
                    value_83 = state.global_t2p_rt_core_ts_joiningArrays_198200____7f723c3e5c
                    value_83 = value_83._value if not value_83._state else value_83.get()
                    if value_83 is None:
                        raise PortableFault(1, None)
                    value_84 = value_83._value if not value_83._state else value_83.get()
                    value_85 = len(value_84.cells)
                    value_86 = int(value_85) & ((1 << 64) - 1)
                    value_87 = value_86 > 0
                    if value_87:
                        value_88 = state.global_t2p_rt_core_ts_joiningArrays_198200____7f723c3e5c
                        value_88 = value_88._value if not value_88._state else value_88.get()
                        value_89 = state.global_t2p_rt_core_ts_joiningArrays_198200____7f723c3e5c
                        value_89 = value_89._value if not value_89._state else value_89.get()
                        if value_89 is None:
                            raise PortableFault(1, None)
                        value_90 = value_89._value if not value_89._state else value_89.get()
                        value_91 = len(value_90.cells)
                        value_92 = int(value_91) & ((1 << 64) - 1)
                        value_93 = value_92 - 1
                        value_94 = int(value_93) & ((1 << 64) - 1)
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_95 = value_88._value if not value_88._state else value_88.get()
                        if value_94 < 0 or value_94 > len(value_95.cells):
                            raise PortableFault(1, None)
                        for value_96 in value_95.cells[value_94:]:
                            value_96.clear()
                        del value_95.cells[value_94:]
                    else:
                        pass
            except BaseException as value_49:
                value_48 = value_49
        if value_48 is not None:
            raise value_48
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayEvery_204849____86ccd7be2b = False
def fn_t2p_rt_core_ts_arrayEvery_204849____86ccd7be2b(state, local_t2p_l1789_cf36b144ac_0, local_t2p_l1790_450274f35e_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayEvery_204849____86ccd7be2b"
    if not _by_value:
        local_t2p_l1789_cf36b144ac_0 = local_t2p_l1789_cf36b144ac_0._value if not local_t2p_l1789_cf36b144ac_0._state else local_t2p_l1789_cf36b144ac_0.get()
        local_t2p_l1790_450274f35e_1 = local_t2p_l1790_450274f35e_1._value if not local_t2p_l1790_450274f35e_1._state else local_t2p_l1790_450274f35e_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayEvery_204849____86ccd7be2b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayEvery_204849____86ccd7be2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayEvery_204849____86ccd7be2b = True
    try:
        value_3 = local_t2p_l1789_cf36b144ac_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1791_50f7ecbecc_4 = value_4
        value_6 = local_t2p_l1790_450274f35e_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l1792_aca0c38372_7 = value_7
        value_9 = local_t2p_l1792_aca0c38372_7
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_9, True)
        value_11 = local_t2p_l1790_450274f35e_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        local_t2p_l1793_b2f3ee854f_12 = value_12
        local_t2p_l1794_f965f68674_13 = 0.0
        while True:
            value_15 = local_t2p_l1794_f965f68674_13
            value_16 = local_t2p_l1791_50f7ecbecc_4
            value_17 = value_15 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l1789_cf36b144ac_0
                value_20 = local_t2p_l1794_f965f68674_13
                local_t2p_l1795_d9fa071600_20 = value_20
                value_22 = local_t2p_l1795_d9fa071600_20
                value_23 = value_22 == 0.0
                if value_23:
                    value_24 = "0"
                else:
                    value_25 = local_t2p_l1795_d9fa071600_20
                    value_26 = _t2p_float_text(value_25, 64, "Decimal")
                    value_24 = value_26
                value_27 = value_24
                value_28 = "" + value_27
                value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_19, value_28, True)
                value_30 = value_29
                if value_29:
                    value_31 = local_t2p_l1792_aca0c38372_7
                    value_32 = local_t2p_l1793_b2f3ee854f_12
                    value_33 = local_t2p_l1789_cf36b144ac_0
                    value_34 = local_t2p_l1794_f965f68674_13
                    value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_33, value_34, True)
                    value_36 = _Cell(value_35)
                    value_37 = local_t2p_l1794_f965f68674_13
                    value_38 = value_37
                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
                    value_40 = _Cell(value_39)
                    value_41 = local_t2p_l1789_cf36b144ac_0
                    value_42 = _Cell(value_41)
                    value_43 = _Vector([value_36, value_40, value_42], 3)
                    local_t2p_l1796_098da13589_43 = _Cell(value_43)
                    value_45 = local_t2p_l1796_098da13589_43
                    value_46 = value_45
                    value_47 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_31, value_32, value_46, True)
                    value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
                    value_49 = not (value_48)
                    value_30 = value_49
                if value_30:
                    value_50 = False
                    value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
                    return value_51
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_52 = local_t2p_l1794_f965f68674_13
                value_53 = value_52 + 1.0
                local_t2p_l1794_f965f68674_13 = value_53
            except _Continue:
                continue
            except _Break:
                break
        value_54 = True
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
        return value_55
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_sortPushRun_227285____e2d51e46dd(state, local_t2p_l2040_d7a048bb7f_0, local_t2p_l2041_07167ea18e_1, local_t2p_l2042_9a17d679af_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortPushRun_227285____e2d51e46dd"
    if not _by_value:
        local_t2p_l2040_d7a048bb7f_0 = local_t2p_l2040_d7a048bb7f_0._value if not local_t2p_l2040_d7a048bb7f_0._state else local_t2p_l2040_d7a048bb7f_0.get()
        local_t2p_l2041_07167ea18e_1 = local_t2p_l2041_07167ea18e_1._value if not local_t2p_l2041_07167ea18e_1._state else local_t2p_l2041_07167ea18e_1.get()
        local_t2p_l2042_9a17d679af_2 = local_t2p_l2042_9a17d679af_2._value if not local_t2p_l2042_9a17d679af_2._state else local_t2p_l2042_9a17d679af_2.get()
    try:
        value_4 = local_t2p_l2040_d7a048bb7f_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
        value_7 = local_t2p_l2040_d7a048bb7f_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_6 < value_13
        if value_14:
            value_15 = None
            try:
                value_17 = local_t2p_l2040_d7a048bb7f_0
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[3].get() if value_18._addressed & (1 << 3) else value_18._fields[3])
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_16 = value_20
            except PortableFault as value_21:
                value_15 = value_21
                value_16 = None
            value_22 = local_t2p_l2040_d7a048bb7f_0
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[6].get() if value_23._addressed & (1 << 6) else value_23._fields[6])
            value_25 = value_24
            if math.isnan(value_25):
                value_25 = 0
            elif math.isinf(value_25):
                value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
            else:
                value_25 = int(value_25)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = local_t2p_l2041_07167ea18e_1
            if value_15 is not None:
                raise value_15
            if value_26 < 0 or value_26 >= len(value_16.cells):
                raise PortableFault(1, None)
            value_16.cells[value_26].value = value_27
            value_28 = None
            try:
                value_30 = local_t2p_l2040_d7a048bb7f_0
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_29 = value_33
            except PortableFault as value_34:
                value_28 = value_34
                value_29 = None
            value_35 = local_t2p_l2040_d7a048bb7f_0
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[6].get() if value_36._addressed & (1 << 6) else value_36._fields[6])
            value_38 = value_37
            if math.isnan(value_38):
                value_38 = 0
            elif math.isinf(value_38):
                value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
            else:
                value_38 = int(value_38)
            value_39 = int(value_38) & ((1 << 64) - 1)
            value_40 = local_t2p_l2042_9a17d679af_2
            if value_28 is not None:
                raise value_28
            if value_39 < 0 or value_39 >= len(value_29.cells):
                raise PortableFault(1, None)
            value_29.cells[value_39].value = value_40
            value_41 = None
            try:
                value_43 = local_t2p_l2040_d7a048bb7f_0
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43._value if not value_43._state else value_43.get()
                value_45 = (value_44._fields[5].get() if value_44._addressed & (1 << 5) else value_44._fields[5])
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_42 = value_46
            except PortableFault as value_47:
                value_41 = value_47
                value_42 = None
            value_48 = local_t2p_l2040_d7a048bb7f_0
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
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
        else:
            value_53 = local_t2p_l2040_d7a048bb7f_0
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_55 = (value_54._fields[3].get() if value_54._addressed & (1 << 3) else value_54._fields[3])
            if value_55 is None:
                raise PortableFault(1, None)
            value_56 = value_55._value if not value_55._state else value_55.get()
            value_57 = local_t2p_l2041_07167ea18e_1
            value_58 = value_56.capacity
            try:
                value_56.cells.append(_Cell(value_57))
                value_59 = len(value_56.cells)
                value_56.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
                if value_56.capacity != value_58:
                    value_56.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_60 = local_t2p_l2040_d7a048bb7f_0
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_62 = (value_61._fields[4].get() if value_61._addressed & (1 << 4) else value_61._fields[4])
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_64 = local_t2p_l2042_9a17d679af_2
            value_65 = value_63.capacity
            try:
                value_63.cells.append(_Cell(value_64))
                value_66 = len(value_63.cells)
                value_63.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                if value_63.capacity != value_65:
                    value_63.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_67 = local_t2p_l2040_d7a048bb7f_0
            if value_67 is None:
                raise PortableFault(1, None)
            value_68 = value_67._value if not value_67._state else value_67.get()
            value_69 = (value_68._fields[5].get() if value_68._addressed & (1 << 5) else value_68._fields[5])
            if value_69 is None:
                raise PortableFault(1, None)
            value_70 = value_69._value if not value_69._state else value_69.get()
            value_71 = value_70.capacity
            try:
                value_70.cells.append(_Cell(0.0))
                value_72 = len(value_70.cells)
                value_70.capacity = value_71 if value_72 <= value_71 else max(value_72, max(1, value_71 * 2))
                if value_70.capacity != value_71:
                    value_70.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        value_73 = None
        try:
            value_75 = local_t2p_l2040_d7a048bb7f_0
            if value_75 is None:
                raise PortableFault(1, None)
            value_76 = value_75._value if not value_75._state else value_75.get()
            value_74 = value_76
        except PortableFault as value_77:
            value_73 = value_77
            value_74 = None
        value_78 = local_t2p_l2040_d7a048bb7f_0
        if value_78 is None:
            raise PortableFault(1, None)
        value_79 = value_78._value if not value_78._state else value_78.get()
        value_80 = (value_79._fields[6].get() if value_79._addressed & (1 << 6) else value_79._fields[6])
        value_81 = value_80 + 1.0
        if value_73 is not None:
            raise value_73
        value_74._cell(6).value = value_81
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03 = False
def fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03(state, local_t2p_l2104_b1b175acc2_0, local_t2p_l2105_801448df85_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03"
    if not _by_value:
        local_t2p_l2104_b1b175acc2_0 = local_t2p_l2104_b1b175acc2_0._value if not local_t2p_l2104_b1b175acc2_0._state else local_t2p_l2104_b1b175acc2_0.get()
    global _linked_fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03 = True
    try:
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l2104_b1b175acc2_0
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_5, True)
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_7], 1)
        local_t2p_l2106_051697abad_8 = _Cell(value_8)
        value_10 = local_t2p_l2106_051697abad_8
        value_11 = value_10
        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_4, value_11, True)
        local_t2p_l2107_a0cbf44aea_12 = value_12
        value_14 = local_t2p_l2107_a0cbf44aea_12
        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a(state, value_14, True)
        local_t2p_l2108_9e66f3446d_15 = value_15
        value_17 = local_t2p_l2108_9e66f3446d_15
        value_18 = value_17 > 4294967295.0
        if value_18:
            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_19, "Invalid array length", True)
            value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_20, True)
            return value_21
        else:
            pass
        value_22 = _Vector([], 0)
        local_t2p_l2109_5d405c40ec_22 = _Cell(value_22)
        value_24 = local_t2p_l2109_5d405c40ec_22
        value_25 = value_24
        local_t2p_l2110_cc7109ba0f_25 = value_25
        value_27 = local_t2p_l2108_9e66f3446d_15
        value_28 = value_27 - 1.0
        local_t2p_l2111_6ade49251f_28 = value_28
        while True:
            value_30 = local_t2p_l2111_6ade49251f_28
            value_31 = value_30 >= 0.0
            value_32 = value_31
            if not value_32:
                break
            try:
                value_33 = local_t2p_l2110_cc7109ba0f_25
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = local_t2p_l2107_a0cbf44aea_12
                value_36 = local_t2p_l2111_6ade49251f_28
                local_t2p_l2112_efb6af0976_36 = value_36
                value_38 = local_t2p_l2112_efb6af0976_36
                value_39 = value_38 == 0.0
                if value_39:
                    value_40 = "0"
                else:
                    value_41 = local_t2p_l2112_efb6af0976_36
                    value_42 = _t2p_float_text(value_41, 64, "Decimal")
                    value_40 = value_42
                value_43 = value_40
                value_44 = "" + value_43
                value_45 = value_44
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_46, True)
                value_48 = value_34.capacity
                try:
                    value_34.cells.append(_Cell(value_47))
                    value_49 = len(value_34.cells)
                    value_34.capacity = value_48 if value_49 <= value_48 else max(value_49, max(1, value_48 * 2))
                    if value_34.capacity != value_48:
                        value_34.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_50 = local_t2p_l2111_6ade49251f_28
                value_51 = value_50 - 1.0
                local_t2p_l2111_6ade49251f_28 = value_51
            except _Continue:
                continue
            except _Break:
                break
        value_52 = local_t2p_l2110_cc7109ba0f_25
        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_52, True)
        return value_53
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67 = False
def fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67(state, local_t2p_l2263_2b24e2487d_0, local_t2p_l2264_adfcef743e_1, local_t2p_l2265_6a80d3f0f1_2, local_t2p_l2266_ea174b0837_3, local_t2p_l2267_4ea27f0f15_4, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67"
    if not _by_value:
        local_t2p_l2263_2b24e2487d_0 = local_t2p_l2263_2b24e2487d_0._value if not local_t2p_l2263_2b24e2487d_0._state else local_t2p_l2263_2b24e2487d_0.get()
        local_t2p_l2264_adfcef743e_1 = local_t2p_l2264_adfcef743e_1._value if not local_t2p_l2264_adfcef743e_1._state else local_t2p_l2264_adfcef743e_1.get()
        local_t2p_l2265_6a80d3f0f1_2 = local_t2p_l2265_6a80d3f0f1_2._value if not local_t2p_l2265_6a80d3f0f1_2._state else local_t2p_l2265_6a80d3f0f1_2.get()
        local_t2p_l2266_ea174b0837_3 = local_t2p_l2266_ea174b0837_3._value if not local_t2p_l2266_ea174b0837_3._state else local_t2p_l2266_ea174b0837_3.get()
        local_t2p_l2267_4ea27f0f15_4 = local_t2p_l2267_4ea27f0f15_4._value if not local_t2p_l2267_4ea27f0f15_4._state else local_t2p_l2267_4ea27f0f15_4.get()
    global _linked_fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67, unit_4d89f1d7a209, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67 = True
    try:
        value_6 = local_t2p_l2263_2b24e2487d_0
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_6, "set", True)
        local_t2p_l2268_b089d2ef09_7 = value_7
        value_9 = local_t2p_l2268_b089d2ef09_7
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
        local_t2p_l2269_a01c996eda_11 = value_11
        value_13 = local_t2p_l2268_b089d2ef09_7
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
        local_t2p_l2270_5d98dda04f_15 = value_15
        value_17 = local_t2p_l2270_5d98dda04f_15
        value_18 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_17, "set", True)
        local_t2p_l2271_6e7c434a92_18 = value_18
        value_20 = local_t2p_l2271_6e7c434a92_18
        value_21 = value_20.tag
        value_22 = value_21 == 0
        if value_22:
            value_23 = local_t2p_l2269_a01c996eda_11
            value_24 = local_t2p_l2264_adfcef743e_1
            value_25 = local_t2p_l2265_6a80d3f0f1_2
            value_26 = local_t2p_l2266_ea174b0837_3
            value_27 = local_t2p_l2267_4ea27f0f15_4
            value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874(state, value_23, value_24, value_25, value_26, value_27, True)
            return value_28
        else:
            pass
        value_29 = local_t2p_l2271_6e7c434a92_18
        value_30 = local_t2p_l2270_5d98dda04f_15
        value_31 = local_t2p_l2269_a01c996eda_11
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l2264_adfcef743e_1
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l2265_6a80d3f0f1_2
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l2266_ea174b0837_3
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_32, value_34, value_36, value_38], 4)
        local_t2p_l2272_3a3034b26b_39 = _Cell(value_39)
        value_41 = local_t2p_l2272_3a3034b26b_39
        value_42 = value_41
        value_43 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_29, value_30, value_42, True)
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
        value_45 = not (value_44)
        if value_45:
            value_46 = local_t2p_l2267_4ea27f0f15_4
            if value_46:
                value_47 = local_t2p_l2264_adfcef743e_1
                value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_47, True)
                value_49 = "'set' on proxy: trap returned falsish for property '" + value_48
                value_50 = value_49 + "'"
                value_51 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_50, True)
            else:
                pass
            return False
        else:
            pass
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l2269_a01c996eda_11
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l2264_adfcef743e_1
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_55, value_57], 2)
        local_t2p_l2273_27c24d3fb4_58 = _Cell(value_58)
        value_60 = local_t2p_l2273_27c24d3fb4_58
        value_61 = value_60
        value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_53, value_61, True)
        local_t2p_l2274_fd9289a24d_62 = value_62
        value_64 = local_t2p_l2274_fd9289a24d_62
        value_65 = value_64.tag
        value_66 = value_65 != 0
        value_67 = value_66
        if value_66:
            value_68 = local_t2p_l2274_fd9289a24d_62
            value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "configurable", True)
            value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_69, True)
            value_71 = not (value_70)
            value_67 = value_71
        if value_67:
            value_72 = local_t2p_l2274_fd9289a24d_62
            value_73 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_72, "value", True)
            value_74 = value_73
            if value_73:
                value_75 = local_t2p_l2274_fd9289a24d_62
                value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_75, "writable", True)
                value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_76, True)
                value_78 = not (value_77)
                value_74 = value_78
            value_79 = value_74
            if value_74:
                value_80 = local_t2p_l2265_6a80d3f0f1_2
                value_81 = local_t2p_l2274_fd9289a24d_62
                value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_81, "value", True)
                value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_80, value_82, True)
                value_84 = not (value_83)
                value_79 = value_84
            if value_79:
                value_85 = local_t2p_l2264_adfcef743e_1
                value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_85, True)
                value_87 = "'set' on proxy: trap returned truish for property '" + value_86
                value_88 = value_87 + "' which exists in the proxy target as a non-configurable and non-writable data property with a different value"
                value_89 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_88, True)
            else:
                pass
            value_90 = local_t2p_l2274_fd9289a24d_62
            value_91 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_90, "set", True)
            value_92 = value_91
            if value_91:
                value_93 = local_t2p_l2274_fd9289a24d_62
                value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_93, "set", True)
                value_95 = value_94.tag
                value_96 = value_95 == 0
                value_92 = value_96
            if value_92:
                value_97 = local_t2p_l2264_adfcef743e_1
                value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_97, True)
                value_99 = "'set' on proxy: trap returned truish for property '" + value_98
                value_100 = value_99 + "' which exists in the proxy target as a non-configurable and non-writable accessor property without a setter"
                value_101 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_100, True)
            else:
                pass
        else:
            pass
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_createProxy_263221____1b7d2494c4 = False
def fn_t2p_rt_core_ts_createProxy_263221____1b7d2494c4(state, local_t2p_l2403_13502bb314_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_createProxy_263221____1b7d2494c4"
    if not _by_value:
        local_t2p_l2403_13502bb314_0 = local_t2p_l2403_13502bb314_0._value if not local_t2p_l2403_13502bb314_0._state else local_t2p_l2403_13502bb314_0.get()
    global _linked_fn_t2p_rt_core_ts_createProxy_263221____1b7d2494c4, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_createProxy_263221____1b7d2494c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_createProxy_263221____1b7d2494c4 = True
    try:
        value_2 = local_t2p_l2403_13502bb314_0
        value_3 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_2, 0.0, True)
        local_t2p_l2404_3c43f612dd_3 = value_3
        value_5 = local_t2p_l2403_13502bb314_0
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 1.0, True)
        local_t2p_l2405_4b627aeded_6 = value_6
        value_8 = local_t2p_l2404_3c43f612dd_3
        value_9 = value_8.tag
        value_10 = value_9 != 7
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l2405_4b627aeded_6
            value_13 = value_12.tag
            value_14 = value_13 != 7
            value_11 = value_14
        if value_11:
            value_15 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot create proxy with a non-object as target or handler", True)
            return value_15
        else:
            pass
        value_16 = local_t2p_l2404_3c43f612dd_3
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_ordinaryPropertyTarget_23_e72588f73c(state, value_16, True)
        value_18 = not (value_17)
        if value_18:
            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Proxy over this exotic target needs its native object profile", True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l2404_3c43f612dd_3
        value_21 = local_t2p_l2405_4b627aeded_6
        value_22 = local_t2p_l2404_3c43f612dd_3
        value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_22, True)
        value_24 = local_t2p_l2404_3c43f612dd_3
        value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, value_24, True)
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73(value_20, value_21, True, value_23, value_25)
        local_t2p_l2406_fa14c38769_26 = _Cell(value_26)
        value_28 = local_t2p_l2406_fa14c38769_26
        value_29 = value_28
        local_t2p_l2407_7f7a6a023f_29 = value_29
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_32 = local_t2p_l2407_7f7a6a023f_29
        value_33 = value_32
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(1, (value_33,))
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_31, value_34, True)
        value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_35, True)
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_271245____b5fc16314c = False
def fn_t2p_rt_core_ts_t2p_top_271245____b5fc16314c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271245____b5fc16314c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271245____b5fc16314c, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271245____b5fc16314c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271245____b5fc16314c = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_27_ca4d6712b3
        value_2 = value_2._value if not value_2._state else value_2.get()
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "toString", value_2, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274505____06659a737e = False
def fn_t2p_rt_core_ts_t2p_top_274505____06659a737e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274505____06659a737e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274505____06659a737e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274505____06659a737e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_274505____06659a737e = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "endsWith", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274709____f3c327ed9e = False
def fn_t2p_rt_core_ts_t2p_top_274709____f3c327ed9e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274709____f3c327ed9e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274709____f3c327ed9e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274709____f3c327ed9e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_274709____f3c327ed9e = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_eb829ee37b31.fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "trim", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_276127____4e57bd87c1 = False
def fn_t2p_rt_core_ts_t2p_top_276127____4e57bd87c1(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276127____4e57bd87c1"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276127____4e57bd87c1, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276127____4e57bd87c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_top_276127____4e57bd87c1 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_errorPrototype_103797____338d632d5b
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = "Error"
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2,))
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "name", value_3, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6 = False
def fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6(state, local_t2p_l2459_fbdadc2596_0, local_t2p_l2460_906edaa89e_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6"
    if not _by_value:
        local_t2p_l2459_fbdadc2596_0 = local_t2p_l2459_fbdadc2596_0._value if not local_t2p_l2459_fbdadc2596_0._state else local_t2p_l2459_fbdadc2596_0.get()
        local_t2p_l2460_906edaa89e_1 = local_t2p_l2460_906edaa89e_1._value if not local_t2p_l2460_906edaa89e_1._state else local_t2p_l2460_906edaa89e_1.get()
    global _linked_fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6 = True
    try:
        value_3 = local_t2p_l2459_fbdadc2596_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = local_t2p_l2460_906edaa89e_1
            value_7 = value_6 + " Iterator.prototype.next called on incompatible receiver"
            value_8 = "Method " + value_7
            value_9 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_8, True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l2459_fbdadc2596_0
        if value_10.tag != 7:
            raise PortableFault(1, None)
        value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[6].get() if value_12._addressed & (1 << 6) else value_12._fields[6])
        value_14 = _storage._copy_f170232bf178d6(value_13, False)
        local_t2p_l2461_abb745b547_14 = value_14
        value_16 = local_t2p_l2461_abb745b547_14
        value_17 = _storage._read_tag_f170232bf178d6(value_16, None)
        value_18 = value_17 != 27
        if value_18:
            value_19 = local_t2p_l2460_906edaa89e_1
            value_20 = value_19 + " Iterator.prototype.next called on incompatible receiver"
            value_21 = "Method " + value_20
            value_22 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_21, True)
            return value_22
        else:
            pass
        value_23 = local_t2p_l2461_abb745b547_14
        if value_23.tag != 27:
            raise PortableFault(1, None)
        value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
        local_t2p_l2462_b2c53a0912_24 = value_24
        value_26 = local_t2p_l2462_b2c53a0912_24
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
        local_t2p_l2463_2848b3f9ca_28 = value_28
        value_30 = local_t2p_l2463_2848b3f9ca_28
        value_31 = value_30 == "array-values"
        value_32 = value_31
        if not value_31:
            value_33 = local_t2p_l2463_2848b3f9ca_28
            value_34 = value_33 == "array-keys"
            value_32 = value_34
        value_35 = value_32
        if not value_32:
            value_36 = local_t2p_l2463_2848b3f9ca_28
            value_37 = value_36 == "array-entries"
            value_35 = value_37
        local_t2p_l2464_84c289acfe_37 = value_35
        value_39 = local_t2p_l2463_2848b3f9ca_28
        value_40 = value_39 == "map-values"
        value_41 = value_40
        if not value_40:
            value_42 = local_t2p_l2463_2848b3f9ca_28
            value_43 = value_42 == "map-keys"
            value_41 = value_43
        value_44 = value_41
        if not value_41:
            value_45 = local_t2p_l2463_2848b3f9ca_28
            value_46 = value_45 == "map-entries"
            value_44 = value_46
        local_t2p_l2465_780bb27ad6_46 = value_44
        value_48 = local_t2p_l2463_2848b3f9ca_28
        value_49 = value_48 == "set-values"
        value_50 = value_49
        if not value_49:
            value_51 = local_t2p_l2463_2848b3f9ca_28
            value_52 = value_51 == "set-entries"
            value_50 = value_52
        local_t2p_l2466_3e6af022c2_52 = value_50
        value_54 = local_t2p_l2460_906edaa89e_1
        value_55 = value_54 == "Array"
        value_56 = value_55
        if value_55:
            value_57 = local_t2p_l2464_84c289acfe_37
            value_58 = not (value_57)
            value_56 = value_58
        value_59 = value_56
        if not value_56:
            value_60 = local_t2p_l2460_906edaa89e_1
            value_61 = value_60 == "Map"
            value_62 = value_61
            if value_61:
                value_63 = local_t2p_l2465_780bb27ad6_46
                value_64 = not (value_63)
                value_62 = value_64
            value_59 = value_62
        value_65 = value_59
        if not value_59:
            value_66 = local_t2p_l2460_906edaa89e_1
            value_67 = value_66 == "Set"
            value_68 = value_67
            if value_67:
                value_69 = local_t2p_l2466_3e6af022c2_52
                value_70 = not (value_69)
                value_68 = value_70
            value_65 = value_68
        value_71 = value_65
        if not value_65:
            value_72 = local_t2p_l2460_906edaa89e_1
            value_73 = value_72 == "String"
            value_74 = value_73
            if value_73:
                value_75 = local_t2p_l2463_2848b3f9ca_28
                value_76 = value_75 != "string"
                value_74 = value_76
            value_71 = value_74
        if value_71:
            value_77 = local_t2p_l2460_906edaa89e_1
            value_78 = value_77 + " Iterator.prototype.next called on incompatible receiver"
            value_79 = "Method " + value_78
            value_80 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_79, True)
            return value_80
        else:
            pass
        value_81 = local_t2p_l2462_b2c53a0912_24
        if value_81 is None:
            raise PortableFault(1, None)
        value_82 = value_81._value if not value_81._state else value_81.get()
        value_83 = (value_82._fields[3].get() if value_82._addressed & (1 << 3) else value_82._fields[3])
        value_84 = value_83
        if value_83:
            value_85 = local_t2p_l2464_84c289acfe_37
            value_86 = not (value_85)
            value_84 = value_86
        if value_84:
            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_88 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_87, True, True)
            return value_88
        else:
            pass
        value_89 = local_t2p_l2464_84c289acfe_37
        if value_89:
            value_90 = local_t2p_l2462_b2c53a0912_24
            if value_90 is None:
                raise PortableFault(1, None)
            value_91 = value_90._value if not value_90._state else value_90.get()
            value_92 = (value_91._fields[1].get() if value_91._addressed & (1 << 1) else value_91._fields[1])
            local_t2p_l2467_37015ba4b4_92 = value_92
            value_94 = local_t2p_l2462_b2c53a0912_24
            if value_94 is None:
                raise PortableFault(1, None)
            value_95 = value_94._value if not value_94._state else value_94.get()
            value_96 = (value_95._fields[0].get() if value_95._addressed & (1 << 0) else value_95._fields[0])
            value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_96, "length", True)
            value_98 = fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_97, True)
            local_t2p_l2468_49bea95f7b_98 = value_98
            value_100 = local_t2p_l2467_37015ba4b4_92
            value_101 = local_t2p_l2468_49bea95f7b_98
            value_102 = value_100 < value_101
            value_103 = value_102
            if value_102:
                value_104 = local_t2p_l2467_37015ba4b4_92
                value_105 = value_104 < 9007199254740991.0
                value_103 = value_105
            if value_103:
                value_106 = None
                try:
                    value_108 = local_t2p_l2462_b2c53a0912_24
                    if value_108 is None:
                        raise PortableFault(1, None)
                    value_109 = value_108._value if not value_108._state else value_108.get()
                    value_107 = value_109
                except PortableFault as value_110:
                    value_106 = value_110
                    value_107 = None
                value_111 = local_t2p_l2467_37015ba4b4_92
                value_112 = value_111 + 1.0
                if value_106 is not None:
                    raise value_106
                value_107._cell(1).value = value_112
                value_113 = None
                try:
                    value_115 = local_t2p_l2462_b2c53a0912_24
                    if value_115 is None:
                        raise PortableFault(1, None)
                    value_116 = value_115._value if not value_115._state else value_115.get()
                    value_114 = value_116
                except PortableFault as value_117:
                    value_113 = value_117
                    value_114 = None
                if value_113 is not None:
                    raise value_113
                value_114._cell(3).value = False
                value_118 = local_t2p_l2463_2848b3f9ca_28
                value_119 = value_118 == "array-keys"
                if value_119:
                    value_120 = local_t2p_l2467_37015ba4b4_92
                    value_121 = value_120
                    value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_121,))
                    value_123 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_122, False, True)
                    return value_123
                else:
                    pass
                value_124 = local_t2p_l2462_b2c53a0912_24
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124._value if not value_124._state else value_124.get()
                value_126 = (value_125._fields[0].get() if value_125._addressed & (1 << 0) else value_125._fields[0])
                value_127 = local_t2p_l2467_37015ba4b4_92
                local_t2p_l2469_0abe71dbcf_127 = value_127
                value_129 = local_t2p_l2469_0abe71dbcf_127
                value_130 = value_129 == 0.0
                if value_130:
                    value_131 = "0"
                else:
                    value_132 = local_t2p_l2469_0abe71dbcf_127
                    value_133 = _t2p_float_text(value_132, 64, "Decimal")
                    value_131 = value_133
                value_134 = value_131
                value_135 = "" + value_134
                value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_126, value_135, True)
                local_t2p_l2470_7d04291b05_136 = value_136
                value_138 = local_t2p_l2463_2848b3f9ca_28
                value_139 = value_138 == "array-entries"
                if value_139:
                    value_141 = local_t2p_l2467_37015ba4b4_92
                    value_142 = value_141
                    value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_142,))
                    value_144 = _Cell(value_143)
                    value_145 = local_t2p_l2470_7d04291b05_136
                    value_146 = _Cell(value_145)
                    value_147 = _Vector([value_144, value_146], 2)
                    local_t2p_l2471_eb2834472f_147 = _Cell(value_147)
                    value_149 = local_t2p_l2471_eb2834472f_147
                    value_150 = value_149
                    value_151 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_150, True)
                    value_140 = value_151
                else:
                    value_152 = local_t2p_l2470_7d04291b05_136
                    value_140 = value_152
                value_153 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_140, False, True)
                return value_153
            else:
                pass
            value_154 = None
            try:
                value_156 = local_t2p_l2462_b2c53a0912_24
                if value_156 is None:
                    raise PortableFault(1, None)
                value_157 = value_156._value if not value_156._state else value_156.get()
                value_155 = value_157
            except PortableFault as value_158:
                value_154 = value_158
                value_155 = None
            if value_154 is not None:
                raise value_154
            value_155._cell(1).value = 9007199254740991.0
        else:
            value_159 = local_t2p_l2462_b2c53a0912_24
            if value_159 is None:
                raise PortableFault(1, None)
            value_160 = value_159._value if not value_159._state else value_159.get()
            value_161 = (value_160._fields[0].get() if value_160._addressed & (1 << 0) else value_160._fields[0])
            value_162 = value_161.tag
            value_163 = value_162 == 5
            if value_163:
                value_164 = local_t2p_l2462_b2c53a0912_24
                if value_164 is None:
                    raise PortableFault(1, None)
                value_165 = value_164._value if not value_164._state else value_164.get()
                value_166 = (value_165._fields[0].get() if value_165._addressed & (1 << 0) else value_165._fields[0])
                if value_166.tag != 5:
                    raise PortableFault(1, None)
                value_167 = (value_166._payload[0] if type(value_166._payload) is tuple else value_166._payload[0].get())
                value_168 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300(state, value_167, True)
                local_t2p_l2472_1dd63f55ca_168 = value_168
                value_170 = local_t2p_l2462_b2c53a0912_24
                if value_170 is None:
                    raise PortableFault(1, None)
                value_171 = value_170._value if not value_170._state else value_170.get()
                value_172 = (value_171._fields[1].get() if value_171._addressed & (1 << 1) else value_171._fields[1])
                local_t2p_l2473_648257109e_172 = value_172
                value_174 = local_t2p_l2473_648257109e_172
                value_175 = local_t2p_l2472_1dd63f55ca_168
                if value_175 is None:
                    raise PortableFault(1, None)
                value_176 = value_175._value if not value_175._state else value_175.get()
                value_177 = len(value_176.cells)
                value_178 = int(value_177) & ((1 << 64) - 1)
                value_179 = float(value_178)
                value_180 = value_174 < value_179
                if value_180:
                    value_181 = local_t2p_l2472_1dd63f55ca_168
                    if value_181 is None:
                        raise PortableFault(1, None)
                    value_182 = value_181._value if not value_181._state else value_181.get()
                    value_183 = local_t2p_l2473_648257109e_172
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
                    value_186 = value_182.cells[value_185]
                    value_186 = value_186._value if not value_186._state else value_186.get()
                    value_187 = value_186 >= 55296.0
                    value_188 = value_187
                    if value_187:
                        value_189 = local_t2p_l2472_1dd63f55ca_168
                        if value_189 is None:
                            raise PortableFault(1, None)
                        value_190 = value_189._value if not value_189._state else value_189.get()
                        value_191 = local_t2p_l2473_648257109e_172
                        value_192 = value_191
                        if math.isnan(value_192):
                            value_192 = 0
                        elif math.isinf(value_192):
                            value_192 = ((1 << 64) - 1) if value_192 > 0 else 0
                        else:
                            value_192 = int(value_192)
                        value_193 = int(value_192) & ((1 << 64) - 1)
                        if value_193 < 0 or value_193 >= len(value_190.cells):
                            raise PortableFault(1, None)
                        value_194 = value_190.cells[value_193]
                        value_194 = value_194._value if not value_194._state else value_194.get()
                        value_195 = value_194 <= 56319.0
                        value_188 = value_195
                    value_196 = value_188
                    if value_188:
                        value_197 = local_t2p_l2472_1dd63f55ca_168
                        value_198 = local_t2p_l2473_648257109e_172
                        value_199 = local_t2p_l2472_1dd63f55ca_168
                        if value_199 is None:
                            raise PortableFault(1, None)
                        value_200 = value_199._value if not value_199._state else value_199.get()
                        value_201 = len(value_200.cells)
                        value_202 = int(value_201) & ((1 << 64) - 1)
                        value_203 = float(value_202)
                        value_204 = unit_232313f05355.fn_t2p_rt_core_ts_unpaired_160080____39e68c669e(state, value_197, value_198, value_203, True)
                        value_205 = not (value_204)
                        value_196 = value_205
                    local_t2p_l2474_9d82f96cae_205 = value_196
                    value_207 = None
                    try:
                        value_209 = local_t2p_l2462_b2c53a0912_24
                        if value_209 is None:
                            raise PortableFault(1, None)
                        value_210 = value_209._value if not value_209._state else value_209.get()
                        value_208 = value_210
                    except PortableFault as value_211:
                        value_207 = value_211
                        value_208 = None
                    value_212 = local_t2p_l2462_b2c53a0912_24
                    if value_212 is None:
                        raise PortableFault(1, None)
                    value_213 = value_212._value if not value_212._state else value_212.get()
                    value_214 = (value_213._fields[1].get() if value_213._addressed & (1 << 1) else value_213._fields[1])
                    value_215 = local_t2p_l2474_9d82f96cae_205
                    if value_215:
                        value_216 = 2.0
                    else:
                        value_216 = 1.0
                    value_217 = value_214 + value_216
                    if value_207 is not None:
                        raise value_207
                    value_208._cell(1).value = value_217
                    value_218 = local_t2p_l2472_1dd63f55ca_168
                    value_219 = local_t2p_l2473_648257109e_172
                    value_220 = local_t2p_l2462_b2c53a0912_24
                    if value_220 is None:
                        raise PortableFault(1, None)
                    value_221 = value_220._value if not value_220._state else value_220.get()
                    value_222 = (value_221._fields[1].get() if value_221._addressed & (1 << 1) else value_221._fields[1])
                    value_223 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_218, value_219, value_222, True)
                    value_224 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_223, False, True)
                    return value_224
                else:
                    pass
            else:
                value_225 = local_t2p_l2462_b2c53a0912_24
                if value_225 is None:
                    raise PortableFault(1, None)
                value_226 = value_225._value if not value_225._state else value_225.get()
                value_227 = (value_226._fields[0].get() if value_226._addressed & (1 << 0) else value_226._fields[0])
                value_228 = value_227.tag
                value_229 = value_228 == 4
                if value_229:
                    value_230 = local_t2p_l2462_b2c53a0912_24
                    if value_230 is None:
                        raise PortableFault(1, None)
                    value_231 = value_230._value if not value_230._state else value_230.get()
                    value_232 = (value_231._fields[1].get() if value_231._addressed & (1 << 1) else value_231._fields[1])
                    value_233 = local_t2p_l2462_b2c53a0912_24
                    if value_233 is None:
                        raise PortableFault(1, None)
                    value_234 = value_233._value if not value_233._state else value_233.get()
                    value_235 = (value_234._fields[0].get() if value_234._addressed & (1 << 0) else value_234._fields[0])
                    if value_235.tag != 4:
                        raise PortableFault(1, None)
                    value_236 = (value_235._payload[0] if type(value_235._payload) is tuple else value_235._payload[0].get())
                    value_237 = len(value_236)
                    value_238 = int(value_237) & ((1 << 64) - 1)
                    value_239 = float(value_238)
                    value_240 = value_232 < value_239
                    if value_240:
                        value_241 = local_t2p_l2462_b2c53a0912_24
                        if value_241 is None:
                            raise PortableFault(1, None)
                        value_242 = value_241._value if not value_241._state else value_241.get()
                        value_243 = (value_242._fields[0].get() if value_242._addressed & (1 << 0) else value_242._fields[0])
                        if value_243.tag != 4:
                            raise PortableFault(1, None)
                        value_244 = (value_243._payload[0] if type(value_243._payload) is tuple else value_243._payload[0].get())
                        value_245 = local_t2p_l2462_b2c53a0912_24
                        if value_245 is None:
                            raise PortableFault(1, None)
                        value_246 = value_245._value if not value_245._state else value_245.get()
                        value_247 = (value_246._fields[1].get() if value_246._addressed & (1 << 1) else value_246._fields[1])
                        value_248 = value_247
                        if math.isnan(value_248):
                            value_248 = 0
                        elif math.isinf(value_248):
                            value_248 = ((1 << 64) - 1) if value_248 > 0 else 0
                        else:
                            value_248 = int(value_248)
                        value_249 = int(value_248) & ((1 << 64) - 1)
                        if value_249 < 0 or value_249 >= len(value_244):
                            raise PortableFault(1, None)
                        value_250 = value_244[value_249]
                        value_251 = value_250
                        value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_251,))
                        local_t2p_l2475_4c16e8c6e2_252 = value_252
                        value_254 = None
                        try:
                            value_256 = local_t2p_l2462_b2c53a0912_24
                            if value_256 is None:
                                raise PortableFault(1, None)
                            value_257 = value_256._value if not value_256._state else value_256.get()
                            value_255 = value_257
                        except PortableFault as value_258:
                            value_254 = value_258
                            value_255 = None
                        value_259 = local_t2p_l2462_b2c53a0912_24
                        if value_259 is None:
                            raise PortableFault(1, None)
                        value_260 = value_259._value if not value_259._state else value_259.get()
                        value_261 = (value_260._fields[1].get() if value_260._addressed & (1 << 1) else value_260._fields[1])
                        value_262 = value_261 + 1.0
                        if value_254 is not None:
                            raise value_254
                        value_255._cell(1).value = value_262
                        value_263 = local_t2p_l2475_4c16e8c6e2_252
                        value_264 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_263, False, True)
                        return value_264
                    else:
                        pass
                else:
                    value_265 = local_t2p_l2462_b2c53a0912_24
                    if value_265 is None:
                        raise PortableFault(1, None)
                    value_266 = value_265._value if not value_265._state else value_265.get()
                    value_267 = (value_266._fields[0].get() if value_266._addressed & (1 << 0) else value_266._fields[0])
                    value_268 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_setData_288620____17f18fa49d(state, value_267, True)
                    local_t2p_l2476_09940a1f15_268 = value_268
                    while True:
                        value_270 = local_t2p_l2462_b2c53a0912_24
                        if value_270 is None:
                            raise PortableFault(1, None)
                        value_271 = value_270._value if not value_270._state else value_270.get()
                        value_272 = (value_271._fields[1].get() if value_271._addressed & (1 << 1) else value_271._fields[1])
                        value_273 = local_t2p_l2476_09940a1f15_268
                        if value_273 is None:
                            raise PortableFault(1, None)
                        value_274 = value_273._value if not value_273._state else value_273.get()
                        value_275 = (value_274._fields[0].get() if value_274._addressed & (1 << 0) else value_274._fields[0])
                        if value_275 is None:
                            raise PortableFault(1, None)
                        value_276 = value_275._value if not value_275._state else value_275.get()
                        value_277 = len(value_276.cells)
                        value_278 = int(value_277) & ((1 << 64) - 1)
                        value_279 = float(value_278)
                        value_280 = value_272 < value_279
                        value_281 = value_280
                        if not value_281:
                            break
                        try:
                            value_282 = local_t2p_l2462_b2c53a0912_24
                            if value_282 is None:
                                raise PortableFault(1, None)
                            value_283 = value_282._value if not value_282._state else value_282.get()
                            value_284 = (value_283._fields[1].get() if value_283._addressed & (1 << 1) else value_283._fields[1])
                            local_t2p_l2477_e40d9d8c69_284 = value_284
                            value_286 = None
                            try:
                                value_288 = local_t2p_l2462_b2c53a0912_24
                                if value_288 is None:
                                    raise PortableFault(1, None)
                                value_289 = value_288._value if not value_288._state else value_288.get()
                                value_287 = value_289
                            except PortableFault as value_290:
                                value_286 = value_290
                                value_287 = None
                            value_291 = local_t2p_l2462_b2c53a0912_24
                            if value_291 is None:
                                raise PortableFault(1, None)
                            value_292 = value_291._value if not value_291._state else value_291.get()
                            value_293 = (value_292._fields[1].get() if value_292._addressed & (1 << 1) else value_292._fields[1])
                            value_294 = value_293 + 1.0
                            if value_286 is not None:
                                raise value_286
                            value_287._cell(1).value = value_294
                            value_295 = local_t2p_l2476_09940a1f15_268
                            if value_295 is None:
                                raise PortableFault(1, None)
                            value_296 = value_295._value if not value_295._state else value_295.get()
                            value_297 = (value_296._fields[2].get() if value_296._addressed & (1 << 2) else value_296._fields[2])
                            if value_297 is None:
                                raise PortableFault(1, None)
                            value_298 = value_297._value if not value_297._state else value_297.get()
                            value_299 = local_t2p_l2477_e40d9d8c69_284
                            value_300 = value_299
                            if math.isnan(value_300):
                                value_300 = 0
                            elif math.isinf(value_300):
                                value_300 = ((1 << 64) - 1) if value_300 > 0 else 0
                            else:
                                value_300 = int(value_300)
                            value_301 = int(value_300) & ((1 << 64) - 1)
                            if value_301 < 0 or value_301 >= len(value_298.cells):
                                raise PortableFault(1, None)
                            value_302 = value_298.cells[value_301]
                            value_302 = value_302._value if not value_302._state else value_302.get()
                            if value_302:
                                value_303 = local_t2p_l2476_09940a1f15_268
                                if value_303 is None:
                                    raise PortableFault(1, None)
                                value_304 = value_303._value if not value_303._state else value_303.get()
                                value_305 = (value_304._fields[0].get() if value_304._addressed & (1 << 0) else value_304._fields[0])
                                if value_305 is None:
                                    raise PortableFault(1, None)
                                value_306 = value_305._value if not value_305._state else value_305.get()
                                value_307 = local_t2p_l2477_e40d9d8c69_284
                                value_308 = value_307
                                if math.isnan(value_308):
                                    value_308 = 0
                                elif math.isinf(value_308):
                                    value_308 = ((1 << 64) - 1) if value_308 > 0 else 0
                                else:
                                    value_308 = int(value_308)
                                value_309 = int(value_308) & ((1 << 64) - 1)
                                if value_309 < 0 or value_309 >= len(value_306.cells):
                                    raise PortableFault(1, None)
                                value_310 = value_306.cells[value_309]
                                value_310 = value_310._value if not value_310._state else value_310.get()
                                local_t2p_l2478_b2fda79303_310 = value_310
                                value_312 = local_t2p_l2476_09940a1f15_268
                                if value_312 is None:
                                    raise PortableFault(1, None)
                                value_313 = value_312._value if not value_312._state else value_312.get()
                                value_314 = (value_313._fields[1].get() if value_313._addressed & (1 << 1) else value_313._fields[1])
                                if value_314 is None:
                                    raise PortableFault(1, None)
                                value_315 = value_314._value if not value_314._state else value_314.get()
                                value_316 = local_t2p_l2477_e40d9d8c69_284
                                value_317 = value_316
                                if math.isnan(value_317):
                                    value_317 = 0
                                elif math.isinf(value_317):
                                    value_317 = ((1 << 64) - 1) if value_317 > 0 else 0
                                else:
                                    value_317 = int(value_317)
                                value_318 = int(value_317) & ((1 << 64) - 1)
                                if value_318 < 0 or value_318 >= len(value_315.cells):
                                    raise PortableFault(1, None)
                                value_319 = value_315.cells[value_318]
                                value_319 = value_319._value if not value_319._state else value_319.get()
                                local_t2p_l2479_deeb509f92_319 = value_319
                                value_321 = local_t2p_l2463_2848b3f9ca_28
                                value_322 = value_321 == "map-entries"
                                if value_322:
                                    def value_323():
                                        nonlocal local_t2p_l2459_fbdadc2596_0, local_t2p_l2460_906edaa89e_1, local_t2p_l2463_2848b3f9ca_28, local_t2p_l2464_84c289acfe_37, local_t2p_l2465_780bb27ad6_46, local_t2p_l2466_3e6af022c2_52, local_t2p_l2477_e40d9d8c69_284
                                        value_324 = local_t2p_l2478_b2fda79303_310
                                        value_325 = _Cell(value_324)
                                        value_326 = local_t2p_l2479_deeb509f92_319
                                        value_327 = _Cell(value_326)
                                        value_328 = _Vector([value_325, value_327], 2)
                                        local_t2p_l2480_39ca7350e3_328 = _Cell(value_328)
                                        value_330 = local_t2p_l2480_39ca7350e3_328
                                        value_331 = value_330
                                        value_332 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_331, True)
                                        value_333 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_332, False, True)
                                        return (value_333,)
                                    _forwarded = value_323()
                                    if _forwarded is not None:
                                        return _forwarded[0]
                                else:
                                    pass
                                value_334 = local_t2p_l2463_2848b3f9ca_28
                                value_335 = value_334 == "set-entries"
                                if value_335:
                                    def value_336():
                                        nonlocal local_t2p_l2459_fbdadc2596_0, local_t2p_l2460_906edaa89e_1, local_t2p_l2463_2848b3f9ca_28, local_t2p_l2464_84c289acfe_37, local_t2p_l2465_780bb27ad6_46, local_t2p_l2466_3e6af022c2_52, local_t2p_l2477_e40d9d8c69_284
                                        value_337 = local_t2p_l2478_b2fda79303_310
                                        value_338 = _Cell(value_337)
                                        value_339 = local_t2p_l2478_b2fda79303_310
                                        value_340 = _Cell(value_339)
                                        value_341 = _Vector([value_338, value_340], 2)
                                        local_t2p_l2481_fb58b9ced0_341 = _Cell(value_341)
                                        value_343 = local_t2p_l2481_fb58b9ced0_341
                                        value_344 = value_343
                                        value_345 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_344, True)
                                        value_346 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_345, False, True)
                                        return (value_346,)
                                    _forwarded = value_336()
                                    if _forwarded is not None:
                                        return _forwarded[0]
                                else:
                                    pass
                                value_347 = local_t2p_l2463_2848b3f9ca_28
                                value_348 = value_347 == "map-values"
                                if value_348:
                                    value_350 = local_t2p_l2479_deeb509f92_319
                                    value_349 = value_350
                                else:
                                    value_351 = local_t2p_l2478_b2fda79303_310
                                    value_349 = value_351
                                value_352 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_349, False, True)
                                return value_352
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
        value_353 = None
        try:
            value_355 = local_t2p_l2462_b2c53a0912_24
            if value_355 is None:
                raise PortableFault(1, None)
            value_356 = value_355._value if not value_355._state else value_355.get()
            value_354 = value_356
        except PortableFault as value_357:
            value_353 = value_357
            value_354 = None
        if value_353 is not None:
            raise value_353
        value_354._cell(3).value = True
        value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_359 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_358, True, True)
        return value_359
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127 = False
def fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, local_t2p_l2491_5427362200_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127"
    if not _by_value:
        local_t2p_l2491_5427362200_0 = local_t2p_l2491_5427362200_0._value if not local_t2p_l2491_5427362200_0._state else local_t2p_l2491_5427362200_0.get()
    global _linked_fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127 = True
    try:
        value_2 = local_t2p_l2491_5427362200_0
        value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_acquireIterator_284568____2fdc4be384(state, value_2, "", False, True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6 = False
def fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6(state, local_t2p_l2550_631005aba6_0, local_t2p_l2551_8c75d7a2aa_1, local_t2p_l2552_532de5ce98_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6"
    if not _by_value:
        local_t2p_l2550_631005aba6_0 = local_t2p_l2550_631005aba6_0._value if not local_t2p_l2550_631005aba6_0._state else local_t2p_l2550_631005aba6_0.get()
        local_t2p_l2551_8c75d7a2aa_1 = local_t2p_l2551_8c75d7a2aa_1._value if not local_t2p_l2551_8c75d7a2aa_1._state else local_t2p_l2551_8c75d7a2aa_1.get()
        local_t2p_l2552_532de5ce98_2 = local_t2p_l2552_532de5ce98_2._value if not local_t2p_l2552_532de5ce98_2._state else local_t2p_l2552_532de5ce98_2.get()
    global _linked_fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6 = True
    try:
        value_4 = local_t2p_l2550_631005aba6_0
        value_5 = value_4 + ".prototype."
        value_6 = "Method " + value_5
        value_7 = local_t2p_l2551_8c75d7a2aa_1
        value_8 = value_7 + " called on incompatible receiver "
        value_9 = local_t2p_l2552_532de5ce98_2
        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_9, True)
        value_11 = value_10 + ""
        value_12 = value_8 + value_11
        value_13 = value_6 + value_12
        value_14 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_13, True)
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakGet_295448____95b850950c = False
def fn_t2p_rt_core_ts_weakGet_295448____95b850950c(state, local_t2p_l2562_38437dc815_0, local_t2p_l2563_945700f8cb_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_weakGet_295448____95b850950c"
    if not _by_value:
        local_t2p_l2562_38437dc815_0 = local_t2p_l2562_38437dc815_0._value if not local_t2p_l2562_38437dc815_0._state else local_t2p_l2562_38437dc815_0.get()
        local_t2p_l2563_945700f8cb_1 = local_t2p_l2563_945700f8cb_1._value if not local_t2p_l2563_945700f8cb_1._state else local_t2p_l2563_945700f8cb_1.get()
    global _linked_fn_t2p_rt_core_ts_weakGet_295448____95b850950c, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakGet_295448____95b850950c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakGet_295448____95b850950c = True
    try:
        value_3 = local_t2p_l2562_38437dc815_0
        value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99(state, value_3, "WeakMap", "get", True)
        local_t2p_l2564_b16b5e73f4_4 = value_4
        value_6 = local_t2p_l2563_945700f8cb_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l2565_90f0dea003_7 = value_7
        value_9 = local_t2p_l2565_90f0dea003_7
        value_10 = value_9.tag
        value_11 = value_10 == 7
        if value_11:
            value_12 = local_t2p_l2564_b16b5e73f4_4
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
            value_15 = local_t2p_l2565_90f0dea003_7
            if value_15.tag != 7:
                raise PortableFault(1, None)
            value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            if not isinstance(value_14, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_14.check(state._heap, value_16, 1, "t2p: invalid weak-table handle")
            value_18 = value_14.entries.get(id(value_16))
            if value_18 is None:
                value_19 = value_17
            else:
                value_19 = value_18[1]
            value_20 = value_19
            return value_20
        else:
            pass
        value_21 = local_t2p_l2565_90f0dea003_7
        value_22 = value_21.tag
        value_23 = value_22 == 6
        value_24 = value_23
        if value_23:
            value_25 = local_t2p_l2565_90f0dea003_7
            if value_25.tag != 6:
                raise PortableFault(1, None)
            value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
            value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_weakSymbolEligible_291379_9df32b210c(state, value_26, True)
            value_24 = value_27
        if value_24:
            value_28 = local_t2p_l2564_b16b5e73f4_4
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
            value_31 = local_t2p_l2565_90f0dea003_7
            if value_31.tag != 6:
                raise PortableFault(1, None)
            value_32 = (value_31._payload[0] if type(value_31._payload) is tuple else value_31._payload[0].get())
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            if not isinstance(value_30, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_30.check(state._heap, value_32, 1, "t2p: invalid weak-table handle")
            value_34 = value_30.entries.get(id(value_32))
            if value_34 is None:
                value_35 = value_33
            else:
                value_35 = value_34[1]
            value_36 = value_35
            return value_36
        else:
            pass
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_37
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_collectionErrorDataString_1979e47871 = False
def fn_t2p_rt_core_ts_collectionErrorDataString_1979e47871(state, local_t2p_l2599_945dfb595f_0, local_t2p_l2600_2d595c7e9d_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_collectionErrorDataString_1979e47871"
    if not _by_value:
        local_t2p_l2599_945dfb595f_0 = local_t2p_l2599_945dfb595f_0._value if not local_t2p_l2599_945dfb595f_0._state else local_t2p_l2599_945dfb595f_0.get()
        local_t2p_l2600_2d595c7e9d_1 = local_t2p_l2600_2d595c7e9d_1._value if not local_t2p_l2600_2d595c7e9d_1._state else local_t2p_l2600_2d595c7e9d_1.get()
    global _linked_fn_t2p_rt_core_ts_collectionErrorDataString_1979e47871, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_collectionErrorDataString_1979e47871:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_collectionErrorDataString_1979e47871 = True
    try:
        value_3 = local_t2p_l2599_945dfb595f_0
        local_t2p_l2601_3d6a60b0eb_3 = _Cell(value_3)
        while True:
            value_5 = local_t2p_l2601_3d6a60b0eb_3._value if not local_t2p_l2601_3d6a60b0eb_3._state else local_t2p_l2601_3d6a60b0eb_3.get()
            value_6 = value_5.tag
            value_7 = value_6 == 7
            value_8 = value_7
            if not value_8:
                break
            try:
                value_9 = local_t2p_l2601_3d6a60b0eb_3._value if not local_t2p_l2601_3d6a60b0eb_3._state else local_t2p_l2601_3d6a60b0eb_3.get()
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
                local_t2p_l2602_68ee85f8b3_10 = value_10
                value_12 = local_t2p_l2602_68ee85f8b3_10
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
                value_15 = _storage._read_tag_f170232bf178d6(value_14, None)
                value_16 = value_15 != 0
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l2602_68ee85f8b3_10
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18._value if not value_18._state else value_18.get()
                    value_20 = (value_19._fields[6].get() if value_19._addressed & (1 << 6) else value_19._fields[6])
                    value_21 = _storage._read_tag_f170232bf178d6(value_20, None)
                    value_22 = value_21 != 12
                    value_17 = value_22
                if value_17:
                    value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: collection Error diagnostics need ordinary prototype data", True)
                    return ""
                else:
                    pass
                value_24 = local_t2p_l2602_68ee85f8b3_10
                value_25 = local_t2p_l2600_2d595c7e9d_1
                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_24, value_25, True)
                local_t2p_l2603_084089738a_26 = value_26
                value_28 = local_t2p_l2603_084089738a_26
                value_29 = value_28 >= 0.0
                if value_29:
                    value_30 = local_t2p_l2602_68ee85f8b3_10
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = local_t2p_l2603_084089738a_26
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
                    value_37 = value_33.cells[value_36]
                    value_37 = value_37._value if not value_37._state else value_37.get()
                    local_t2p_l2604_3f0dd93e69_37 = value_37
                    value_39 = local_t2p_l2604_3f0dd93e69_37
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = (value_40._fields[4].get() if value_40._addressed & (1 << 4) else value_40._fields[4])
                    if value_41:
                        return ""
                    else:
                        pass
                    value_42 = local_t2p_l2602_68ee85f8b3_10
                    value_43 = local_t2p_l2604_3f0dd93e69_37
                    value_44 = unit_de618a50001c.fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931(state, value_42, value_43, True)
                    local_t2p_l2605_62ffa0b13a_44 = value_44
                    value_46 = local_t2p_l2605_62ffa0b13a_44
                    value_47 = value_46.tag
                    value_48 = value_47 == 4
                    if value_48:
                        value_50 = local_t2p_l2605_62ffa0b13a_44
                        if value_50.tag != 4:
                            raise PortableFault(1, None)
                        value_51 = (value_50._payload[0] if type(value_50._payload) is tuple else value_50._payload[0].get())
                        value_49 = value_51
                    else:
                        value_49 = ""
                    return value_49
                else:
                    pass
                value_52 = local_t2p_l2602_68ee85f8b3_10
                value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_52, True)
                local_t2p_l2601_3d6a60b0eb_3._value = value_53
                local_t2p_l2601_3d6a60b0eb_3._state = 0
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
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakInitialize_301183____091752b79a = False
def fn_t2p_rt_core_ts_weakInitialize_301183____091752b79a(state, local_t2p_l2624_5b39513ebe_0, local_t2p_l2625_0ac5c67c67_1, local_t2p_l2626_7b4300c799_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_weakInitialize_301183____091752b79a"
    if not _by_value:
        local_t2p_l2624_5b39513ebe_0 = local_t2p_l2624_5b39513ebe_0._value if not local_t2p_l2624_5b39513ebe_0._state else local_t2p_l2624_5b39513ebe_0.get()
        local_t2p_l2625_0ac5c67c67_1 = local_t2p_l2625_0ac5c67c67_1._value if not local_t2p_l2625_0ac5c67c67_1._state else local_t2p_l2625_0ac5c67c67_1.get()
        local_t2p_l2626_7b4300c799_2 = local_t2p_l2626_7b4300c799_2._value if not local_t2p_l2626_7b4300c799_2._state else local_t2p_l2626_7b4300c799_2.get()
    global _linked_fn_t2p_rt_core_ts_weakInitialize_301183____091752b79a, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_weakInitialize_301183____091752b79a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_weakInitialize_301183____091752b79a = True
    try:
        value_4 = local_t2p_l2624_5b39513ebe_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing weak collection constructor receiver", True)
            return value_7
        else:
            pass
        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_newWeakStorage_291087____4b0a244f4f(state)
        local_t2p_l2627_8f038299e1_8 = value_8
        value_10 = None
        try:
            value_12 = local_t2p_l2624_5b39513ebe_0
            if value_12.tag != 7:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_11 = value_14
        except PortableFault as value_15:
            value_10 = value_15
            value_11 = None
        value_16 = local_t2p_l2626_7b4300c799_2
        if value_16:
            value_18 = local_t2p_l2627_8f038299e1_8
            value_19 = value_18
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(20, (value_19,))
            value_17 = value_20
        else:
            value_21 = local_t2p_l2627_8f038299e1_8
            value_22 = value_21
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(19, (value_22,))
            value_17 = value_23
        if value_10 is not None:
            raise value_10
        value_11._cell(6).value = _storage._store_f170232bf178d6(value_11._cell(6).value, value_17)
        value_24 = local_t2p_l2624_5b39513ebe_0
        value_25 = local_t2p_l2625_0ac5c67c67_1
        value_26 = local_t2p_l2626_7b4300c799_2
        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f(state, value_24, value_25, value_26, True)
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6 = False
def fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6(state, local_t2p_l2675_9c086e6359_0, local_t2p_l2676_d621fb9f8b_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6"
    if not _by_value:
        local_t2p_l2675_9c086e6359_0 = local_t2p_l2675_9c086e6359_0._value if not local_t2p_l2675_9c086e6359_0._state else local_t2p_l2675_9c086e6359_0.get()
        local_t2p_l2676_d621fb9f8b_1 = local_t2p_l2676_d621fb9f8b_1._value if not local_t2p_l2676_d621fb9f8b_1._state else local_t2p_l2676_d621fb9f8b_1.get()
    global _linked_fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6 = True
    try:
        value_3 = local_t2p_l2675_9c086e6359_0
        value_4 = local_t2p_l2676_d621fb9f8b_1
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898(state, value_3, value_4, True)
        local_t2p_l2677_c0b0a795d2_5 = value_5
        value_7 = local_t2p_l2677_c0b0a795d2_5
        value_8 = value_7 < 0.0
        if value_8:
            return False
        else:
            pass
        value_9 = None
        try:
            value_11 = local_t2p_l2675_9c086e6359_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_10 = value_14
        except PortableFault as value_15:
            value_9 = value_15
            value_10 = None
        value_16 = local_t2p_l2677_c0b0a795d2_5
        value_17 = value_16
        if math.isnan(value_17):
            value_17 = 0
        elif math.isinf(value_17):
            value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
        else:
            value_17 = int(value_17)
        value_18 = int(value_17) & ((1 << 64) - 1)
        if value_9 is not None:
            raise value_9
        if value_18 < 0 or value_18 >= len(value_10.cells):
            raise PortableFault(1, None)
        value_10.cells[value_18].value = False
        value_19 = None
        try:
            value_21 = local_t2p_l2675_9c086e6359_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_20 = value_24
        except PortableFault as value_25:
            value_19 = value_25
            value_20 = None
        value_26 = local_t2p_l2677_c0b0a795d2_5
        value_27 = value_26
        if math.isnan(value_27):
            value_27 = 0
        elif math.isinf(value_27):
            value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
        else:
            value_27 = int(value_27)
        value_28 = int(value_27) & ((1 << 64) - 1)
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        if value_19 is not None:
            raise value_19
        if value_28 < 0 or value_28 >= len(value_20.cells):
            raise PortableFault(1, None)
        value_20.cells[value_28].value = value_29
        value_30 = None
        try:
            value_32 = local_t2p_l2675_9c086e6359_0
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_31 = value_35
        except PortableFault as value_36:
            value_30 = value_36
            value_31 = None
        value_37 = local_t2p_l2677_c0b0a795d2_5
        value_38 = value_37
        if math.isnan(value_38):
            value_38 = 0
        elif math.isinf(value_38):
            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
        else:
            value_38 = int(value_38)
        value_39 = int(value_38) & ((1 << 64) - 1)
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        if value_30 is not None:
            raise value_30
        if value_39 < 0 or value_39 >= len(value_31.cells):
            raise PortableFault(1, None)
        value_31.cells[value_39].value = value_40
        value_41 = None
        try:
            value_43 = local_t2p_l2675_9c086e6359_0
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_42 = value_44
        except PortableFault as value_45:
            value_41 = value_45
            value_42 = None
        value_46 = local_t2p_l2675_9c086e6359_0
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = (value_47._fields[3].get() if value_47._addressed & (1 << 3) else value_47._fields[3])
        value_49 = value_48 - 1.0
        if value_41 is not None:
            raise value_41
        value_42._cell(3).value = value_49
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mapClear_310522____291681afe0 = False
def fn_t2p_rt_core_ts_mapClear_310522____291681afe0(state, local_t2p_l2711_8a6a3db1e7_0, local_t2p_l2712_173d379e21_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mapClear_310522____291681afe0"
    if not _by_value:
        local_t2p_l2711_8a6a3db1e7_0 = local_t2p_l2711_8a6a3db1e7_0._value if not local_t2p_l2711_8a6a3db1e7_0._state else local_t2p_l2711_8a6a3db1e7_0.get()
    global _linked_fn_t2p_rt_core_ts_mapClear_310522____291681afe0, unit_51fda80c043a, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapClear_310522____291681afe0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapClear_310522____291681afe0 = True
    try:
        value_3 = local_t2p_l2711_8a6a3db1e7_0
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_3, "clear", True)
        value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_entriesClear_307480____0354312898(state, value_4, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2 = False
def fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, local_t2p_l2797_785b1071ba_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2"
    if not _by_value:
        local_t2p_l2797_785b1071ba_0 = local_t2p_l2797_785b1071ba_0._value if not local_t2p_l2797_785b1071ba_0._state else local_t2p_l2797_785b1071ba_0.get()
    global _linked_fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2 = True
    try:
        value_2 = local_t2p_l2797_785b1071ba_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        if value_4:
            value_5 = local_t2p_l2797_785b1071ba_0
            if value_5.tag != 7:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
            value_9 = _storage._copy_f170232bf178d6(value_8, False)
            local_t2p_l2798_e115780eee_9 = value_9
            value_11 = local_t2p_l2798_e115780eee_9
            value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
            value_13 = value_12 == 28
            if value_13:
                value_14 = local_t2p_l2798_e115780eee_9
                if value_14.tag != 28:
                    raise PortableFault(1, None)
                value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                return value_17
            else:
                pass
        else:
            pass
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid private for-in state", True)
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayFromLike_361705____49222f9d8a = False
def fn_t2p_rt_core_ts_arrayFromLike_361705____49222f9d8a(state, local_t2p_l3166_51f7872747_0, local_t2p_l3167_bb8f56a009_1, local_t2p_l3168_2214c4ec3c_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayFromLike_361705____49222f9d8a"
    if not _by_value:
        local_t2p_l3166_51f7872747_0 = local_t2p_l3166_51f7872747_0._value if not local_t2p_l3166_51f7872747_0._state else local_t2p_l3166_51f7872747_0.get()
        local_t2p_l3167_bb8f56a009_1 = local_t2p_l3167_bb8f56a009_1._value if not local_t2p_l3167_bb8f56a009_1._state else local_t2p_l3167_bb8f56a009_1.get()
        local_t2p_l3168_2214c4ec3c_2 = local_t2p_l3168_2214c4ec3c_2._value if not local_t2p_l3168_2214c4ec3c_2._state else local_t2p_l3168_2214c4ec3c_2.get()
    global _linked_fn_t2p_rt_core_ts_arrayFromLike_361705____49222f9d8a, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayFromLike_361705____49222f9d8a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayFromLike_361705____49222f9d8a = True
    try:
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l3166_51f7872747_0
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_7], 1)
        local_t2p_l3169_a3689205f2_8 = _Cell(value_8)
        value_10 = local_t2p_l3169_a3689205f2_8
        value_11 = value_10
        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_5, value_11, True)
        local_t2p_l3170_ad4b4d301a_12 = value_12
        value_14 = local_t2p_l3170_ad4b4d301a_12
        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a(state, value_14, True)
        local_t2p_l3171_a9d1554442_15 = value_15
        value_17 = local_t2p_l3171_a9d1554442_15
        value_18 = value_17 > 4294967295.0
        if value_18:
            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_19, "Invalid array length", True)
            value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_20, True)
            return value_21
        else:
            pass
        value_22 = _Vector([], 0)
        local_t2p_l3172_7fe50d621f_22 = _Cell(value_22)
        value_24 = local_t2p_l3172_7fe50d621f_22
        value_25 = value_24
        local_t2p_l3173_821a3e4d8e_25 = value_25
        local_t2p_l3174_247a6b1ad1_26 = 0.0
        while True:
            value_28 = local_t2p_l3174_247a6b1ad1_26
            value_29 = local_t2p_l3171_a9d1554442_15
            value_30 = value_28 < value_29
            value_31 = value_30
            if not value_31:
                break
            try:
                value_32 = local_t2p_l3170_ad4b4d301a_12
                value_33 = local_t2p_l3174_247a6b1ad1_26
                local_t2p_l3175_ddd25f9eec_33 = value_33
                value_35 = local_t2p_l3175_ddd25f9eec_33
                value_36 = value_35 == 0.0
                if value_36:
                    value_37 = "0"
                else:
                    value_38 = local_t2p_l3175_ddd25f9eec_33
                    value_39 = _t2p_float_text(value_38, 64, "Decimal")
                    value_37 = value_39
                value_40 = value_37
                value_41 = "" + value_40
                value_42 = value_41
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_43, True)
                local_t2p_l3176_6234fea182_44 = value_44
                value_46 = local_t2p_l3173_821a3e4d8e_25
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_48 = local_t2p_l3167_bb8f56a009_1
                value_49 = value_48.tag
                value_50 = value_49 == 0
                if value_50:
                    value_52 = local_t2p_l3176_6234fea182_44
                    value_51 = value_52
                else:
                    value_53 = local_t2p_l3167_bb8f56a009_1
                    value_54 = local_t2p_l3168_2214c4ec3c_2
                    value_55 = local_t2p_l3176_6234fea182_44
                    value_56 = _Cell(value_55)
                    value_57 = local_t2p_l3174_247a6b1ad1_26
                    value_58 = value_57
                    value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_58,))
                    value_60 = _Cell(value_59)
                    value_61 = _Vector([value_56, value_60], 2)
                    local_t2p_l3177_c1217855ad_61 = _Cell(value_61)
                    value_63 = local_t2p_l3177_c1217855ad_61
                    value_64 = value_63
                    value_65 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_53, value_54, value_64, True)
                    value_51 = value_65
                value_66 = value_47.capacity
                try:
                    value_47.cells.append(_Cell(value_51))
                    value_67 = len(value_47.cells)
                    value_47.capacity = value_66 if value_67 <= value_66 else max(value_67, max(1, value_66 * 2))
                    if value_47.capacity != value_66:
                        value_47.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_68 = local_t2p_l3174_247a6b1ad1_26
                value_69 = value_68 + 1.0
                local_t2p_l3174_247a6b1ad1_26 = value_69
            except _Continue:
                continue
            except _Break:
                break
        value_70 = local_t2p_l3173_821a3e4d8e_25
        value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_70, True)
        return value_71
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_objectConstruct_363624____2f49165b00(state, local_t2p_l3185_a63379f993_0, local_t2p_l3186_8ceb180a2d_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectConstruct_363624____2f49165b00"
    if not _by_value:
        local_t2p_l3185_a63379f993_0 = local_t2p_l3185_a63379f993_0._value if not local_t2p_l3185_a63379f993_0._state else local_t2p_l3185_a63379f993_0.get()
    _leaf_result = None
    value_3 = local_t2p_l3185_a63379f993_0
    _leaf_result = value_3
    return _leaf_result

_linked_fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc = False
def fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc(state, local_t2p_l3262_f0e64142cb_0, local_t2p_l3263_280108fc7f_1, local_t2p_l3264_8a226ad5bb_2, local_t2p_l3265_9f7e57829d_3, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc"
    if not _by_value:
        local_t2p_l3262_f0e64142cb_0 = local_t2p_l3262_f0e64142cb_0._value if not local_t2p_l3262_f0e64142cb_0._state else local_t2p_l3262_f0e64142cb_0.get()
        local_t2p_l3263_280108fc7f_1 = local_t2p_l3263_280108fc7f_1._value if not local_t2p_l3263_280108fc7f_1._state else local_t2p_l3263_280108fc7f_1.get()
        local_t2p_l3264_8a226ad5bb_2 = local_t2p_l3264_8a226ad5bb_2._value if not local_t2p_l3264_8a226ad5bb_2._state else local_t2p_l3264_8a226ad5bb_2.get()
        local_t2p_l3265_9f7e57829d_3 = local_t2p_l3265_9f7e57829d_3._value if not local_t2p_l3265_9f7e57829d_3._state else local_t2p_l3265_9f7e57829d_3.get()
    global _linked_fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc = True
    try:
        value_5 = local_t2p_l3263_280108fc7f_1
        value_6 = local_t2p_l3264_8a226ad5bb_2
        value_7 = value_5 >= value_6
        if value_7:
            if 0.0 == 0.0:
                value_8 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_8 = 0.0 / 0.0
            return value_8
        else:
            pass
        local_t2p_l3266_a268427019_8 = 0.0
        value_10 = local_t2p_l3263_280108fc7f_1
        local_t2p_l3267_09875f257f_10 = value_10
        while True:
            value_12 = local_t2p_l3267_09875f257f_10
            value_13 = local_t2p_l3264_8a226ad5bb_2
            value_14 = value_12 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l3262_f0e64142cb_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l3267_09875f257f_10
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
                value_21 = value_17.cells[value_20]
                value_21 = value_21._value if not value_21._state else value_21.get()
                value_22 = local_t2p_l3265_9f7e57829d_3
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_digitValue_374058____f96b320a8e(state, value_21, value_22, True)
                local_t2p_l3268_acd627d0bb_23 = value_23
                value_25 = local_t2p_l3268_acd627d0bb_23
                value_26 = value_25 < 0.0
                if value_26:
                    if 0.0 == 0.0:
                        value_27 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                    else:
                        value_27 = 0.0 / 0.0
                    return value_27
                else:
                    pass
                value_28 = local_t2p_l3266_a268427019_8
                value_29 = local_t2p_l3265_9f7e57829d_3
                value_30 = value_28 * value_29
                value_31 = local_t2p_l3268_acd627d0bb_23
                value_32 = value_30 + value_31
                local_t2p_l3266_a268427019_8 = value_32
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_33 = local_t2p_l3267_09875f257f_10
                value_34 = value_33 + 1.0
                local_t2p_l3267_09875f257f_10 = value_34
            except _Continue:
                continue
            except _Break:
                break
        value_35 = local_t2p_l3266_a268427019_8
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsToInt32_377934____c93e17ce48(state, local_t2p_l3294_5eb8c8f3f4_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToInt32_377934____c93e17ce48"
    if not _by_value:
        local_t2p_l3294_5eb8c8f3f4_0 = local_t2p_l3294_5eb8c8f3f4_0._value if not local_t2p_l3294_5eb8c8f3f4_0._state else local_t2p_l3294_5eb8c8f3f4_0.get()
    try:
        value_2 = local_t2p_l3294_5eb8c8f3f4_0
        value_3 = fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_2, True)
        local_t2p_l3295_3bf6f7cfa3_3 = value_3
        value_5 = local_t2p_l3295_3bf6f7cfa3_3
        if 0.0 == 0.0:
            value_6 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
        else:
            value_6 = 1.0 / 0.0
        value_7 = value_5 == value_6
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l3295_3bf6f7cfa3_3
            value_10 = -(1.0)
            if 0.0 == 0.0:
                value_11 = float('nan') if value_10 == 0.0 or math.isnan(value_10) else math.copysign(float('inf'), value_10 * math.copysign(1.0, 0.0))
            else:
                value_11 = value_10 / 0.0
            value_12 = value_9 == value_11
            value_8 = value_12
        if value_8:
            return 0.0
        else:
            pass
        value_13 = local_t2p_l3295_3bf6f7cfa3_3
        if 4294967296.0 == 0.0:
            value_14 = float('nan')
        else:
            try:
                value_14 = math.fmod(value_13, 4294967296.0)
            except ValueError:
                value_14 = float('nan')
        local_t2p_l3296_79c1228758_14 = value_14
        value_16 = local_t2p_l3296_79c1228758_14
        value_17 = value_16 == 0.0
        if value_17:
            return 0.0
        else:
            pass
        value_18 = local_t2p_l3296_79c1228758_14
        value_19 = value_18 < 0.0
        if value_19:
            value_20 = local_t2p_l3296_79c1228758_14
            value_21 = value_20 + 4294967296.0
            local_t2p_l3296_79c1228758_14 = value_21
        else:
            pass
        value_22 = local_t2p_l3296_79c1228758_14
        value_23 = value_22 >= 2147483648.0
        if value_23:
            value_25 = local_t2p_l3296_79c1228758_14
            value_26 = value_25 - 4294967296.0
            value_24 = value_26
        else:
            value_27 = local_t2p_l3296_79c1228758_14
            value_24 = value_27
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_positiveRoot_383929____6d1be81042(state, local_t2p_l3377_341d354dee_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_positiveRoot_383929____6d1be81042"
    if not _by_value:
        local_t2p_l3377_341d354dee_0 = local_t2p_l3377_341d354dee_0._value if not local_t2p_l3377_341d354dee_0._state else local_t2p_l3377_341d354dee_0.get()
    try:
        value_2 = local_t2p_l3377_341d354dee_0
        local_t2p_l3378_58aed99cc7_2 = value_2
        local_t2p_l3379_48cb190f7e_3 = 1.0
        while True:
            value_5 = local_t2p_l3378_58aed99cc7_2
            value_6 = value_5 >= 4.0
            value_7 = value_6
            if not value_7:
                break
            try:
                value_8 = local_t2p_l3378_58aed99cc7_2
                if 4.0 == 0.0:
                    value_9 = float('nan') if value_8 == 0.0 or math.isnan(value_8) else math.copysign(float('inf'), value_8 * math.copysign(1.0, 4.0))
                else:
                    value_9 = value_8 / 4.0
                local_t2p_l3378_58aed99cc7_2 = value_9
                value_10 = local_t2p_l3379_48cb190f7e_3
                value_11 = value_10 * 2.0
                local_t2p_l3379_48cb190f7e_3 = value_11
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
        while True:
            value_12 = local_t2p_l3378_58aed99cc7_2
            value_13 = value_12 < 1.0
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l3378_58aed99cc7_2
                value_16 = value_15 * 4.0
                local_t2p_l3378_58aed99cc7_2 = value_16
                value_17 = local_t2p_l3379_48cb190f7e_3
                if 2.0 == 0.0:
                    value_18 = float('nan') if value_17 == 0.0 or math.isnan(value_17) else math.copysign(float('inf'), value_17 * math.copysign(1.0, 2.0))
                else:
                    value_18 = value_17 / 2.0
                local_t2p_l3379_48cb190f7e_3 = value_18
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
        local_t2p_l3380_1cb33f4ac3_18 = 1.0
        local_t2p_l3381_f96a8287c5_19 = 1.0
        value_21 = local_t2p_l3378_58aed99cc7_2
        value_22 = value_21 - 1.0
        local_t2p_l3382_7dea389c6c_22 = value_22
        local_t2p_l3383_f5da89935e_23 = 0.0
        while True:
            value_25 = local_t2p_l3383_f5da89935e_23
            value_26 = value_25 < 52.0
            value_27 = value_26
            if not value_27:
                break
            try:
                value_28 = local_t2p_l3381_f96a8287c5_19
                if 2.0 == 0.0:
                    value_29 = float('nan') if value_28 == 0.0 or math.isnan(value_28) else math.copysign(float('inf'), value_28 * math.copysign(1.0, 2.0))
                else:
                    value_29 = value_28 / 2.0
                local_t2p_l3381_f96a8287c5_19 = value_29
                value_30 = local_t2p_l3382_7dea389c6c_22
                value_31 = value_30 * 2.0
                local_t2p_l3382_7dea389c6c_22 = value_31
                value_32 = local_t2p_l3382_7dea389c6c_22
                value_33 = local_t2p_l3380_1cb33f4ac3_18
                value_34 = 2.0 * value_33
                value_35 = value_32 - value_34
                local_t2p_l3384_6e52bfec22_35 = value_35
                value_37 = local_t2p_l3384_6e52bfec22_35
                value_38 = local_t2p_l3381_f96a8287c5_19
                value_39 = value_37 >= value_38
                if value_39:
                    value_40 = local_t2p_l3384_6e52bfec22_35
                    value_41 = local_t2p_l3381_f96a8287c5_19
                    value_42 = value_40 - value_41
                    local_t2p_l3382_7dea389c6c_22 = value_42
                    value_43 = local_t2p_l3380_1cb33f4ac3_18
                    value_44 = local_t2p_l3381_f96a8287c5_19
                    value_45 = value_43 + value_44
                    local_t2p_l3380_1cb33f4ac3_18 = value_45
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_46 = local_t2p_l3383_f5da89935e_23
                value_47 = value_46 + 1.0
                local_t2p_l3383_f5da89935e_23 = value_47
            except _Continue:
                continue
            except _Break:
                break
        value_48 = local_t2p_l3382_7dea389c6c_22
        value_49 = local_t2p_l3380_1cb33f4ac3_18
        value_50 = value_48 > value_49
        if value_50:
            value_52 = local_t2p_l3380_1cb33f4ac3_18
            value_53 = local_t2p_l3381_f96a8287c5_19
            value_54 = value_52 + value_53
            value_51 = value_54
        else:
            value_55 = local_t2p_l3380_1cb33f4ac3_18
            value_51 = value_55
        value_56 = local_t2p_l3379_48cb190f7e_3
        value_57 = value_51 * value_56
        return value_57
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc = False
def fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc(state, local_t2p_l3409_a6a836600f_0, local_t2p_l3410_43978669da_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc"
    if not _by_value:
        local_t2p_l3410_43978669da_1 = local_t2p_l3410_43978669da_1._value if not local_t2p_l3410_43978669da_1._state else local_t2p_l3410_43978669da_1.get()
    global _linked_fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc = True
    try:
        value_3 = local_t2p_l3410_43978669da_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_4, True)
        local_t2p_l3411_f8a4dfd30d_5 = value_5
        value_7 = local_t2p_l3410_43978669da_1
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 1.0, True)
        value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_8, True)
        local_t2p_l3412_b398baef69_9 = value_9
        value_11 = local_t2p_l3411_f8a4dfd30d_5
        value_12 = local_t2p_l3412_b398baef69_9
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_power_385957____87d4206a12(state, value_11, value_12, True)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsMathGlobal_387161____e7004efa5b = False
def fn_t2p_rt_core_ts_jsMathGlobal_387161____e7004efa5b(state):
    "Generated function: fn_t2p_rt_core_ts_jsMathGlobal_387161____e7004efa5b"
    global _linked_fn_t2p_rt_core_ts_jsMathGlobal_387161____e7004efa5b, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsMathGlobal_387161____e7004efa5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsMathGlobal_387161____e7004efa5b = True
    try:
        value_1 = state.global_t2p_rt_core_ts_mathGlobalCache_15117____c5306a9f06
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l3418_bb84134dcd_4 = value_4
            value_6 = local_t2p_l3418_bb84134dcd_4
            value_7 = value_6.tag
            value_8 = value_7 == 7
            if value_8:
                value_9 = local_t2p_l3418_bb84134dcd_4
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
                def value_11():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_11()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1), (state, ))
                value_12 = value_11()
                value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_10, "floor", value_12, True)
                value_14 = local_t2p_l3418_bb84134dcd_4
                if value_14.tag != 7:
                    raise PortableFault(1, None)
                value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
                def value_16():
                    def invoke(argument0, argument1):
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_16()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1), (state, ))
                value_17 = value_16()
                value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_15, "ceil", value_17, True)
                value_19 = local_t2p_l3418_bb84134dcd_4
                if value_19.tag != 7:
                    raise PortableFault(1, None)
                value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
                def value_21():
                    def invoke(argument0, argument1):
                        return unit_978244ecfe9e.fn_t2p_rt_core_ts_mathRound_379397____d048948f22(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_21()
                    return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_mathRound_379397____d048948f22, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_mathRound_379397____d048948f22), (state, ))
                value_22 = value_21()
                value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_20, "round", value_22, True)
                value_24 = local_t2p_l3418_bb84134dcd_4
                if value_24.tag != 7:
                    raise PortableFault(1, None)
                value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
                def value_26():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_mathTrunc_379530____1c9e89dd7a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_26()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_mathTrunc_379530____1c9e89dd7a, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_mathTrunc_379530____1c9e89dd7a), (state, ))
                value_27 = value_26()
                value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_25, "trunc", value_27, True)
                value_29 = local_t2p_l3418_bb84134dcd_4
                if value_29.tag != 7:
                    raise PortableFault(1, None)
                value_30 = (value_29._payload[0] if type(value_29._payload) is tuple else value_29._payload[0].get())
                def value_31():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_mathAbs_379663____100ddf2974(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_31()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_mathAbs_379663____100ddf2974, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_mathAbs_379663____100ddf2974), (state, ))
                value_32 = value_31()
                value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_30, "abs", value_32, True)
                value_34 = local_t2p_l3418_bb84134dcd_4
                if value_34.tag != 7:
                    raise PortableFault(1, None)
                value_35 = (value_34._payload[0] if type(value_34._payload) is tuple else value_34._payload[0].get())
                def value_36():
                    def invoke(argument0, argument1):
                        return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_36()
                    return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c), (state, ))
                value_37 = value_36()
                value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_35, "sign", value_37, True)
                value_39 = local_t2p_l3418_bb84134dcd_4
                if value_39.tag != 7:
                    raise PortableFault(1, None)
                value_40 = (value_39._payload[0] if type(value_39._payload) is tuple else value_39._payload[0].get())
                def value_41():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_mathClz32_380199____92f933be01(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_41()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_mathClz32_380199____92f933be01, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_mathClz32_380199____92f933be01), (state, ))
                value_42 = value_41()
                value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_40, "clz32", value_42, True)
                value_44 = local_t2p_l3418_bb84134dcd_4
                if value_44.tag != 7:
                    raise PortableFault(1, None)
                value_45 = (value_44._payload[0] if type(value_44._payload) is tuple else value_44._payload[0].get())
                def value_46():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_46()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2), (state, ))
                value_47 = value_46()
                value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_45, "imul", value_47, True)
                value_49 = local_t2p_l3418_bb84134dcd_4
                if value_49.tag != 7:
                    raise PortableFault(1, None)
                value_50 = (value_49._payload[0] if type(value_49._payload) is tuple else value_49._payload[0].get())
                def value_51():
                    def invoke(argument0, argument1):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mathMax_381180____803eff434b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_51()
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mathMax_381180____803eff434b, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mathMax_381180____803eff434b), (state, ))
                value_52 = value_51()
                value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_50, "max", value_52, True)
                value_54 = local_t2p_l3418_bb84134dcd_4
                if value_54.tag != 7:
                    raise PortableFault(1, None)
                value_55 = (value_54._payload[0] if type(value_54._payload) is tuple else value_54._payload[0].get())
                def value_56():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_mathMin_381526____ed6965be50(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_56()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_mathMin_381526____ed6965be50, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_mathMin_381526____ed6965be50), (state, ))
                value_57 = value_56()
                value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_55, "min", value_57, True)
                value_59 = local_t2p_l3418_bb84134dcd_4
                if value_59.tag != 7:
                    raise PortableFault(1, None)
                value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
                def value_61():
                    def invoke(argument0, argument1):
                        return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_61()
                    return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636), (state, ))
                value_62 = value_61()
                value_63 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "sqrt", 1.0, value_62, True)
                value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_60, "sqrt", value_63, False, True, True, True)
                value_65 = local_t2p_l3418_bb84134dcd_4
                if value_65.tag != 7:
                    raise PortableFault(1, None)
                value_66 = (value_65._payload[0] if type(value_65._payload) is tuple else value_65._payload[0].get())
                def value_67():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_67()
                    return _Function(fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc, invoke, clone, state._function_code(fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc), (state, ))
                value_68 = value_67()
                value_69 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "pow", 2.0, value_68, True)
                value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_66, "pow", value_69, False, True, True, True)
                value_71 = local_t2p_l3418_bb84134dcd_4
                if value_71.tag != 7:
                    raise PortableFault(1, None)
                value_72 = (value_71._payload[0] if type(value_71._payload) is tuple else value_71._payload[0].get())
                def value_73():
                    def invoke(argument0, argument1):
                        return unit_978244ecfe9e.fn_t2p_rt_core_ts_mathLog_386792____1b409e751c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_73()
                    return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_mathLog_386792____1b409e751c, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_mathLog_386792____1b409e751c), (state, ))
                value_74 = value_73()
                value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "log", 1.0, value_74, True)
                value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_72, "log", value_75, False, True, True, True)
                value_77 = local_t2p_l3418_bb84134dcd_4
                if value_77.tag != 7:
                    raise PortableFault(1, None)
                value_78 = (value_77._payload[0] if type(value_77._payload) is tuple else value_77._payload[0].get())
                def value_79():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_79()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe), (state, ))
                value_80 = value_79()
                value_81 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_78, "random", value_80, True)
                value_82 = local_t2p_l3418_bb84134dcd_4
                if value_82.tag != 7:
                    raise PortableFault(1, None)
                value_83 = (value_82._payload[0] if type(value_82._payload) is tuple else value_82._payload[0].get())
                value_84 = 3.141592653589793
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_84,))
                value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_83, "PI", value_85, False, False, False, True)
                value_87 = local_t2p_l3418_bb84134dcd_4
                if value_87.tag != 7:
                    raise PortableFault(1, None)
                value_88 = (value_87._payload[0] if type(value_87._payload) is tuple else value_87._payload[0].get())
                value_89 = 2.718281828459045
                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_89,))
                value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_88, "E", value_90, False, False, False, True)
                value_92 = local_t2p_l3418_bb84134dcd_4
                if value_92.tag != 7:
                    raise PortableFault(1, None)
                value_93 = (value_92._payload[0] if type(value_92._payload) is tuple else value_92._payload[0].get())
                value_94 = 2.302585092994046
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_94,))
                value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_93, "LN10", value_95, False, False, False, True)
                value_97 = local_t2p_l3418_bb84134dcd_4
                if value_97.tag != 7:
                    raise PortableFault(1, None)
                value_98 = (value_97._payload[0] if type(value_97._payload) is tuple else value_97._payload[0].get())
                value_99 = 0.6931471805599453
                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_99,))
                value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_98, "LN2", value_100, False, False, False, True)
                value_102 = local_t2p_l3418_bb84134dcd_4
                if value_102.tag != 7:
                    raise PortableFault(1, None)
                value_103 = (value_102._payload[0] if type(value_102._payload) is tuple else value_102._payload[0].get())
                value_104 = 0.4342944819032518
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_104,))
                value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_103, "LOG10E", value_105, False, False, False, True)
                value_107 = local_t2p_l3418_bb84134dcd_4
                if value_107.tag != 7:
                    raise PortableFault(1, None)
                value_108 = (value_107._payload[0] if type(value_107._payload) is tuple else value_107._payload[0].get())
                value_109 = 1.4426950408889634
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_109,))
                value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_108, "LOG2E", value_110, False, False, False, True)
                value_112 = local_t2p_l3418_bb84134dcd_4
                if value_112.tag != 7:
                    raise PortableFault(1, None)
                value_113 = (value_112._payload[0] if type(value_112._payload) is tuple else value_112._payload[0].get())
                value_114 = 0.7071067811865476
                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_114,))
                value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_113, "SQRT1_2", value_115, False, False, False, True)
                value_117 = local_t2p_l3418_bb84134dcd_4
                if value_117.tag != 7:
                    raise PortableFault(1, None)
                value_118 = (value_117._payload[0] if type(value_117._payload) is tuple else value_117._payload[0].get())
                value_119 = 1.4142135623730951
                value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_119,))
                value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_118, "SQRT2", value_120, False, False, False, True)
            else:
                pass
            value_122 = local_t2p_l3418_bb84134dcd_4
            value_123 = value_122.tag
            value_124 = value_123 == 7
            if value_124:
                value_125 = local_t2p_l3418_bb84134dcd_4
                if value_125.tag != 7:
                    raise PortableFault(1, None)
                value_126 = (value_125._payload[0] if type(value_125._payload) is tuple else value_125._payload[0].get())
                value_127 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_126, "Math", True)
            else:
                pass
            value_128 = local_t2p_l3418_bb84134dcd_4
            state.global_t2p_rt_core_ts_mathGlobalCache_15117____c5306a9f06.value = value_128
        else:
            pass
        value_129 = state.global_t2p_rt_core_ts_mathGlobalCache_15117____c5306a9f06
        value_129 = value_129._value if not value_129._state else value_129.get()
        return value_129
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9 = False
def fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9(state, local_t2p_l3419_d000d2b686_0, local_t2p_l3420_a864d23461_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9"
    if not _by_value:
        local_t2p_l3420_a864d23461_1 = local_t2p_l3420_a864d23461_1._value if not local_t2p_l3420_a864d23461_1._state else local_t2p_l3420_a864d23461_1.get()
    global _linked_fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9 = True
    try:
        value_3 = local_t2p_l3420_a864d23461_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l3421_74c0d8045e_4 = value_4
        value_6 = local_t2p_l3421_74c0d8045e_4
        value_7 = value_6.tag
        value_8 = value_7 == 3
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l3421_74c0d8045e_4
            if value_10.tag != 3:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_isFiniteNumber_378247____5932b362cb(state, value_11, True)
            value_9 = value_12
        value_13 = value_9
        if value_9:
            value_14 = local_t2p_l3421_74c0d8045e_4
            if value_14.tag != 3:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            if 1.0 == 0.0:
                value_16 = float('nan')
            else:
                try:
                    value_16 = math.fmod(value_15, 1.0)
                except ValueError:
                    value_16 = float('nan')
            value_17 = value_16 == 0.0
            value_13 = value_17
        value_18 = value_13
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609 = False
def fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609(state, local_t2p_l3459_74a0134125_0, local_t2p_l3460_6f95e04e75_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609"
    if not _by_value:
        local_t2p_l3460_6f95e04e75_1 = local_t2p_l3460_6f95e04e75_1._value if not local_t2p_l3460_6f95e04e75_1._state else local_t2p_l3460_6f95e04e75_1.get()
    global _linked_fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609 = True
    try:
        value_3 = local_t2p_l3460_6f95e04e75_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_4, True)
        value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsParseFloat_376081____b14e76e4eb(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_7,))
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755 = False
def fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755(state, local_t2p_l3467_f6af81faf5_0, local_t2p_l3468_40c44088df_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755"
    if not _by_value:
        local_t2p_l3467_f6af81faf5_0 = local_t2p_l3467_f6af81faf5_0._value if not local_t2p_l3467_f6af81faf5_0._state else local_t2p_l3467_f6af81faf5_0.get()
        local_t2p_l3468_40c44088df_1 = local_t2p_l3468_40c44088df_1._value if not local_t2p_l3468_40c44088df_1._state else local_t2p_l3468_40c44088df_1.get()
    global _linked_fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755, unit_4d89f1d7a209, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755 = True
    try:
        value_3 = local_t2p_l3467_f6af81faf5_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Number construction needs an allocated receiver", True)
            return value_6
        else:
            pass
        value_7 = None
        try:
            value_9 = local_t2p_l3467_f6af81faf5_0
            if value_9.tag != 7:
                raise PortableFault(1, None)
            value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_8 = value_11
        except PortableFault as value_12:
            value_7 = value_12
            value_8 = None
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l3468_40c44088df_1
        value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberCall_392115____6cd3b89f2a(state, value_14, value_15, True)
        value_17 = _Cell(value_16)
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(21, [value_17])
        if value_7 is not None:
            raise value_7
        value_8._cell(6).value = _storage._store_f170232bf178d6(value_8._cell(6).value, value_18)
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb = False
def fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb(state, local_t2p_l3509_788933d7f7_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb"
    if not _by_value:
        local_t2p_l3509_788933d7f7_0 = local_t2p_l3509_788933d7f7_0._value if not local_t2p_l3509_788933d7f7_0._state else local_t2p_l3509_788933d7f7_0.get()
    global _linked_fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb = True
    try:
        value_2 = local_t2p_l3509_788933d7f7_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        if value_4:
            value_5 = local_t2p_l3509_788933d7f7_0
            if value_5.tag != 7:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
            value_9 = _storage._copy_f170232bf178d6(value_8, False)
            local_t2p_l3510_586e24daff_9 = value_9
            value_11 = local_t2p_l3510_586e24daff_9
            value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
            value_13 = value_12 == 29
            if value_13:
                value_14 = local_t2p_l3510_586e24daff_9
                if value_14.tag != 29:
                    raise PortableFault(1, None)
                value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
                return value_15
            else:
                pass
        else:
            pass
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing private destructuring record", True)
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60(value_17, 0.0, 0.0, True)
        local_t2p_l3511_9738c226ab_18 = _Cell(value_18)
        value_20 = local_t2p_l3511_9738c226ab_18
        value_21 = value_20
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_125131ee50 = False
def fn_t2p_rt_core_ts_generatorFunctionPrototyp_125131ee50(state):
    "Generated function: fn_t2p_rt_core_ts_generatorFunctionPrototyp_125131ee50"
    global _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_125131ee50, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_125131ee50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_125131ee50 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_t2p_top_273354_done___ini_fd3d833326 = False
def fn_t2p_rt_core_ts_t2p_top_273354_done___ini_fd3d833326(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273354_done___ini_fd3d833326"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273354_done___ini_fd3d833326, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273354_done___ini_fd3d833326:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_273354_done___ini_fd3d833326 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_273354____cf478b8787(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273472_done___ini_4f9f55b7f5 = False
def fn_t2p_rt_core_ts_t2p_top_273472_done___ini_4f9f55b7f5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273472_done___ini_4f9f55b7f5"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273472_done___ini_4f9f55b7f5, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273472_done___ini_4f9f55b7f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_273472_done___ini_4f9f55b7f5 = True
    try:
        value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_273472____30277d4e0e(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275322_done___ini_694b90f033 = False
def fn_t2p_rt_core_ts_t2p_top_275322_done___ini_694b90f033(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275322_done___ini_694b90f033"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275322_done___ini_694b90f033, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275322_done___ini_694b90f033:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_275322_done___ini_694b90f033 = True
    try:
        value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_275322____b484626a16(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_realmHostRun_404817___ini_ffb5cdb59b = False
def fn_t2p_rt_core_ts_realmHostRun_404817___ini_ffb5cdb59b(state):
    "Generated function: fn_t2p_rt_core_ts_realmHostRun_404817___ini_ffb5cdb59b"
    global _linked_fn_t2p_rt_core_ts_realmHostRun_404817___ini_ffb5cdb59b, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_realmHostRun_404817___ini_ffb5cdb59b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_realmHostRun_404817___ini_ffb5cdb59b = True
    try:
        def value_1():
            def invoke(argument0):
                return unit_eb829ee37b31.fn_t2p_rt_core_ts_emptyRealmHostRun_405008__df6071fcbd(state, _Cell(argument0))
            def clone():
                return value_1()
            return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_emptyRealmHostRun_405008__df6071fcbd, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_emptyRealmHostRun_405008__df6071fcbd), (state, ))
        value_2 = value_1()
        return value_2
        return None
    except _Return as returned:
        return returned.value
