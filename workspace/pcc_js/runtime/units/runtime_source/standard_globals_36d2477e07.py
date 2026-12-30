# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_standard_globals_ts_IntegerView_3_dc9db51d48(_RecordFields):
    "Source record: t2p_u7432705f72745f7374616e646172645f676c6f62616c735f7473_s496e7465676572566965775f33333736"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_buffer_d0ca8c2ac0(self):
        return self._cell(0)

    @property
    def _slot_bytes_277089d91c(self):
        return self._cell(1)

    @property
    def _slot_start_cced28c6dc(self):
        return self._cell(2)

    @property
    def _slot_length_0f82aca66a(self):
        return self._cell(3)

_linked_fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898 = False
def fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898(state, local_t2p_l0_f2d30b3280_0, _by_value=False):
    "Generated function: fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898, unit_10a897eda7c4, unit_276a81d31fb4, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5229676a188f, unit_6b6e53409227, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_9740c4ec9700, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_be57b8cdc201, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e5eebd9d5d41, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_f957848ece40
    if not _linked_fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source import intl_segmenter_892a90a254 as unit_6b6e53409227
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import uri_component_4e42414345 as unit_9740c4ec9700
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import json_201babb57d as unit_be57b8cdc201
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_be0a698d8c as unit_e5eebd9d5d41
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import dynamic_scope_5ca393ba81 as unit_f957848ece40
        _linked_fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898 = True
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        value_3 = value_2 == "encodeURIComponent"
        if value_3:
            value_4 = unit_9740c4ec9700.fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be(state)
            return value_4
        else:
            pass
        value_5 = local_t2p_l0_f2d30b3280_0
        value_6 = value_5 == "decodeURIComponent"
        if value_6:
            value_7 = unit_9740c4ec9700.fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab(state)
            return value_7
        else:
            pass
        value_8 = local_t2p_l0_f2d30b3280_0
        value_9 = value_8 == "URIError"
        if value_9:
            value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsURIErrorClass_113741____c4022b495d(state)
            return value_10
        else:
            pass
        value_11 = local_t2p_l0_f2d30b3280_0
        value_12 = value_11 == "WeakMap"
        if value_12:
            value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb(state)
            return value_13
        else:
            pass
        value_14 = local_t2p_l0_f2d30b3280_0
        value_15 = value_14 == "WeakSet"
        if value_15:
            value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWeakSetClass_303569____1b6c6d8a11(state)
            return value_16
        else:
            pass
        value_17 = local_t2p_l0_f2d30b3280_0
        value_18 = value_17 == "Symbol"
        if value_18:
            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSymbolGlobal_122939____db22e16a66(state)
            return value_19
        else:
            pass
        value_20 = local_t2p_l0_f2d30b3280_0
        value_21 = value_20 == "Reflect"
        if value_21:
            value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsReflectGlobal_265177____a5b051b641(state)
            return value_22
        else:
            pass
        value_23 = local_t2p_l0_f2d30b3280_0
        value_24 = value_23 == "eval"
        if value_24:
            value_25 = unit_f957848ece40.fn_t2p_rt_dynamic_scope_ts_jsEvalGlobal_842_94ee791054(state)
            return value_25
        else:
            pass
        value_26 = local_t2p_l0_f2d30b3280_0
        value_27 = value_26 == "Function"
        if value_27:
            value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8(state)
            return value_28
        else:
            pass
        value_29 = local_t2p_l0_f2d30b3280_0
        value_30 = value_29 == "ReferenceError"
        if value_30:
            value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsReferenceErrorClass_114_73c2720ca3(state)
            return value_31
        else:
            pass
        value_32 = local_t2p_l0_f2d30b3280_0
        value_33 = value_32 == "SuppressedError"
        if value_33:
            value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c(state)
            return value_34
        else:
            pass
        value_35 = local_t2p_l0_f2d30b3280_0
        value_36 = value_35 == "Error"
        if value_36:
            value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
            return value_37
        else:
            pass
        value_38 = local_t2p_l0_f2d30b3280_0
        value_39 = value_38 == "TypeError"
        if value_39:
            value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445(state)
            return value_40
        else:
            pass
        value_41 = local_t2p_l0_f2d30b3280_0
        value_42 = value_41 == "RangeError"
        if value_42:
            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            return value_43
        else:
            pass
        value_44 = local_t2p_l0_f2d30b3280_0
        value_45 = value_44 == "SyntaxError"
        if value_45:
            value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state)
            return value_46
        else:
            pass
        value_47 = local_t2p_l0_f2d30b3280_0
        value_48 = value_47 == "Map"
        if value_48:
            value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsMapClass_313033____60d4aea09c(state)
            return value_49
        else:
            pass
        value_50 = local_t2p_l0_f2d30b3280_0
        value_51 = value_50 == "Set"
        if value_51:
            value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetClass_314148____202b591e49(state)
            return value_52
        else:
            pass
        value_53 = local_t2p_l0_f2d30b3280_0
        value_54 = value_53 == "Object"
        if value_54:
            value_55 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
            return value_55
        else:
            pass
        value_56 = local_t2p_l0_f2d30b3280_0
        value_57 = value_56 == "Array"
        if value_57:
            value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state)
            return value_58
        else:
            pass
        value_59 = local_t2p_l0_f2d30b3280_0
        value_60 = value_59 == "Math"
        if value_60:
            value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsMathGlobal_387161____e7004efa5b(state)
            return value_61
        else:
            pass
        value_62 = local_t2p_l0_f2d30b3280_0
        value_63 = value_62 == "Number"
        if value_63:
            value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4(state)
            return value_64
        else:
            pass
        value_65 = local_t2p_l0_f2d30b3280_0
        value_66 = value_65 == "String"
        if value_66:
            value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee(state)
            return value_67
        else:
            pass
        value_68 = local_t2p_l0_f2d30b3280_0
        value_69 = value_68 == "Boolean"
        if value_69:
            value_70 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsBooleanGlobal_136293____016c8ccad6(state)
            return value_70
        else:
            pass
        value_71 = local_t2p_l0_f2d30b3280_0
        value_72 = value_71 == "Date"
        if value_72:
            value_73 = unit_e5eebd9d5d41.fn_t2p_rt_date_ts_jsDateGlobal_13240____4070d58070(state)
            return value_73
        else:
            pass
        value_74 = local_t2p_l0_f2d30b3280_0
        value_75 = value_74 == "Intl"
        if value_75:
            value_76 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28(state)
            return value_76
        else:
            pass
        value_77 = local_t2p_l0_f2d30b3280_0
        value_78 = value_77 == "Proxy"
        if value_78:
            value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsProxyGlobal_264741____1bfdf9f2a0(state)
            return value_79
        else:
            pass
        value_80 = local_t2p_l0_f2d30b3280_0
        value_81 = value_80 == "JSON"
        if value_81:
            value_82 = unit_be57b8cdc201.fn_t2p_rt_json_ts_jsJsonGlobal_18240____63c06ede7d(state)
            return value_82
        else:
            pass
        value_83 = local_t2p_l0_f2d30b3280_0
        value_84 = value_83 == "RegExp"
        if value_84:
            value_85 = unit_5229676a188f.fn_t2p_rt_regexp_ts_jsRegExpGlobal_67642____90341e3bbe(state)
            return value_85
        else:
            pass
        value_86 = local_t2p_l0_f2d30b3280_0
        value_87 = value_86 == "Promise"
        if value_87:
            value_88 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state)
            return value_88
        else:
            pass
        value_89 = local_t2p_l0_f2d30b3280_0
        value_90 = value_89 == "AggregateError"
        if value_90:
            value_91 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551(state)
            return value_91
        else:
            pass
        value_92 = local_t2p_l0_f2d30b3280_0
        value_93 = value_92 == "BigInt"
        if value_93:
            value_94 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565(state)
            return value_94
        else:
            pass
        value_95 = local_t2p_l0_f2d30b3280_0
        value_96 = value_95 == "WeakRef"
        if value_96:
            value_97 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWeakRefClass_294840____1a4c5d2887(state)
            return value_97
        else:
            pass
        value_98 = local_t2p_l0_f2d30b3280_0
        value_99 = value_98 == "parseInt"
        if value_99:
            value_100 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsParseIntFunction_393207_eac048ab85(state)
            return value_100
        else:
            pass
        value_101 = local_t2p_l0_f2d30b3280_0
        value_102 = value_101 == "parseFloat"
        if value_102:
            value_103 = unit_73e301235121.fn_t2p_rt_core_ts_jsParseFloatFunction_3934_bc8d0e631b(state)
            return value_103
        else:
            pass
        value_104 = local_t2p_l0_f2d30b3280_0
        value_105 = value_104 == "isNaN"
        if value_105:
            value_106 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsNaNFunction_393690____566cd8b212(state)
            return value_106
        else:
            pass
        value_107 = local_t2p_l0_f2d30b3280_0
        value_108 = value_107 == "isFinite"
        if value_108:
            value_109 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsFiniteFunction_393910_19e4d97387(state)
            return value_109
        else:
            pass
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_110
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_standard_globals_ts_jsIntegerData_e1c76db02f = False
def fn_t2p_rt_standard_globals_ts_jsIntegerData_e1c76db02f(state):
    "Generated function: fn_t2p_rt_standard_globals_ts_jsIntegerData_e1c76db02f"
    global _linked_fn_t2p_rt_standard_globals_ts_jsIntegerData_e1c76db02f, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_standard_globals_ts_jsIntegerData_e1c76db02f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_standard_globals_ts_jsIntegerData_e1c76db02f = True
    try:
        value_1 = _WeakMap(state._heap)
        local_t2p_l1_135d58562b_1 = value_1
        value_3 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_3, True)
        value_5 = [_Cell(item) for item in ("getBigInt64", "getBigUint64", "getFloat16", "getFloat32", "getFloat64", "setBigInt64", "setBigUint64", "setFloat16", "setFloat32", "setFloat64",)]
        value_6 = _Vector(value_5, 10)
        local_t2p_l2_2f5406a576_6 = _Cell(value_6)
        value_8 = local_t2p_l2_2f5406a576_6
        value_9 = value_8
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_4, "DataView.prototype", value_9, True)
        local_t2p_l3_4724bf89c3_10 = value_10
        def value_12():
            def invoke(argument0):
                return fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785(state, _Cell(argument0))
            def clone():
                return value_12()
            return _Function(fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785, invoke, clone, state._function_code(fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785), (state, ))
        value_13 = value_12()
        local_t2p_l4_683efe3e44_13 = value_13
        def value_15():
            def invoke(argument0, argument1):
                return fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_15()
            return _Function(fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7, invoke, clone, state._function_code(fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7), (state, ))
        value_16 = value_15()
        value_17 = local_t2p_l1_135d58562b_1
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l4_683efe3e44_13
        value_20 = _Cell(value_19)
        def value_21(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = value_24.clone() if value_24 is not None else None
                value_26 = _Cell(value_25)
                return value_21(value_23, value_26)
            return _Function(fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca, invoke, clone, state._function_code(fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca), (state, capture0, capture1,))
        value_27 = value_21(value_18, value_20)
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, "DataView", 1.0, value_16, value_27, "function DataView() { [native code] }", True)
        local_t2p_l5_b0cb50bf84_28 = value_28
        value_30 = local_t2p_l5_b0cb50bf84_28
        value_31 = value_30.tag
        value_32 = value_31 != 7
        value_33 = value_32
        if not value_32:
            value_34 = local_t2p_l3_4724bf89c3_10
            value_35 = value_34.tag
            value_36 = value_35 != 7
            value_33 = value_36
        if value_33:
            value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing DataView prototype", True)
            return value_37
        else:
            pass
        value_38 = local_t2p_l5_b0cb50bf84_28
        if value_38.tag != 7:
            raise PortableFault(1, None)
        value_39 = (value_38._payload[0] if type(value_38._payload) is tuple else value_38._payload[0].get())
        value_40 = local_t2p_l3_4724bf89c3_10
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_39, "prototype", value_40, False, False, False, True)
        value_42 = local_t2p_l3_4724bf89c3_10
        if value_42.tag != 7:
            raise PortableFault(1, None)
        value_43 = (value_42._payload[0] if type(value_42._payload) is tuple else value_42._payload[0].get())
        value_44 = local_t2p_l5_b0cb50bf84_28
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_43, "constructor", value_44, False, True, True, True)
        value_46 = local_t2p_l3_4724bf89c3_10
        value_47 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        value_48 = _Cell(value_47)
        value_49 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toPrimitive", True)
        value_50 = _Cell(value_49)
        value_51 = _Vector([value_48, value_50], 2)
        local_t2p_l6_67104717c4_51 = _Cell(value_51)
        value_53 = local_t2p_l6_67104717c4_51
        value_54 = value_53
        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_46, value_54, True)
        value_56 = local_t2p_l3_4724bf89c3_10
        if value_56.tag != 7:
            raise PortableFault(1, None)
        value_57 = (value_56._payload[0] if type(value_56._payload) is tuple else value_56._payload[0].get())
        value_58 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        value_59 = "DataView"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_57, value_58, value_60, False, False, True, True)
        value_62 = local_t2p_l1_135d58562b_1
        value_63 = _Cell(value_62)
        def value_64(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_65 = capture0._value if not capture0._state else capture0.get()
                value_66 = _Cell(value_65)
                return value_64(value_66)
            return _Function(fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17, invoke, clone, state._function_code(fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17), (state, capture0,))
        value_67 = value_64(value_63)
        local_t2p_l7_cf2c831fd4_67 = value_67
        value_69 = _Cell("buffer")
        value_70 = _Cell("byteOffset")
        value_71 = _Cell("byteLength")
        value_72 = _Vector([value_69, value_70, value_71], 3)
        local_t2p_l8_73d7c64049_72 = _Cell(value_72)
        value_74 = local_t2p_l8_73d7c64049_72
        value_75 = value_74
        local_t2p_l9_48b1474cb7_75 = value_75
        local_t2p_l10_bfb1783f2d_76 = 0.0
        while True:
            value_78 = local_t2p_l10_bfb1783f2d_76
            value_79 = local_t2p_l9_48b1474cb7_75
            if value_79 is None:
                raise PortableFault(1, None)
            value_80 = value_79._value if not value_79._state else value_79.get()
            value_81 = len(value_80.cells)
            value_82 = int(value_81) & ((1 << 64) - 1)
            value_83 = float(value_82)
            value_84 = value_78 < value_83
            value_85 = value_84
            if not value_85:
                break
            try:
                value_86 = local_t2p_l9_48b1474cb7_75
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86._value if not value_86._state else value_86.get()
                value_88 = local_t2p_l10_bfb1783f2d_76
                value_89 = value_88
                if math.isnan(value_89):
                    value_89 = 0
                elif math.isinf(value_89):
                    value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                else:
                    value_89 = int(value_89)
                value_90 = int(value_89) & ((1 << 64) - 1)
                if value_90 < 0 or value_90 >= len(value_87.cells):
                    raise PortableFault(1, None)
                value_91 = value_87.cells[value_90]
                value_91 = value_91._value if not value_91._state else value_91.get()
                local_t2p_l11_3de17e38ad_91 = value_91
                value_93 = local_t2p_l3_4724bf89c3_10
                if value_93.tag != 7:
                    raise PortableFault(1, None)
                value_94 = (value_93._payload[0] if type(value_93._payload) is tuple else value_93._payload[0].get())
                value_95 = local_t2p_l11_3de17e38ad_91
                value_96 = local_t2p_l11_3de17e38ad_91
                value_97 = "get " + value_96
                value_98 = local_t2p_l7_cf2c831fd4_67
                value_99 = _Cell(value_98)
                value_100 = local_t2p_l11_3de17e38ad_91
                value_101 = _Cell(value_100)
                def value_102(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_103 = capture0._value if not capture0._state else capture0.get()
                        value_104 = value_103.clone() if value_103 is not None else None
                        value_105 = _Cell(value_104)
                        value_106 = capture1._value if not capture1._state else capture1.get()
                        value_107 = _Cell(value_106)
                        return value_102(value_105, value_107)
                    return _Function(fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e, invoke, clone, state._function_code(fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e), (state, capture0, capture1,))
                value_108 = value_102(value_99, value_101)
                value_109 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_97, 0.0, value_108, True)
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_94, value_95, value_109, value_110, False, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_112 = local_t2p_l10_bfb1783f2d_76
                value_113 = value_112 + 1.0
                local_t2p_l10_bfb1783f2d_76 = value_113
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l12_ce5cecb714_113 = 0.0
        while True:
            value_115 = local_t2p_l12_ce5cecb714_113
            value_116 = value_115 < 12.0
            value_117 = value_116
            if not value_117:
                break
            try:
                value_118 = local_t2p_l12_ce5cecb714_113
                value_119 = value_118 >= 6.0
                local_t2p_l13_7c5e0b83ce_119 = value_119
                value_121 = local_t2p_l12_ce5cecb714_113
                if 6.0 == 0.0:
                    value_122 = float('nan')
                else:
                    try:
                        value_122 = math.fmod(value_121, 6.0)
                    except ValueError:
                        value_122 = float('nan')
                value_123 = value_122 >= 3.0
                local_t2p_l14_1e0578a88a_123 = value_123
                value_125 = local_t2p_l12_ce5cecb714_113
                if 3.0 == 0.0:
                    value_126 = float('nan')
                else:
                    try:
                        value_126 = math.fmod(value_125, 3.0)
                    except ValueError:
                        value_126 = float('nan')
                value_127 = value_126 == 0.0
                if value_127:
                    value_128 = 1.0
                else:
                    value_129 = local_t2p_l12_ce5cecb714_113
                    if 3.0 == 0.0:
                        value_130 = float('nan')
                    else:
                        try:
                            value_130 = math.fmod(value_129, 3.0)
                        except ValueError:
                            value_130 = float('nan')
                    value_131 = value_130 == 1.0
                    if value_131:
                        value_132 = 2.0
                    else:
                        value_132 = 4.0
                    value_128 = value_132
                local_t2p_l15_c11a0aeb31_132 = value_128
                value_134 = local_t2p_l13_7c5e0b83ce_119
                if value_134:
                    value_135 = "set"
                else:
                    value_135 = "get"
                value_136 = local_t2p_l14_1e0578a88a_123
                if value_136:
                    value_137 = "Int"
                else:
                    value_137 = "Uint"
                value_138 = value_135 + value_137
                value_139 = local_t2p_l15_c11a0aeb31_132
                value_140 = value_139 == 1.0
                if value_140:
                    value_141 = "8"
                else:
                    value_142 = local_t2p_l15_c11a0aeb31_132
                    value_143 = value_142 == 2.0
                    if value_143:
                        value_144 = "16"
                    else:
                        value_144 = "32"
                    value_141 = value_144
                value_145 = value_138 + value_141
                local_t2p_l16_0ee134e0ea_145 = value_145
                value_147 = local_t2p_l3_4724bf89c3_10
                if value_147.tag != 7:
                    raise PortableFault(1, None)
                value_148 = (value_147._payload[0] if type(value_147._payload) is tuple else value_147._payload[0].get())
                value_149 = local_t2p_l16_0ee134e0ea_145
                value_150 = local_t2p_l16_0ee134e0ea_145
                value_151 = local_t2p_l13_7c5e0b83ce_119
                if value_151:
                    value_152 = 2.0
                else:
                    value_152 = 1.0
                value_153 = local_t2p_l4_683efe3e44_13
                value_154 = _Cell(value_153)
                value_155 = local_t2p_l7_cf2c831fd4_67
                value_156 = _Cell(value_155)
                value_157 = local_t2p_l13_7c5e0b83ce_119
                value_158 = _Cell(value_157)
                value_159 = local_t2p_l14_1e0578a88a_123
                value_160 = _Cell(value_159)
                value_161 = local_t2p_l15_c11a0aeb31_132
                value_162 = _Cell(value_161)
                value_163 = local_t2p_l16_0ee134e0ea_145
                value_164 = _Cell(value_163)
                def value_165(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6, argument7):
                        return fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_166 = capture0._value if not capture0._state else capture0.get()
                        value_167 = value_166.clone() if value_166 is not None else None
                        value_168 = _Cell(value_167)
                        value_169 = capture1._value if not capture1._state else capture1.get()
                        value_170 = value_169.clone() if value_169 is not None else None
                        value_171 = _Cell(value_170)
                        value_172 = capture2._value if not capture2._state else capture2.get()
                        value_173 = _Cell(value_172)
                        value_174 = capture3._value if not capture3._state else capture3.get()
                        value_175 = _Cell(value_174)
                        value_176 = capture4._value if not capture4._state else capture4.get()
                        value_177 = _Cell(value_176)
                        value_178 = capture5._value if not capture5._state else capture5.get()
                        value_179 = _Cell(value_178)
                        return value_165(value_168, value_171, value_173, value_175, value_177, value_179)
                    return _Function(fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c, invoke, clone, state._function_code(fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_180 = value_165(value_154, value_156, value_158, value_160, value_162, value_164)
                value_181 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_150, value_152, value_180, True)
                value_182 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_148, value_149, value_181, False, True, True, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_183 = local_t2p_l12_ce5cecb714_113
                value_184 = value_183 + 1.0
                local_t2p_l12_ce5cecb714_113 = value_184
            except _Continue:
                continue
            except _Break:
                break
        value_185 = local_t2p_l5_b0cb50bf84_28
        return value_185
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785 = False
def fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785(state, local_t2p_l17_abcbcd630c_0, _by_value=False):
    "Generated function: fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
    global _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785 = True
    try:
        value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
        value_3 = local_t2p_l17_abcbcd630c_0
        value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_2, value_3, True)
        value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7 = False
def fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1):
    "Generated function: fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7"
    global _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Constructor DataView requires 'new'", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca = False
def fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca(state, local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2, local_t2p_l23_70c7383ef8_3, _by_value=False):
    "Generated function: fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca"
    if not _by_value:
        local_t2p_l20_414de710bd_0 = local_t2p_l20_414de710bd_0._value if not local_t2p_l20_414de710bd_0._state else local_t2p_l20_414de710bd_0.get()
        local_t2p_l21_5df930dc86_1 = local_t2p_l21_5df930dc86_1._value if not local_t2p_l21_5df930dc86_1._state else local_t2p_l21_5df930dc86_1.get()
        local_t2p_l22_ac72df1520_2 = local_t2p_l22_ac72df1520_2._value if not local_t2p_l22_ac72df1520_2._state else local_t2p_l22_ac72df1520_2.get()
        local_t2p_l23_70c7383ef8_3 = local_t2p_l23_70c7383ef8_3._value if not local_t2p_l23_70c7383ef8_3._state else local_t2p_l23_70c7383ef8_3.get()
    global _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca = True
    try:
        value_5 = local_t2p_l22_ac72df1520_2
        value_6 = value_5.tag
        value_7 = value_6 != 7
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing DataView receiver", True)
            return value_8
        else:
            pass
        value_9 = local_t2p_l23_70c7383ef8_3
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 0.0, True)
        local_t2p_l24_80c640f929_10 = value_10
        value_12 = local_t2p_l24_80c640f929_10
        value_13 = value_12.tag
        value_14 = value_13 != 7
        value_15 = value_14
        if not value_14:
            value_16 = local_t2p_l24_80c640f929_10
            if value_16.tag != 7:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[6].get() if value_18._addressed & (1 << 6) else value_18._fields[6])
            value_20 = _storage._read_tag_f170232bf178d6(value_19, None)
            value_21 = value_20 != 34
            value_15 = value_21
        if value_15:
            value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "First argument to DataView constructor must be an ArrayBuffer", True)
            return value_22
        else:
            pass
        value_23 = local_t2p_l24_80c640f929_10
        if value_23.tag != 7:
            raise PortableFault(1, None)
        value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[6].get() if value_25._addressed & (1 << 6) else value_25._fields[6])
        if value_26.tag != 34:
            raise PortableFault(1, None)
        value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
        local_t2p_l25_e68f9c066f_29 = value_29
        value_31 = local_t2p_l23_70c7383ef8_3
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_31, 1.0, True)
        value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_32, True)
        local_t2p_l26_3953cfda15_33 = value_33
        value_35 = local_t2p_l26_3953cfda15_33
        value_36 = value_35 < 0.0
        value_37 = value_36
        if not value_36:
            value_38 = local_t2p_l26_3953cfda15_33
            value_39 = local_t2p_l25_e68f9c066f_29
            if value_39 is None:
                raise PortableFault(1, None)
            value_40 = value_39._value if not value_39._state else value_39.get()
            value_41 = len(value_40.cells)
            value_42 = int(value_41) & ((1 << 64) - 1)
            value_43 = float(value_42)
            value_44 = value_38 > value_43
            value_37 = value_44
        if value_37:
            value_45 = local_t2p_l21_5df930dc86_1
            value_46 = local_t2p_l26_3953cfda15_33
            value_47 = value_46
            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_47,))
            value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_48, True)
            value_50 = "Start offset " + value_49
            value_51 = value_50 + " is outside the bounds of the buffer"
            if value_45 is None:
                raise PortableFault(1, None)
            value_52 = value_45.invoke(value_51)
            return value_52
        else:
            pass
        value_53 = local_t2p_l23_70c7383ef8_3
        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_53, 2.0, True)
        local_t2p_l27_bbe1d21ecf_54 = value_54
        value_56 = local_t2p_l27_bbe1d21ecf_54
        value_57 = value_56.tag
        value_58 = value_57 == 0
        if value_58:
            value_60 = local_t2p_l25_e68f9c066f_29
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_62 = len(value_61.cells)
            value_63 = int(value_62) & ((1 << 64) - 1)
            value_64 = float(value_63)
            value_65 = local_t2p_l26_3953cfda15_33
            value_66 = value_64 - value_65
            value_59 = value_66
        else:
            value_67 = local_t2p_l27_bbe1d21ecf_54
            value_68 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_67, True)
            value_59 = value_68
        local_t2p_l28_fa5f01525c_68 = value_59
        value_70 = local_t2p_l28_fa5f01525c_68
        value_71 = value_70 < 0.0
        value_72 = value_71
        if not value_71:
            value_73 = local_t2p_l28_fa5f01525c_68
            value_74 = local_t2p_l25_e68f9c066f_29
            if value_74 is None:
                raise PortableFault(1, None)
            value_75 = value_74._value if not value_74._state else value_74.get()
            value_76 = len(value_75.cells)
            value_77 = int(value_76) & ((1 << 64) - 1)
            value_78 = float(value_77)
            value_79 = local_t2p_l26_3953cfda15_33
            value_80 = value_78 - value_79
            value_81 = value_73 > value_80
            value_72 = value_81
        if value_72:
            value_82 = local_t2p_l21_5df930dc86_1
            value_83 = local_t2p_l28_fa5f01525c_68
            value_84 = value_83
            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_84,))
            value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_85, True)
            value_87 = "Invalid DataView length " + value_86
            if value_82 is None:
                raise PortableFault(1, None)
            value_88 = value_82.invoke(value_87)
            return value_88
        else:
            pass
        value_89 = local_t2p_l24_80c640f929_10
        value_90 = local_t2p_l25_e68f9c066f_29
        value_91 = local_t2p_l26_3953cfda15_33
        value_92 = local_t2p_l28_fa5f01525c_68
        value_93 = Type_t2p_rt_standard_globals_ts_IntegerView_3_dc9db51d48(value_89, value_90, value_91, value_92)
        local_t2p_l29_4c5d1997b2_93 = _Cell(value_93)
        value_95 = local_t2p_l29_4c5d1997b2_93
        value_96 = value_95
        value_97 = _Cell(value_96)
        value_98 = _Vector([value_97], 1)
        local_t2p_l30_f4b3324412_98 = _Cell(value_98)
        value_100 = local_t2p_l30_f4b3324412_98
        value_101 = value_100
        local_t2p_l31_c45a39a612_101 = value_101
        value_103 = local_t2p_l20_414de710bd_0
        value_104 = local_t2p_l22_ac72df1520_2
        if value_104.tag != 7:
            raise PortableFault(1, None)
        value_105 = (value_104._payload[0] if type(value_104._payload) is tuple else value_104._payload[0].get())
        value_106 = local_t2p_l31_c45a39a612_101
        if not isinstance(value_103, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_103.check(state._heap, value_105, 1, "t2p: invalid weak-table handle")
        value_103.set_entry(value_105, value_106)
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_107
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17 = False
def fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, _by_value=False):
    "Generated function: fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
        local_t2p_l33_2273933e52_1 = local_t2p_l33_2273933e52_1._value if not local_t2p_l33_2273933e52_1._state else local_t2p_l33_2273933e52_1.get()
        local_t2p_l34_ff37ecc8ca_2 = local_t2p_l34_ff37ecc8ca_2._value if not local_t2p_l34_ff37ecc8ca_2._state else local_t2p_l34_ff37ecc8ca_2.get()
    global _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17 = True
    try:
        value_4 = _Vector([], 0)
        local_t2p_l35_b2aa569bbd_4 = _Cell(value_4)
        value_6 = local_t2p_l35_b2aa569bbd_4
        value_7 = value_6
        local_t2p_l36_817f2a98e4_7 = value_7
        value_9 = local_t2p_l33_2273933e52_1
        value_10 = value_9.tag
        value_11 = value_10 == 7
        if value_11:
            value_13 = local_t2p_l32_adacdc6612_0
            value_14 = local_t2p_l33_2273933e52_1
            if value_14.tag != 7:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            value_16 = local_t2p_l36_817f2a98e4_7
            if not isinstance(value_13, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_13.check(state._heap, value_15, 1, "t2p: invalid weak-table handle")
            value_17 = value_13.entries.get(id(value_15))
            if value_17 is None:
                value_18 = value_16
            else:
                value_18 = value_17[1]
            value_19 = value_18
            value_12 = value_19
        else:
            value_20 = local_t2p_l36_817f2a98e4_7
            value_12 = value_20
        local_t2p_l37_91a9f6584d_20 = value_12
        value_22 = local_t2p_l37_91a9f6584d_20
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = len(value_23.cells)
        value_25 = int(value_24) & ((1 << 64) - 1)
        value_26 = float(value_25)
        value_27 = value_26 == 0.0
        if value_27:
            value_28 = local_t2p_l34_ff37ecc8ca_2
            value_29 = "Method DataView.prototype." + value_28
            value_30 = value_29 + " called on incompatible receiver "
            value_31 = local_t2p_l33_2273933e52_1
            value_32 = value_31.tag
            value_33 = value_32 == 7
            if value_33:
                value_34 = "#<Object>"
            else:
                value_35 = local_t2p_l33_2273933e52_1
                value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_35, True)
                value_34 = value_36
            value_37 = value_30 + value_34
            value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_37, True)
        else:
            pass
        value_39 = local_t2p_l37_91a9f6584d_20
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = 0.0
        if math.isnan(value_41):
            value_41 = 0
        elif math.isinf(value_41):
            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
        else:
            value_41 = int(value_41)
        value_42 = int(value_41) & ((1 << 64) - 1)
        if value_42 < 0 or value_42 >= len(value_40.cells):
            raise PortableFault(1, None)
        value_43 = value_40.cells[value_42]
        value_43 = value_43._value if not value_43._state else value_43.get()
        return value_43
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e = False
def fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, local_t2p_l41_2e65edf862_3, _by_value=False):
    "Generated function: fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
        local_t2p_l39_f5e4bdac94_1 = local_t2p_l39_f5e4bdac94_1._value if not local_t2p_l39_f5e4bdac94_1._state else local_t2p_l39_f5e4bdac94_1.get()
        local_t2p_l40_8779ef86a9_2 = local_t2p_l40_8779ef86a9_2._value if not local_t2p_l40_8779ef86a9_2._state else local_t2p_l40_8779ef86a9_2.get()
    global _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e = True
    try:
        value_5 = local_t2p_l38_1ba6fabe56_0
        value_6 = local_t2p_l40_8779ef86a9_2
        value_7 = local_t2p_l39_f5e4bdac94_1
        if value_5 is None:
            raise PortableFault(1, None)
        value_8 = value_5.invoke(value_6, value_7)
        local_t2p_l42_cf6373f4d7_8 = value_8
        value_10 = local_t2p_l39_f5e4bdac94_1
        value_11 = value_10 == "buffer"
        if value_11:
            value_13 = local_t2p_l42_cf6373f4d7_8
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
            value_12 = value_15
        else:
            value_16 = local_t2p_l39_f5e4bdac94_1
            value_17 = value_16 == "byteOffset"
            if value_17:
                value_19 = local_t2p_l42_cf6373f4d7_8
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
                value_18 = value_21
            else:
                value_22 = local_t2p_l42_cf6373f4d7_8
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
                value_18 = value_24
            value_25 = value_18
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
            value_12 = value_26
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c = False
def fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2, local_t2p_l46_1d7e83e9bb_3, local_t2p_l47_e24738c294_4, local_t2p_l48_6e13c3f6c3_5, local_t2p_l49_dfa465f779_6, local_t2p_l50_a93244f920_7, _by_value=False):
    "Generated function: fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c"
    if not _by_value:
        local_t2p_l43_afdf41e8b9_0 = local_t2p_l43_afdf41e8b9_0._value if not local_t2p_l43_afdf41e8b9_0._state else local_t2p_l43_afdf41e8b9_0.get()
        local_t2p_l44_98e87f3811_1 = local_t2p_l44_98e87f3811_1._value if not local_t2p_l44_98e87f3811_1._state else local_t2p_l44_98e87f3811_1.get()
        local_t2p_l45_43479e4ff3_2 = local_t2p_l45_43479e4ff3_2._value if not local_t2p_l45_43479e4ff3_2._state else local_t2p_l45_43479e4ff3_2.get()
        local_t2p_l46_1d7e83e9bb_3 = local_t2p_l46_1d7e83e9bb_3._value if not local_t2p_l46_1d7e83e9bb_3._state else local_t2p_l46_1d7e83e9bb_3.get()
        local_t2p_l47_e24738c294_4 = local_t2p_l47_e24738c294_4._value if not local_t2p_l47_e24738c294_4._state else local_t2p_l47_e24738c294_4.get()
        local_t2p_l48_6e13c3f6c3_5 = local_t2p_l48_6e13c3f6c3_5._value if not local_t2p_l48_6e13c3f6c3_5._state else local_t2p_l48_6e13c3f6c3_5.get()
        local_t2p_l49_dfa465f779_6 = local_t2p_l49_dfa465f779_6._value if not local_t2p_l49_dfa465f779_6._state else local_t2p_l49_dfa465f779_6.get()
        local_t2p_l50_a93244f920_7 = local_t2p_l50_a93244f920_7._value if not local_t2p_l50_a93244f920_7._state else local_t2p_l50_a93244f920_7.get()
    global _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c, unit_4d89f1d7a209, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c = True
    try:
        value_9 = local_t2p_l44_98e87f3811_1
        value_10 = local_t2p_l49_dfa465f779_6
        value_11 = local_t2p_l48_6e13c3f6c3_5
        if value_9 is None:
            raise PortableFault(1, None)
        value_12 = value_9.invoke(value_10, value_11)
        local_t2p_l51_495981ac44_12 = value_12
        value_14 = local_t2p_l50_a93244f920_7
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_15, True)
        local_t2p_l52_4223434bf1_16 = value_16
        local_t2p_l53_5fc9cb59f5_17 = "Offset is outside the bounds of the DataView"
        value_19 = local_t2p_l52_4223434bf1_16
        value_20 = value_19 < 0.0
        value_21 = value_20
        if not value_20:
            value_22 = local_t2p_l52_4223434bf1_16
            value_23 = value_22 > 9007199254740991.0
            value_21 = value_23
        if value_21:
            value_24 = local_t2p_l43_afdf41e8b9_0
            value_25 = local_t2p_l53_5fc9cb59f5_17
            if value_24 is None:
                raise PortableFault(1, None)
            value_26 = value_24.invoke(value_25)
            return value_26
        else:
            pass
        value_27 = local_t2p_l45_43479e4ff3_2
        if value_27:
            value_29 = local_t2p_l50_a93244f920_7
            value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_29, 1.0, True)
            value_31 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_30, True)
            value_28 = value_31
        else:
            value_28 = 0.0
        local_t2p_l54_0591951947_31 = value_28
        value_33 = local_t2p_l50_a93244f920_7
        value_34 = local_t2p_l45_43479e4ff3_2
        if value_34:
            value_35 = 2.0
        else:
            value_35 = 1.0
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_33, value_35, True)
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
        local_t2p_l55_88de113ff7_37 = value_37
        value_39 = local_t2p_l52_4223434bf1_16
        value_40 = local_t2p_l51_495981ac44_12
        if value_40 is None:
            raise PortableFault(1, None)
        value_41 = value_40._value if not value_40._state else value_40.get()
        value_42 = (value_41._fields[3].get() if value_41._addressed & (1 << 3) else value_41._fields[3])
        value_43 = local_t2p_l47_e24738c294_4
        value_44 = value_42 - value_43
        value_45 = value_39 > value_44
        if value_45:
            value_46 = local_t2p_l43_afdf41e8b9_0
            value_47 = local_t2p_l53_5fc9cb59f5_17
            if value_46 is None:
                raise PortableFault(1, None)
            value_48 = value_46.invoke(value_47)
            return value_48
        else:
            pass
        local_t2p_l56_3eec12e389_48 = 1.0
        local_t2p_l57_b6d032597d_49 = 0.0
        while True:
            value_51 = local_t2p_l57_b6d032597d_49
            value_52 = local_t2p_l47_e24738c294_4
            value_53 = value_51 < value_52
            value_54 = value_53
            if not value_54:
                break
            try:
                value_55 = local_t2p_l51_495981ac44_12
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = (value_56._fields[2].get() if value_56._addressed & (1 << 2) else value_56._fields[2])
                value_58 = local_t2p_l52_4223434bf1_16
                value_59 = value_57 + value_58
                value_60 = local_t2p_l55_88de113ff7_37
                if value_60:
                    value_62 = local_t2p_l57_b6d032597d_49
                    value_61 = value_62
                else:
                    value_63 = local_t2p_l47_e24738c294_4
                    value_64 = value_63 - 1.0
                    value_65 = local_t2p_l57_b6d032597d_49
                    value_66 = value_64 - value_65
                    value_61 = value_66
                value_67 = value_59 + value_61
                local_t2p_l58_6c79e4146d_67 = value_67
                value_69 = local_t2p_l45_43479e4ff3_2
                if value_69:
                    value_70 = local_t2p_l54_0591951947_31
                    if 256.0 == 0.0:
                        value_71 = float('nan')
                    else:
                        try:
                            value_71 = math.fmod(value_70, 256.0)
                        except ValueError:
                            value_71 = float('nan')
                    local_t2p_l59_1390630493_71 = value_71
                    value_73 = None
                    try:
                        value_75 = local_t2p_l51_495981ac44_12
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75._value if not value_75._state else value_75.get()
                        value_77 = (value_76._fields[1].get() if value_76._addressed & (1 << 1) else value_76._fields[1])
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77._value if not value_77._state else value_77.get()
                        value_74 = value_78
                    except PortableFault as value_79:
                        value_73 = value_79
                        value_74 = None
                    value_80 = local_t2p_l58_6c79e4146d_67
                    value_81 = value_80
                    if math.isnan(value_81):
                        value_81 = 0
                    elif math.isinf(value_81):
                        value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                    else:
                        value_81 = int(value_81)
                    value_82 = int(value_81) & ((1 << 64) - 1)
                    value_83 = local_t2p_l59_1390630493_71
                    if value_73 is not None:
                        raise value_73
                    if value_82 < 0 or value_82 >= len(value_74.cells):
                        raise PortableFault(1, None)
                    value_74.cells[value_82].value = value_83
                    value_84 = local_t2p_l54_0591951947_31
                    value_85 = local_t2p_l59_1390630493_71
                    value_86 = value_84 - value_85
                    if 256.0 == 0.0:
                        value_87 = float('nan') if value_86 == 0.0 or math.isnan(value_86) else math.copysign(float('inf'), value_86 * math.copysign(1.0, 256.0))
                    else:
                        value_87 = value_86 / 256.0
                    local_t2p_l54_0591951947_31 = value_87
                else:
                    value_88 = local_t2p_l54_0591951947_31
                    value_89 = local_t2p_l51_495981ac44_12
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89._value if not value_89._state else value_89.get()
                    value_91 = (value_90._fields[1].get() if value_90._addressed & (1 << 1) else value_90._fields[1])
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91._value if not value_91._state else value_91.get()
                    value_93 = local_t2p_l58_6c79e4146d_67
                    value_94 = value_93
                    if math.isnan(value_94):
                        value_94 = 0
                    elif math.isinf(value_94):
                        value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                    else:
                        value_94 = int(value_94)
                    value_95 = int(value_94) & ((1 << 64) - 1)
                    if value_95 < 0 or value_95 >= len(value_92.cells):
                        raise PortableFault(1, None)
                    value_96 = value_92.cells[value_95]
                    value_96 = value_96._value if not value_96._state else value_96.get()
                    value_97 = local_t2p_l56_3eec12e389_48
                    value_98 = value_96 * value_97
                    value_99 = value_88 + value_98
                    local_t2p_l54_0591951947_31 = value_99
                value_100 = local_t2p_l56_3eec12e389_48
                value_101 = value_100 * 256.0
                local_t2p_l56_3eec12e389_48 = value_101
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_102 = local_t2p_l57_b6d032597d_49
                value_103 = value_102 + 1.0
                local_t2p_l57_b6d032597d_49 = value_103
            except _Continue:
                continue
            except _Break:
                break
        value_104 = local_t2p_l45_43479e4ff3_2
        if value_104:
            value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_105
        else:
            pass
        value_106 = local_t2p_l46_1d7e83e9bb_3
        value_107 = value_106
        if value_106:
            value_108 = local_t2p_l54_0591951947_31
            value_109 = local_t2p_l56_3eec12e389_48
            if 2.0 == 0.0:
                value_110 = float('nan') if value_109 == 0.0 or math.isnan(value_109) else math.copysign(float('inf'), value_109 * math.copysign(1.0, 2.0))
            else:
                value_110 = value_109 / 2.0
            value_111 = value_108 >= value_110
            value_107 = value_111
        if value_107:
            value_113 = local_t2p_l54_0591951947_31
            value_114 = local_t2p_l56_3eec12e389_48
            value_115 = value_113 - value_114
            value_112 = value_115
        else:
            value_116 = local_t2p_l54_0591951947_31
            value_112 = value_116
        value_117 = value_112
        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_117,))
        return value_118
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
