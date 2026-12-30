# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_decorators_ts_DecoratedElement_13_60923cf618(_RecordFields):
    "Source record: t2p_u7432705f72745f6465636f7261746f72735f7473_s4465636f7261746564456c656d656e745f31333930"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_isStatic_c9899c5335(self):
        return self._cell(0)

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(1)

    @property
    def _slot_decorators_4cc3599f82(self):
        return self._cell(2)

class Type_t2p_rt_decorators_ts_ClassDecoration_149_bafebc50dd(_RecordFields):
    "Source record: t2p_u7432705f72745f6465636f7261746f72735f7473_s436c6173734465636f726174696f6e5f31343936"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(0)

    @property
    def _slot_elements_b0b17893a5(self):
        return self._cell(1)

    @property
    def _slot_instanceInitializers_5f282fd832(self):
        return self._cell(2)

def fn_t2p_rt_decorators_ts_fresh_1666____e764a501ad(state):
    "Generated function: fn_t2p_rt_decorators_ts_fresh_1666____e764a501ad"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = _Vector([], 0)
        local_t2p_l1_135d58562b_5 = _Cell(value_5)
        value_7 = local_t2p_l1_135d58562b_5
        value_8 = value_7
        value_9 = _Vector([], 0)
        local_t2p_l2_2f5406a576_9 = _Cell(value_9)
        value_11 = local_t2p_l2_2f5406a576_9
        value_12 = value_11
        value_13 = Type_t2p_rt_decorators_ts_ClassDecoration_149_bafebc50dd(value_4, value_8, value_12)
        local_t2p_l3_4724bf89c3_13 = _Cell(value_13)
        value_15 = local_t2p_l3_4724bf89c3_13
        value_16 = value_15
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f = False
def fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f(state, local_t2p_l4_683efe3e44_0, _by_value=False):
    "Generated function: fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
    global _linked_fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f = True
    try:
        value_2 = local_t2p_l4_683efe3e44_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        if value_4:
            value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: a decorated class needs its constructor object", True)
            value_6 = fn_t2p_rt_decorators_ts_fresh_1666____e764a501ad(state)
            return value_6
        else:
            pass
        value_7 = state.global_t2p_rt_decorators_ts_decorations_1597____21a9141597
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = local_t2p_l4_683efe3e44_0
        if value_8.tag != 7:
            raise PortableFault(1, None)
        value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
        if not isinstance(value_7, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
        value_10 = id(value_9) in value_7.entries
        value_11 = not (value_10)
        if value_11:
            value_12 = state.global_t2p_rt_decorators_ts_decorations_1597____21a9141597
            value_12 = value_12._value if not value_12._state else value_12.get()
            value_13 = local_t2p_l4_683efe3e44_0
            if value_13.tag != 7:
                raise PortableFault(1, None)
            value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
            value_15 = fn_t2p_rt_decorators_ts_fresh_1666____e764a501ad(state)
            if not isinstance(value_12, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
            value_12.set_entry(value_14, value_15)
        else:
            pass
        value_16 = state.global_t2p_rt_decorators_ts_decorations_1597____21a9141597
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = local_t2p_l4_683efe3e44_0
        if value_17.tag != 7:
            raise PortableFault(1, None)
        value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
        value_19 = fn_t2p_rt_decorators_ts_fresh_1666____e764a501ad(state)
        if not isinstance(value_16, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_16.check(state._heap, value_18, 1, "t2p: invalid weak-table handle")
        value_20 = value_16.entries.get(id(value_18))
        if value_20 is None:
            value_21 = value_19
        else:
            value_21 = value_20[1]
        value_22 = value_21
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_decorators_ts_jsDecoratorPush_216_845902b4df(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_decorators_ts_jsDecoratorPush_216_845902b4df"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
    try:
        value_3 = local_t2p_l5_b0cb50bf84_0
        value_4 = fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f(state, value_3, True)
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = local_t2p_l6_67104717c4_1
        value_9 = value_7.capacity
        try:
            value_7.cells.append(_Cell(value_8))
            value_10 = len(value_7.cells)
            value_7.capacity = value_9 if value_10 <= value_9 else max(value_10, max(1, value_9 * 2))
            if value_7.capacity != value_9:
                value_7.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_decorators_ts_jsDecoratorElement__c9b218d8bd(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_decorators_ts_jsDecoratorElement__c9b218d8bd"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
        local_t2p_l9_48b1474cb7_2 = local_t2p_l9_48b1474cb7_2._value if not local_t2p_l9_48b1474cb7_2._state else local_t2p_l9_48b1474cb7_2.get()
    try:
        value_4 = local_t2p_l7_cf2c831fd4_0
        value_5 = fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f(state, value_4, True)
        local_t2p_l10_bfb1783f2d_5 = value_5
        value_7 = local_t2p_l10_bfb1783f2d_5
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = local_t2p_l8_73d7c64049_1
        value_12 = local_t2p_l9_48b1474cb7_2
        value_13 = local_t2p_l10_bfb1783f2d_5
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
        value_16 = Type_t2p_rt_decorators_ts_DecoratedElement_13_60923cf618(value_11, value_12, value_15)
        local_t2p_l11_3de17e38ad_16 = _Cell(value_16)
        value_18 = local_t2p_l11_3de17e38ad_16
        value_19 = value_18
        value_20 = value_10.capacity
        try:
            value_10.cells.append(_Cell(value_19))
            value_21 = len(value_10.cells)
            value_10.capacity = value_20 if value_21 <= value_20 else max(value_21, max(1, value_20 * 2))
            if value_10.capacity != value_20:
                value_10.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_22 = None
        try:
            value_24 = local_t2p_l10_bfb1783f2d_5
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_23 = value_25
        except PortableFault as value_26:
            value_22 = value_26
            value_23 = None
        value_27 = _Vector([], 0)
        local_t2p_l12_ce5cecb714_27 = _Cell(value_27)
        value_29 = local_t2p_l12_ce5cecb714_27
        value_30 = value_29
        if value_22 is not None:
            raise value_22
        value_23._cell(0).value = value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_decorators_ts_contextFor_2529____3609b17b6c = False
def fn_t2p_rt_decorators_ts_contextFor_2529____3609b17b6c(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, _by_value=False):
    "Generated function: fn_t2p_rt_decorators_ts_contextFor_2529____3609b17b6c"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
        local_t2p_l14_1e0578a88a_1 = local_t2p_l14_1e0578a88a_1._value if not local_t2p_l14_1e0578a88a_1._state else local_t2p_l14_1e0578a88a_1.get()
        local_t2p_l15_c11a0aeb31_2 = local_t2p_l15_c11a0aeb31_2._value if not local_t2p_l15_c11a0aeb31_2._state else local_t2p_l15_c11a0aeb31_2.get()
    global _linked_fn_t2p_rt_decorators_ts_contextFor_2529____3609b17b6c, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_decorators_ts_contextFor_2529____3609b17b6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_decorators_ts_contextFor_2529____3609b17b6c = True
    try:
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l16_0ee134e0ea_4 = value_4
        value_6 = local_t2p_l16_0ee134e0ea_4
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: decorator context storage unavailable", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l16_0ee134e0ea_4
        value_11 = "method"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "kind", value_12, True)
        value_14 = local_t2p_l16_0ee134e0ea_4
        value_15 = local_t2p_l13_7c5e0b83ce_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "name", value_17, True)
        value_19 = local_t2p_l16_0ee134e0ea_4
        if value_19.tag != 7:
            raise PortableFault(1, None)
        value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
        def value_21():
            def invoke(argument0, argument1):
                return fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_21()
            return _Function(fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746, invoke, clone, state._function_code(fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746), (state, ))
        value_22 = value_21()
        value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get metadata", 0.0, value_22, True)
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_20, "metadata", value_23, value_24, True, True)
        value_26 = local_t2p_l16_0ee134e0ea_4
        value_27 = local_t2p_l14_1e0578a88a_1
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l15_c11a0aeb31_2
        value_30 = _Cell(value_29)
        def value_31(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_32 = capture0._value if not capture0._state else capture0.get()
                value_33 = _Cell(value_32)
                value_34 = capture1._value if not capture1._state else capture1.get()
                value_35 = _Cell(value_34)
                return value_31(value_33, value_35)
            return _Function(fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21, invoke, clone, state._function_code(fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21), (state, capture0, capture1,))
        value_36 = value_31(value_28, value_30)
        value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "addInitializer", 1.0, value_36, True)
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_26, "addInitializer", value_37, True)
        value_39 = local_t2p_l16_0ee134e0ea_4
        value_40 = local_t2p_l13_7c5e0b83ce_0
        if value_40 is None:
            raise PortableFault(1, None)
        value_41 = value_40._value if not value_40._state else value_40.get()
        value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
        value_43 = value_42
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
        value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_39, "static", value_44, True)
        value_46 = local_t2p_l16_0ee134e0ea_4
        value_47 = False
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_46, "private", value_48, True)
        value_50 = local_t2p_l13_7c5e0b83ce_0
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
        local_t2p_l17_abcbcd630c_52 = value_52
        value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l18_8601e4b9fd_54 = value_54
        value_56 = local_t2p_l18_8601e4b9fd_54
        value_57 = local_t2p_l17_abcbcd630c_52
        value_58 = _Cell(value_57)
        def value_59(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_60 = capture0._value if not capture0._state else capture0.get()
                value_61 = _storage._copy_e18b50ad06c684(value_60, True)
                value_62 = _Cell(value_61)
                return value_59(value_62)
            return _Function(fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4, invoke, clone, state._function_code(fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4), (state, capture0,))
        value_63 = value_59(value_58)
        value_64 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_63, True)
        value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_56, "has", value_64, True)
        value_66 = local_t2p_l16_0ee134e0ea_4
        value_67 = local_t2p_l18_8601e4b9fd_54
        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_66, "access", value_67, True)
        value_69 = local_t2p_l18_8601e4b9fd_54
        value_70 = local_t2p_l17_abcbcd630c_52
        value_71 = _Cell(value_70)
        def value_72(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_73 = capture0._value if not capture0._state else capture0.get()
                value_74 = _storage._copy_e18b50ad06c684(value_73, True)
                value_75 = _Cell(value_74)
                return value_72(value_75)
            return _Function(fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6, invoke, clone, state._function_code(fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6), (state, capture0,))
        value_76 = value_72(value_71)
        value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_76, True)
        value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_69, "get", value_77, True)
        value_79 = local_t2p_l16_0ee134e0ea_4
        return value_79
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_decorators_ts_decorate_3996____f565b89482 = False
def fn_t2p_rt_decorators_ts_decorate_3996____f565b89482(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_decorators_ts_decorate_3996____f565b89482"
    if not _by_value:
        local_t2p_l19_4c1a73dcb3_0 = local_t2p_l19_4c1a73dcb3_0._value if not local_t2p_l19_4c1a73dcb3_0._state else local_t2p_l19_4c1a73dcb3_0.get()
        local_t2p_l20_414de710bd_1 = local_t2p_l20_414de710bd_1._value if not local_t2p_l20_414de710bd_1._state else local_t2p_l20_414de710bd_1.get()
        local_t2p_l21_5df930dc86_2 = local_t2p_l21_5df930dc86_2._value if not local_t2p_l21_5df930dc86_2._state else local_t2p_l21_5df930dc86_2.get()
    global _linked_fn_t2p_rt_decorators_ts_decorate_3996____f565b89482, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_decorators_ts_decorate_3996____f565b89482:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_decorators_ts_decorate_3996____f565b89482 = True
    try:
        value_4 = local_t2p_l20_414de710bd_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        if value_6:
            value_8 = local_t2p_l19_4c1a73dcb3_0
            value_7 = value_8
        else:
            value_9 = local_t2p_l19_4c1a73dcb3_0
            value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "prototype", True)
            value_7 = value_10
        local_t2p_l22_ac72df1520_10 = value_7
        value_12 = local_t2p_l22_ac72df1520_10
        value_13 = local_t2p_l20_414de710bd_1
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_15, True)
        local_t2p_l23_70c7383ef8_16 = _Cell(value_16)
        local_t2p_l24_80c640f929_17 = False
        value_19 = local_t2p_l20_414de710bd_1
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = len(value_22.cells)
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = float(value_24)
        value_26 = value_25 - 1.0
        local_t2p_l25_e68f9c066f_26 = value_26
        while True:
            value_28 = local_t2p_l25_e68f9c066f_26
            value_29 = value_28 >= 0.0
            value_30 = value_29
            if not value_30:
                break
            try:
                value_31 = _Cell(False)
                value_32 = _Vector([value_31], 1)
                local_t2p_l26_3953cfda15_32 = _Cell(value_32)
                value_34 = local_t2p_l26_3953cfda15_32
                value_35 = value_34
                local_t2p_l27_bbe1d21ecf_35 = value_35
                value_37 = local_t2p_l20_414de710bd_1
                value_38 = local_t2p_l21_5df930dc86_2
                value_39 = local_t2p_l27_bbe1d21ecf_35
                value_40 = fn_t2p_rt_decorators_ts_contextFor_2529____3609b17b6c(state, value_37, value_38, value_39, True)
                local_t2p_l28_fa5f01525c_40 = value_40
                value_42 = local_t2p_l20_414de710bd_1
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_46 = local_t2p_l25_e68f9c066f_26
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
                value_49 = value_45.cells[value_48]
                value_49 = value_49._value if not value_49._state else value_49.get()
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_51 = local_t2p_l23_70c7383ef8_16._value if not local_t2p_l23_70c7383ef8_16._state else local_t2p_l23_70c7383ef8_16.get()
                value_52 = _Cell(value_51)
                value_53 = local_t2p_l28_fa5f01525c_40
                value_54 = _Cell(value_53)
                value_55 = _Vector([value_52, value_54], 2)
                local_t2p_l29_4c5d1997b2_55 = _Cell(value_55)
                value_57 = local_t2p_l29_4c5d1997b2_55
                value_58 = value_57
                value_59 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_49, value_50, value_58, True)
                local_t2p_l30_f4b3324412_59 = value_59
                value_61 = None
                try:
                    value_63 = local_t2p_l27_bbe1d21ecf_35
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63._value if not value_63._state else value_63.get()
                    value_62 = value_64
                except PortableFault as value_65:
                    value_61 = value_65
                    value_62 = None
                value_66 = 0.0
                if math.isnan(value_66):
                    value_66 = 0
                elif math.isinf(value_66):
                    value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                else:
                    value_66 = int(value_66)
                value_67 = int(value_66) & ((1 << 64) - 1)
                if value_61 is not None:
                    raise value_61
                if value_67 < 0 or value_67 >= len(value_62.cells):
                    raise PortableFault(1, None)
                value_62.cells[value_67].value = True
                value_68 = local_t2p_l30_f4b3324412_59
                value_69 = value_68.tag
                value_70 = value_69 == 0
                if value_70:
                    raise _Continue()
                else:
                    pass
                value_71 = local_t2p_l30_f4b3324412_59
                value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_71, True)
                value_73 = not (value_72)
                if value_73:
                    value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Function expected", True)
                    return None
                else:
                    pass
                value_75 = local_t2p_l30_f4b3324412_59
                local_t2p_l23_70c7383ef8_16._value = value_75
                local_t2p_l23_70c7383ef8_16._state = 0
                local_t2p_l24_80c640f929_17 = True
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_76 = local_t2p_l25_e68f9c066f_26
                value_77 = value_76 - 1.0
                local_t2p_l25_e68f9c066f_26 = value_77
            except _Continue:
                continue
            except _Break:
                break
        value_78 = local_t2p_l24_80c640f929_17
        value_79 = value_78
        if value_78:
            value_80 = local_t2p_l22_ac72df1520_10
            value_81 = value_80.tag
            value_82 = value_81 == 7
            value_79 = value_82
        if value_79:
            value_83 = local_t2p_l22_ac72df1520_10
            if value_83.tag != 7:
                raise PortableFault(1, None)
            value_84 = (value_83._payload[0] if type(value_83._payload) is tuple else value_83._payload[0].get())
            value_85 = local_t2p_l20_414de710bd_1
            if value_85 is None:
                raise PortableFault(1, None)
            value_86 = value_85._value if not value_85._state else value_85.get()
            value_87 = (value_86._fields[1].get() if value_86._addressed & (1 << 1) else value_86._fields[1])
            value_88 = local_t2p_l23_70c7383ef8_16._value if not local_t2p_l23_70c7383ef8_16._state else local_t2p_l23_70c7383ef8_16.get()
            value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_84, value_87, value_88, False, True, True, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_decorators_ts_jsApplyClassDecorat_783dd285ad = False
def fn_t2p_rt_decorators_ts_jsApplyClassDecorat_783dd285ad(state, local_t2p_l31_c45a39a612_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_decorators_ts_jsApplyClassDecorat_783dd285ad"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
    global _linked_fn_t2p_rt_decorators_ts_jsApplyClassDecorat_783dd285ad, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_decorators_ts_jsApplyClassDecorat_783dd285ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_decorators_ts_jsApplyClassDecorat_783dd285ad = True
    try:
        value_2 = local_t2p_l31_c45a39a612_0
        value_3 = fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f(state, value_2, True)
        local_t2p_l32_adacdc6612_3 = value_3
        value_5 = local_t2p_l32_adacdc6612_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = len(value_8.cells)
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        value_12 = value_11 > 0.0
        if value_12:
            value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: a decorator without its class element", True)
            return None
        else:
            pass
        value_14 = _Vector([], 0)
        local_t2p_l33_2273933e52_14 = _Cell(value_14)
        value_16 = local_t2p_l33_2273933e52_14
        value_17 = value_16
        local_t2p_l34_ff37ecc8ca_17 = value_17
        local_t2p_l35_b2aa569bbd_18 = 0.0
        while True:
            value_20 = local_t2p_l35_b2aa569bbd_18
            value_21 = local_t2p_l32_adacdc6612_3
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = len(value_24.cells)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = float(value_26)
            value_28 = value_20 < value_27
            value_29 = value_28
            if not value_29:
                break
            try:
                value_30 = local_t2p_l32_adacdc6612_3
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = local_t2p_l35_b2aa569bbd_18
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
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                if value_39:
                    value_40 = local_t2p_l31_c45a39a612_0
                    value_41 = local_t2p_l32_adacdc6612_3
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41._value if not value_41._state else value_41.get()
                    value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43._value if not value_43._state else value_43.get()
                    value_45 = local_t2p_l35_b2aa569bbd_18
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
                    value_48 = value_44.cells[value_47]
                    value_48 = value_48._value if not value_48._state else value_48.get()
                    value_49 = local_t2p_l34_ff37ecc8ca_17
                    value_50 = fn_t2p_rt_decorators_ts_decorate_3996____f565b89482(state, value_40, value_48, value_49, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_51 = local_t2p_l35_b2aa569bbd_18
                value_52 = value_51 + 1.0
                local_t2p_l35_b2aa569bbd_18 = value_52
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l36_817f2a98e4_52 = 0.0
        while True:
            value_54 = local_t2p_l36_817f2a98e4_52
            value_55 = local_t2p_l32_adacdc6612_3
            if value_55 is None:
                raise PortableFault(1, None)
            value_56 = value_55._value if not value_55._state else value_55.get()
            value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_59 = len(value_58.cells)
            value_60 = int(value_59) & ((1 << 64) - 1)
            value_61 = float(value_60)
            value_62 = value_54 < value_61
            value_63 = value_62
            if not value_63:
                break
            try:
                value_64 = local_t2p_l32_adacdc6612_3
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66._value if not value_66._state else value_66.get()
                value_68 = local_t2p_l36_817f2a98e4_52
                value_69 = value_68
                if math.isnan(value_69):
                    value_69 = 0
                elif math.isinf(value_69):
                    value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                else:
                    value_69 = int(value_69)
                value_70 = int(value_69) & ((1 << 64) - 1)
                if value_70 < 0 or value_70 >= len(value_67.cells):
                    raise PortableFault(1, None)
                value_71 = value_67.cells[value_70]
                value_71 = value_71._value if not value_71._state else value_71.get()
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71._value if not value_71._state else value_71.get()
                value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
                value_74 = not (value_73)
                if value_74:
                    value_75 = local_t2p_l31_c45a39a612_0
                    value_76 = local_t2p_l32_adacdc6612_3
                    if value_76 is None:
                        raise PortableFault(1, None)
                    value_77 = value_76._value if not value_76._state else value_76.get()
                    value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
                    if value_78 is None:
                        raise PortableFault(1, None)
                    value_79 = value_78._value if not value_78._state else value_78.get()
                    value_80 = local_t2p_l36_817f2a98e4_52
                    value_81 = value_80
                    if math.isnan(value_81):
                        value_81 = 0
                    elif math.isinf(value_81):
                        value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                    else:
                        value_81 = int(value_81)
                    value_82 = int(value_81) & ((1 << 64) - 1)
                    if value_82 < 0 or value_82 >= len(value_79.cells):
                        raise PortableFault(1, None)
                    value_83 = value_79.cells[value_82]
                    value_83 = value_83._value if not value_83._state else value_83.get()
                    value_84 = local_t2p_l32_adacdc6612_3
                    if value_84 is None:
                        raise PortableFault(1, None)
                    value_85 = value_84._value if not value_84._state else value_84.get()
                    value_86 = (value_85._fields[2].get() if value_85._addressed & (1 << 2) else value_85._fields[2])
                    value_87 = fn_t2p_rt_decorators_ts_decorate_3996____f565b89482(state, value_75, value_83, value_86, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_88 = local_t2p_l36_817f2a98e4_52
                value_89 = value_88 + 1.0
                local_t2p_l36_817f2a98e4_52 = value_89
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l37_91a9f6584d_89 = 0.0
        while True:
            value_91 = local_t2p_l37_91a9f6584d_89
            value_92 = local_t2p_l34_ff37ecc8ca_17
            if value_92 is None:
                raise PortableFault(1, None)
            value_93 = value_92._value if not value_92._state else value_92.get()
            value_94 = len(value_93.cells)
            value_95 = int(value_94) & ((1 << 64) - 1)
            value_96 = float(value_95)
            value_97 = value_91 < value_96
            value_98 = value_97
            if not value_98:
                break
            try:
                value_99 = local_t2p_l34_ff37ecc8ca_17
                if value_99 is None:
                    raise PortableFault(1, None)
                value_100 = value_99._value if not value_99._state else value_99.get()
                value_101 = local_t2p_l37_91a9f6584d_89
                value_102 = value_101
                if math.isnan(value_102):
                    value_102 = 0
                elif math.isinf(value_102):
                    value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                else:
                    value_102 = int(value_102)
                value_103 = int(value_102) & ((1 << 64) - 1)
                if value_103 < 0 or value_103 >= len(value_100.cells):
                    raise PortableFault(1, None)
                value_104 = value_100.cells[value_103]
                value_104 = value_104._value if not value_104._state else value_104.get()
                value_105 = local_t2p_l31_c45a39a612_0
                value_106 = _Vector([], 0)
                local_t2p_l38_1ba6fabe56_106 = _Cell(value_106)
                value_108 = local_t2p_l38_1ba6fabe56_106
                value_109 = value_108
                value_110 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_104, value_105, value_109, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_111 = local_t2p_l37_91a9f6584d_89
                value_112 = value_111 + 1.0
                local_t2p_l37_91a9f6584d_89 = value_112
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_decorators_ts_jsRunDecoratorIniti_4a2a78e49e = False
def fn_t2p_rt_decorators_ts_jsRunDecoratorIniti_4a2a78e49e(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_decorators_ts_jsRunDecoratorIniti_4a2a78e49e"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
    global _linked_fn_t2p_rt_decorators_ts_jsRunDecoratorIniti_4a2a78e49e, unit_de618a50001c
    if not _linked_fn_t2p_rt_decorators_ts_jsRunDecoratorIniti_4a2a78e49e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_decorators_ts_jsRunDecoratorIniti_4a2a78e49e = True
    try:
        value_3 = local_t2p_l39_f5e4bdac94_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        value_6 = value_5
        if not value_5:
            value_7 = state.global_t2p_rt_decorators_ts_decorations_1597____21a9141597
            value_7 = value_7._value if not value_7._state else value_7.get()
            value_8 = local_t2p_l39_f5e4bdac94_0
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            if not isinstance(value_7, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
            value_10 = id(value_9) in value_7.entries
            value_11 = not (value_10)
            value_6 = value_11
        if value_6:
            return None
        else:
            pass
        value_12 = state.global_t2p_rt_decorators_ts_decorations_1597____21a9141597
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = local_t2p_l39_f5e4bdac94_0
        if value_13.tag != 7:
            raise PortableFault(1, None)
        value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
        value_15 = fn_t2p_rt_decorators_ts_fresh_1666____e764a501ad(state)
        if not isinstance(value_12, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
        value_16 = value_12.entries.get(id(value_14))
        if value_16 is None:
            value_17 = value_15
        else:
            value_17 = value_16[1]
        value_18 = value_17
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
        local_t2p_l41_2e65edf862_20 = value_20
        local_t2p_l42_cf6373f4d7_21 = 0.0
        while True:
            value_23 = local_t2p_l42_cf6373f4d7_21
            value_24 = local_t2p_l41_2e65edf862_20
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = len(value_25.cells)
            value_27 = int(value_26) & ((1 << 64) - 1)
            value_28 = float(value_27)
            value_29 = value_23 < value_28
            value_30 = value_29
            if not value_30:
                break
            try:
                value_31 = local_t2p_l41_2e65edf862_20
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l42_cf6373f4d7_21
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
                value_36 = value_32.cells[value_35]
                value_36 = value_36._value if not value_36._state else value_36.get()
                value_37 = local_t2p_l40_8779ef86a9_1
                value_38 = _Vector([], 0)
                local_t2p_l43_afdf41e8b9_38 = _Cell(value_38)
                value_40 = local_t2p_l43_afdf41e8b9_38
                value_41 = value_40
                value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_36, value_37, value_41, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_43 = local_t2p_l42_cf6373f4d7_21
                value_44 = value_43 + 1.0
                local_t2p_l42_cf6373f4d7_21 = value_44
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746 = False
def fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1):
    "Generated function: fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746"
    global _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746 = True
    try:
        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: decorator context.metadata needs Symbol.metadata", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21 = False
def fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, local_t2p_l49_dfa465f779_3, _by_value=False):
    "Generated function: fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21"
    if not _by_value:
        local_t2p_l46_1d7e83e9bb_0 = local_t2p_l46_1d7e83e9bb_0._value if not local_t2p_l46_1d7e83e9bb_0._state else local_t2p_l46_1d7e83e9bb_0.get()
        local_t2p_l47_e24738c294_1 = local_t2p_l47_e24738c294_1._value if not local_t2p_l47_e24738c294_1._state else local_t2p_l47_e24738c294_1.get()
        local_t2p_l49_dfa465f779_3 = local_t2p_l49_dfa465f779_3._value if not local_t2p_l49_dfa465f779_3._state else local_t2p_l49_dfa465f779_3.get()
    global _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21 = True
    try:
        value_5 = local_t2p_l47_e24738c294_1
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = 0.0
        if math.isnan(value_7):
            value_7 = 0
        elif math.isinf(value_7):
            value_7 = ((1 << 64) - 1) if value_7 > 0 else 0
        else:
            value_7 = int(value_7)
        value_8 = int(value_7) & ((1 << 64) - 1)
        if value_8 < 0 or value_8 >= len(value_6.cells):
            raise PortableFault(1, None)
        value_9 = value_6.cells[value_8]
        value_9 = value_9._value if not value_9._state else value_9.get()
        if value_9:
            value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Already initialized", True)
            return value_10
        else:
            pass
        value_11 = local_t2p_l49_dfa465f779_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        local_t2p_l50_a93244f920_12 = value_12
        value_14 = local_t2p_l50_a93244f920_12
        value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_14, True)
        value_16 = not (value_15)
        if value_16:
            value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Function expected", True)
            return value_17
        else:
            pass
        value_18 = local_t2p_l46_1d7e83e9bb_0
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = local_t2p_l50_a93244f920_12
        value_21 = value_19.capacity
        try:
            value_19.cells.append(_Cell(value_20))
            value_22 = len(value_19.cells)
            value_19.capacity = value_21 if value_22 <= value_21 else max(value_22, max(1, value_21 * 2))
            if value_19.capacity != value_21:
                value_19.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_23 = local_t2p_l46_1d7e83e9bb_0
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = len(value_24.cells)
        value_26 = int(value_25) & ((1 << 64) - 1)
        value_27 = float(value_26)
        value_28 = value_27
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4 = False
def fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, _by_value=False):
    "Generated function: fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
        local_t2p_l53_5fc9cb59f5_2 = local_t2p_l53_5fc9cb59f5_2._value if not local_t2p_l53_5fc9cb59f5_2._state else local_t2p_l53_5fc9cb59f5_2.get()
    global _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4 = True
    try:
        value_4 = local_t2p_l53_5fc9cb59f5_2
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, 0.0, True)
        value_6 = local_t2p_l51_495981ac44_0
        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_5, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6 = False
def fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2, _by_value=False):
    "Generated function: fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6"
    if not _by_value:
        local_t2p_l54_0591951947_0 = local_t2p_l54_0591951947_0._value if not local_t2p_l54_0591951947_0._state else local_t2p_l54_0591951947_0.get()
        local_t2p_l56_3eec12e389_2 = local_t2p_l56_3eec12e389_2._value if not local_t2p_l56_3eec12e389_2._state else local_t2p_l56_3eec12e389_2.get()
    global _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6, unit_51fda80c043a, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6 = True
    try:
        value_4 = local_t2p_l56_3eec12e389_2
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, 0.0, True)
        value_6 = local_t2p_l54_0591951947_0
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_decorators_ts_decorations_1597____7ff8cc77d2(state):
    "Generated function: fn_t2p_rt_decorators_ts_decorations_1597____7ff8cc77d2"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value
