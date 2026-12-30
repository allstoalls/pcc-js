# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_uri_component_ts_digit_240____d21fc730da(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_uri_component_ts_digit_240____d21fc730da"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        value_3 = value_2 >= 48.0
        value_4 = value_3
        if value_3:
            value_5 = local_t2p_l0_f2d30b3280_0
            value_6 = value_5 <= 57.0
            value_4 = value_6
        if value_4:
            value_7 = local_t2p_l0_f2d30b3280_0
            value_8 = value_7 - 48.0
            return value_8
        else:
            pass
        value_9 = local_t2p_l0_f2d30b3280_0
        value_10 = value_9 >= 65.0
        value_11 = value_10
        if value_10:
            value_12 = local_t2p_l0_f2d30b3280_0
            value_13 = value_12 <= 70.0
            value_11 = value_13
        if value_11:
            value_14 = local_t2p_l0_f2d30b3280_0
            value_15 = value_14 - 55.0
            return value_15
        else:
            pass
        value_16 = local_t2p_l0_f2d30b3280_0
        value_17 = value_16 >= 97.0
        value_18 = value_17
        if value_17:
            value_19 = local_t2p_l0_f2d30b3280_0
            value_20 = value_19 <= 102.0
            value_18 = value_20
        if value_18:
            value_21 = local_t2p_l0_f2d30b3280_0
            value_22 = value_21 - 87.0
            return value_22
        else:
            pass
        value_23 = -(1.0)
        return value_23
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8 = False
def fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state):
    "Generated function: fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8"
    global _linked_fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8, unit_51fda80c043a, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8 = True
    try:
        value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsURIErrorClass_113741____c4022b495d(state)
        value_2 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_1, "URI malformed", True)
        value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_2, True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de = False
def fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de(state, local_t2p_l1_135d58562b_0, _by_value=False):
    "Generated function: fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    global _linked_fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de, unit_51fda80c043a, unit_8216e04c66d9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de = True
    try:
        value_2 = local_t2p_l1_135d58562b_0
        value_3 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_2, True)
        local_t2p_l2_2f5406a576_3 = value_3
        value_5 = local_t2p_l2_2f5406a576_3
        value_6 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca(state, value_5, True)
        local_t2p_l3_4724bf89c3_6 = value_6
        value_8 = _Vector([], 0)
        local_t2p_l4_683efe3e44_8 = _Cell(value_8)
        value_10 = local_t2p_l4_683efe3e44_8
        value_11 = value_10
        local_t2p_l5_b0cb50bf84_11 = value_11
        local_t2p_l6_67104717c4_12 = 0.0
        while True:
            value_14 = local_t2p_l6_67104717c4_12
            value_15 = local_t2p_l3_4724bf89c3_6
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
                value_22 = local_t2p_l3_4724bf89c3_6
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l6_67104717c4_12
                value_25 = value_24
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_27 = value_23.cells[value_26]
                value_27 = value_27._value if not value_27._state else value_27.get()
                value_28 = value_27 != 37.0
                if value_28:
                    value_29 = local_t2p_l5_b0cb50bf84_11
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = local_t2p_l3_4724bf89c3_6
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = local_t2p_l6_67104717c4_12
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
                    value_37 = value_30.capacity
                    try:
                        value_30.cells.append(_Cell(value_36))
                        value_38 = len(value_30.cells)
                        value_30.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                        if value_30.capacity != value_37:
                            value_30.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    raise _Continue()
                else:
                    pass
                value_39 = local_t2p_l6_67104717c4_12
                value_40 = value_39 + 2.0
                value_41 = local_t2p_l3_4724bf89c3_6
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = len(value_42.cells)
                value_44 = int(value_43) & ((1 << 64) - 1)
                value_45 = float(value_44)
                value_46 = value_40 >= value_45
                if value_46:
                    value_47 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                    return value_47
                else:
                    pass
                value_48 = local_t2p_l3_4724bf89c3_6
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48._value if not value_48._state else value_48.get()
                value_50 = local_t2p_l6_67104717c4_12
                value_51 = value_50 + 1.0
                value_52 = value_51
                if math.isnan(value_52):
                    value_52 = 0
                elif math.isinf(value_52):
                    value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                else:
                    value_52 = int(value_52)
                value_53 = int(value_52) & ((1 << 64) - 1)
                if value_53 < 0 or value_53 >= len(value_49.cells):
                    raise PortableFault(1, None)
                value_54 = value_49.cells[value_53]
                value_54 = value_54._value if not value_54._state else value_54.get()
                value_55 = fn_t2p_rt_uri_component_ts_digit_240____d21fc730da(state, value_54, True)
                local_t2p_l7_cf2c831fd4_55 = value_55
                value_57 = local_t2p_l3_4724bf89c3_6
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57._value if not value_57._state else value_57.get()
                value_59 = local_t2p_l6_67104717c4_12
                value_60 = value_59 + 2.0
                value_61 = value_60
                if math.isnan(value_61):
                    value_61 = 0
                elif math.isinf(value_61):
                    value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                else:
                    value_61 = int(value_61)
                value_62 = int(value_61) & ((1 << 64) - 1)
                if value_62 < 0 or value_62 >= len(value_58.cells):
                    raise PortableFault(1, None)
                value_63 = value_58.cells[value_62]
                value_63 = value_63._value if not value_63._state else value_63.get()
                value_64 = fn_t2p_rt_uri_component_ts_digit_240____d21fc730da(state, value_63, True)
                local_t2p_l8_73d7c64049_64 = value_64
                value_66 = local_t2p_l7_cf2c831fd4_55
                value_67 = value_66 < 0.0
                value_68 = value_67
                if not value_67:
                    value_69 = local_t2p_l8_73d7c64049_64
                    value_70 = value_69 < 0.0
                    value_68 = value_70
                if value_68:
                    value_71 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                    return value_71
                else:
                    pass
                value_72 = local_t2p_l5_b0cb50bf84_11
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_74 = local_t2p_l7_cf2c831fd4_55
                value_75 = value_74 * 16.0
                value_76 = local_t2p_l8_73d7c64049_64
                value_77 = value_75 + value_76
                value_78 = value_73.capacity
                try:
                    value_73.cells.append(_Cell(value_77))
                    value_79 = len(value_73.cells)
                    value_73.capacity = value_78 if value_79 <= value_78 else max(value_79, max(1, value_78 * 2))
                    if value_73.capacity != value_78:
                        value_73.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_80 = local_t2p_l6_67104717c4_12
                value_81 = value_80 + 2.0
                local_t2p_l6_67104717c4_12 = value_81
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_82 = local_t2p_l6_67104717c4_12
                value_83 = value_82 + 1.0
                local_t2p_l6_67104717c4_12 = value_83
            except _Continue:
                continue
            except _Break:
                break
        value_84 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Decoder_564____5e2457179a(state)
        value_85 = local_t2p_l5_b0cb50bf84_11
        value_86 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Decode_828____e1d02553a9(state, value_84, value_85, True, True)
        local_t2p_l9_48b1474cb7_86 = value_86
        value_88 = local_t2p_l9_48b1474cb7_86
        value_89 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca(state, value_88, True)
        local_t2p_l10_bfb1783f2d_89 = value_89
        value_91 = local_t2p_l10_bfb1783f2d_89
        if value_91 is None:
            raise PortableFault(1, None)
        value_92 = value_91._value if not value_91._state else value_91.get()
        value_93 = len(value_92.cells)
        value_94 = int(value_93) & ((1 << 64) - 1)
        value_95 = float(value_94)
        value_96 = local_t2p_l5_b0cb50bf84_11
        if value_96 is None:
            raise PortableFault(1, None)
        value_97 = value_96._value if not value_96._state else value_96.get()
        value_98 = len(value_97.cells)
        value_99 = int(value_98) & ((1 << 64) - 1)
        value_100 = float(value_99)
        value_101 = value_95 != value_100
        if value_101:
            value_102 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
            return value_102
        else:
            pass
        local_t2p_l11_3de17e38ad_102 = 0.0
        while True:
            value_104 = local_t2p_l11_3de17e38ad_102
            value_105 = local_t2p_l5_b0cb50bf84_11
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
                value_112 = local_t2p_l10_bfb1783f2d_89
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112._value if not value_112._state else value_112.get()
                value_114 = local_t2p_l11_3de17e38ad_102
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
                value_118 = local_t2p_l5_b0cb50bf84_11
                if value_118 is None:
                    raise PortableFault(1, None)
                value_119 = value_118._value if not value_118._state else value_118.get()
                value_120 = local_t2p_l11_3de17e38ad_102
                value_121 = value_120
                if math.isnan(value_121):
                    value_121 = 0
                elif math.isinf(value_121):
                    value_121 = ((1 << 64) - 1) if value_121 > 0 else 0
                else:
                    value_121 = int(value_121)
                value_122 = int(value_121) & ((1 << 64) - 1)
                if value_122 < 0 or value_122 >= len(value_119.cells):
                    raise PortableFault(1, None)
                value_123 = value_119.cells[value_122]
                value_123 = value_123._value if not value_123._state else value_123.get()
                value_124 = value_117 != value_123
                if value_124:
                    value_125 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                    return value_125
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_126 = local_t2p_l11_3de17e38ad_102
                value_127 = value_126 + 1.0
                local_t2p_l11_3de17e38ad_102 = value_127
            except _Continue:
                continue
            except _Break:
                break
        value_128 = local_t2p_l9_48b1474cb7_86
        value_129 = value_128
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
        return value_130
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab = False
def fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab(state):
    "Generated function: fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab"
    global _linked_fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab = True
    try:
        value_1 = state.global_t2p_rt_uri_component_ts_binding_209____d633017feb
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1, argument2, argument3):
                    return fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_4()
                return _Function(fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd, invoke, clone, state._function_code(fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd), (state, ))
            value_5 = value_4()
            value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "decodeURIComponent", 1.0, "function decodeURIComponent() { [native code] }", False, True, value_5, True)
            state.global_t2p_rt_uri_component_ts_binding_209____d633017feb.value = value_6
        else:
            pass
        value_7 = state.global_t2p_rt_uri_component_ts_binding_209____d633017feb
        value_7 = value_7._value if not value_7._state else value_7.get()
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_uri_component_ts_hexUpper_1523____f4db5aa3b0(state, local_t2p_l12_ce5cecb714_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_uri_component_ts_hexUpper_1523____f4db5aa3b0"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
    try:
        value_2 = local_t2p_l12_ce5cecb714_0
        value_3 = value_2 < 10.0
        if value_3:
            value_5 = local_t2p_l12_ce5cecb714_0
            value_6 = value_5 + 48.0
            value_4 = value_6
        else:
            value_7 = local_t2p_l12_ce5cecb714_0
            value_8 = value_7 + 55.0
            value_4 = value_8
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d = False
def fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d(state, local_t2p_l13_7c5e0b83ce_0, _by_value=False):
    "Generated function: fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
    global _linked_fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d, unit_51fda80c043a, unit_8216e04c66d9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d = True
    try:
        value_2 = local_t2p_l13_7c5e0b83ce_0
        value_3 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_2, True)
        local_t2p_l14_1e0578a88a_3 = value_3
        value_5 = local_t2p_l14_1e0578a88a_3
        value_6 = value_5.encode('utf-16-le')
        def value_7(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_8 = value_7(value_6)
        local_t2p_l15_c11a0aeb31_8 = _Cell(value_8)
        value_10 = local_t2p_l15_c11a0aeb31_8
        value_11 = value_10
        local_t2p_l16_0ee134e0ea_11 = value_11
        local_t2p_l17_abcbcd630c_12 = 0.0
        while True:
            value_14 = local_t2p_l17_abcbcd630c_12
            value_15 = local_t2p_l16_0ee134e0ea_11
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
                value_22 = local_t2p_l16_0ee134e0ea_11
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l17_abcbcd630c_12
                value_25 = value_24
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_27 = value_23.cells[value_26]
                value_27 = value_27._value if not value_27._state else value_27.get()
                local_t2p_l18_8601e4b9fd_27 = value_27
                value_29 = local_t2p_l18_8601e4b9fd_27
                value_30 = value_29 >= 55296.0
                value_31 = value_30
                if value_30:
                    value_32 = local_t2p_l18_8601e4b9fd_27
                    value_33 = value_32 <= 56319.0
                    value_31 = value_33
                if value_31:
                    value_34 = local_t2p_l17_abcbcd630c_12
                    value_35 = value_34 + 1.0
                    local_t2p_l17_abcbcd630c_12 = value_35
                    value_36 = local_t2p_l17_abcbcd630c_12
                    value_37 = local_t2p_l16_0ee134e0ea_11
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = len(value_38.cells)
                    value_40 = int(value_39) & ((1 << 64) - 1)
                    value_41 = float(value_40)
                    value_42 = value_36 >= value_41
                    value_43 = value_42
                    if not value_42:
                        value_44 = local_t2p_l16_0ee134e0ea_11
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44._value if not value_44._state else value_44.get()
                        value_46 = local_t2p_l17_abcbcd630c_12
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
                        value_50 = value_49 < 56320.0
                        value_43 = value_50
                    value_51 = value_43
                    if not value_43:
                        value_52 = local_t2p_l16_0ee134e0ea_11
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52._value if not value_52._state else value_52.get()
                        value_54 = local_t2p_l17_abcbcd630c_12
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
                        value_57 = value_53.cells[value_56]
                        value_57 = value_57._value if not value_57._state else value_57.get()
                        value_58 = value_57 > 57343.0
                        value_51 = value_58
                    if value_51:
                        value_59 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                        return value_59
                    else:
                        pass
                else:
                    value_60 = local_t2p_l18_8601e4b9fd_27
                    value_61 = value_60 >= 56320.0
                    value_62 = value_61
                    if value_61:
                        value_63 = local_t2p_l18_8601e4b9fd_27
                        value_64 = value_63 <= 57343.0
                        value_62 = value_64
                    if value_62:
                        value_65 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                        return value_65
                    else:
                        pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_66 = local_t2p_l17_abcbcd630c_12
                value_67 = value_66 + 1.0
                local_t2p_l17_abcbcd630c_12 = value_67
            except _Continue:
                continue
            except _Break:
                break
        value_68 = local_t2p_l14_1e0578a88a_3
        value_69 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca(state, value_68, True)
        local_t2p_l19_4c1a73dcb3_69 = value_69
        value_71 = _Vector([], 0)
        local_t2p_l20_414de710bd_71 = _Cell(value_71)
        value_73 = local_t2p_l20_414de710bd_71
        value_74 = value_73
        local_t2p_l21_5df930dc86_74 = value_74
        local_t2p_l22_ac72df1520_75 = 0.0
        while True:
            value_77 = local_t2p_l22_ac72df1520_75
            value_78 = local_t2p_l19_4c1a73dcb3_69
            if value_78 is None:
                raise PortableFault(1, None)
            value_79 = value_78._value if not value_78._state else value_78.get()
            value_80 = len(value_79.cells)
            value_81 = int(value_80) & ((1 << 64) - 1)
            value_82 = float(value_81)
            value_83 = value_77 < value_82
            value_84 = value_83
            if not value_84:
                break
            try:
                value_85 = local_t2p_l19_4c1a73dcb3_69
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85._value if not value_85._state else value_85.get()
                value_87 = local_t2p_l22_ac72df1520_75
                value_88 = value_87
                if math.isnan(value_88):
                    value_88 = 0
                elif math.isinf(value_88):
                    value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
                else:
                    value_88 = int(value_88)
                value_89 = int(value_88) & ((1 << 64) - 1)
                if value_89 < 0 or value_89 >= len(value_86.cells):
                    raise PortableFault(1, None)
                value_90 = value_86.cells[value_89]
                value_90 = value_90._value if not value_90._state else value_90.get()
                local_t2p_l23_70c7383ef8_90 = value_90
                value_92 = local_t2p_l23_70c7383ef8_90
                value_93 = value_92 >= 48.0
                value_94 = value_93
                if value_93:
                    value_95 = local_t2p_l23_70c7383ef8_90
                    value_96 = value_95 <= 57.0
                    value_94 = value_96
                value_97 = value_94
                if not value_94:
                    value_98 = local_t2p_l23_70c7383ef8_90
                    value_99 = value_98 >= 65.0
                    value_100 = value_99
                    if value_99:
                        value_101 = local_t2p_l23_70c7383ef8_90
                        value_102 = value_101 <= 90.0
                        value_100 = value_102
                    value_97 = value_100
                value_103 = value_97
                if not value_97:
                    value_104 = local_t2p_l23_70c7383ef8_90
                    value_105 = value_104 >= 97.0
                    value_106 = value_105
                    if value_105:
                        value_107 = local_t2p_l23_70c7383ef8_90
                        value_108 = value_107 <= 122.0
                        value_106 = value_108
                    value_103 = value_106
                value_109 = value_103
                if not value_103:
                    value_110 = local_t2p_l23_70c7383ef8_90
                    value_111 = value_110 == 33.0
                    value_109 = value_111
                value_112 = value_109
                if not value_109:
                    value_113 = local_t2p_l23_70c7383ef8_90
                    value_114 = value_113 >= 39.0
                    value_115 = value_114
                    if value_114:
                        value_116 = local_t2p_l23_70c7383ef8_90
                        value_117 = value_116 <= 42.0
                        value_115 = value_117
                    value_112 = value_115
                value_118 = value_112
                if not value_112:
                    value_119 = local_t2p_l23_70c7383ef8_90
                    value_120 = value_119 == 45.0
                    value_118 = value_120
                value_121 = value_118
                if not value_118:
                    value_122 = local_t2p_l23_70c7383ef8_90
                    value_123 = value_122 == 46.0
                    value_121 = value_123
                value_124 = value_121
                if not value_121:
                    value_125 = local_t2p_l23_70c7383ef8_90
                    value_126 = value_125 == 95.0
                    value_124 = value_126
                value_127 = value_124
                if not value_124:
                    value_128 = local_t2p_l23_70c7383ef8_90
                    value_129 = value_128 == 126.0
                    value_127 = value_129
                if value_127:
                    value_130 = local_t2p_l21_5df930dc86_74
                    if value_130 is None:
                        raise PortableFault(1, None)
                    value_131 = value_130._value if not value_130._state else value_130.get()
                    value_132 = local_t2p_l23_70c7383ef8_90
                    value_133 = value_131.capacity
                    try:
                        value_131.cells.append(_Cell(value_132))
                        value_134 = len(value_131.cells)
                        value_131.capacity = value_133 if value_134 <= value_133 else max(value_134, max(1, value_133 * 2))
                        if value_131.capacity != value_133:
                            value_131.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_135 = local_t2p_l23_70c7383ef8_90
                    if 16.0 == 0.0:
                        value_136 = float('nan')
                    else:
                        try:
                            value_136 = math.fmod(value_135, 16.0)
                        except ValueError:
                            value_136 = float('nan')
                    local_t2p_l24_80c640f929_136 = value_136
                    value_138 = local_t2p_l21_5df930dc86_74
                    if value_138 is None:
                        raise PortableFault(1, None)
                    value_139 = value_138._value if not value_138._state else value_138.get()
                    value_140 = value_139.capacity
                    try:
                        value_139.cells.append(_Cell(37.0))
                        value_141 = len(value_139.cells)
                        value_139.capacity = value_140 if value_141 <= value_140 else max(value_141, max(1, value_140 * 2))
                        if value_139.capacity != value_140:
                            value_139.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_142 = local_t2p_l21_5df930dc86_74
                    if value_142 is None:
                        raise PortableFault(1, None)
                    value_143 = value_142._value if not value_142._state else value_142.get()
                    value_144 = local_t2p_l23_70c7383ef8_90
                    value_145 = local_t2p_l24_80c640f929_136
                    value_146 = value_144 - value_145
                    if 16.0 == 0.0:
                        value_147 = float('nan') if value_146 == 0.0 or math.isnan(value_146) else math.copysign(float('inf'), value_146 * math.copysign(1.0, 16.0))
                    else:
                        value_147 = value_146 / 16.0
                    value_148 = fn_t2p_rt_uri_component_ts_hexUpper_1523____f4db5aa3b0(state, value_147, True)
                    value_149 = value_143.capacity
                    try:
                        value_143.cells.append(_Cell(value_148))
                        value_150 = len(value_143.cells)
                        value_143.capacity = value_149 if value_150 <= value_149 else max(value_150, max(1, value_149 * 2))
                        if value_143.capacity != value_149:
                            value_143.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_151 = local_t2p_l21_5df930dc86_74
                    if value_151 is None:
                        raise PortableFault(1, None)
                    value_152 = value_151._value if not value_151._state else value_151.get()
                    value_153 = local_t2p_l24_80c640f929_136
                    value_154 = fn_t2p_rt_uri_component_ts_hexUpper_1523____f4db5aa3b0(state, value_153, True)
                    value_155 = value_152.capacity
                    try:
                        value_152.cells.append(_Cell(value_154))
                        value_156 = len(value_152.cells)
                        value_152.capacity = value_155 if value_156 <= value_155 else max(value_156, max(1, value_155 * 2))
                        if value_152.capacity != value_155:
                            value_152.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_157 = local_t2p_l22_ac72df1520_75
                value_158 = value_157 + 1.0
                local_t2p_l22_ac72df1520_75 = value_158
            except _Continue:
                continue
            except _Break:
                break
        value_159 = local_t2p_l21_5df930dc86_74
        if value_159 is None:
            raise PortableFault(1, None)
        value_160 = value_159._value if not value_159._state else value_159.get()
        value_161 = 0.0
        if math.isnan(value_161):
            value_161 = 0
        elif math.isinf(value_161):
            value_161 = ((1 << 64) - 1) if value_161 > 0 else 0
        else:
            value_161 = int(value_161)
        value_162 = int(value_161) & ((1 << 64) - 1)
        value_163 = local_t2p_l21_5df930dc86_74
        if value_163 is None:
            raise PortableFault(1, None)
        value_164 = value_163._value if not value_163._state else value_163.get()
        value_165 = len(value_164.cells)
        value_166 = int(value_165) & ((1 << 64) - 1)
        value_167 = float(value_166)
        value_168 = value_167
        if math.isnan(value_168):
            value_168 = 0
        elif math.isinf(value_168):
            value_168 = ((1 << 64) - 1) if value_168 > 0 else 0
        else:
            value_168 = int(value_168)
        value_169 = int(value_168) & ((1 << 64) - 1)
        if value_162 < 0 or value_169 < value_162 or value_169 > len(value_160.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_170 = bytearray()
        for value_171 in range(value_162, value_169):
            value_172 = value_160.cells[value_171]
            value_172 = value_172._value if not value_172._state else value_172.get()
            if not (0 <= value_172 <= 65535) or int(value_172) != value_172:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_173 = int(value_172)
            value_170.append(value_173 & 255)
            value_170.append(value_173 >> 8)
        try:
            value_174 = value_170.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_175 = value_174
        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
        return value_176
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be = False
def fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be(state):
    "Generated function: fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be"
    global _linked_fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be = True
    try:
        value_1 = state.global_t2p_rt_uri_component_ts_encoder_1492____1a30df21ad
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1, argument2, argument3):
                    return fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_4()
                return _Function(fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266, invoke, clone, state._function_code(fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266), (state, ))
            value_5 = value_4()
            value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "encodeURIComponent", 1.0, "function encodeURIComponent() { [native code] }", False, True, value_5, True)
            state.global_t2p_rt_uri_component_ts_encoder_1492____1a30df21ad.value = value_6
        else:
            pass
        value_7 = state.global_t2p_rt_uri_component_ts_encoder_1492____1a30df21ad
        value_7 = value_7._value if not value_7._state else value_7.get()
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd = False
def fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, _by_value=False):
    "Generated function: fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd"
    if not _by_value:
        local_t2p_l28_fa5f01525c_3 = local_t2p_l28_fa5f01525c_3._value if not local_t2p_l28_fa5f01525c_3._state else local_t2p_l28_fa5f01525c_3.get()
    global _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd, unit_51fda80c043a
    if not _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd = True
    try:
        value_5 = local_t2p_l28_fa5f01525c_3
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de(state, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266 = False
def fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3, _by_value=False):
    "Generated function: fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266"
    if not _by_value:
        local_t2p_l32_adacdc6612_3 = local_t2p_l32_adacdc6612_3._value if not local_t2p_l32_adacdc6612_3._state else local_t2p_l32_adacdc6612_3.get()
    global _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266, unit_51fda80c043a
    if not _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266 = True
    try:
        value_5 = local_t2p_l32_adacdc6612_3
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d(state, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_uri_component_ts_binding_209___in_b14dcbe645 = False
def fn_t2p_rt_uri_component_ts_binding_209___in_b14dcbe645(state):
    "Generated function: fn_t2p_rt_uri_component_ts_binding_209___in_b14dcbe645"
    global _linked_fn_t2p_rt_uri_component_ts_binding_209___in_b14dcbe645, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_uri_component_ts_binding_209___in_b14dcbe645:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_uri_component_ts_binding_209___in_b14dcbe645 = True
    try:
        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_uri_component_ts_encoder_1492___i_220a57a679 = False
def fn_t2p_rt_uri_component_ts_encoder_1492___i_220a57a679(state):
    "Generated function: fn_t2p_rt_uri_component_ts_encoder_1492___i_220a57a679"
    global _linked_fn_t2p_rt_uri_component_ts_encoder_1492___i_220a57a679, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_uri_component_ts_encoder_1492___i_220a57a679:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_uri_component_ts_encoder_1492___i_220a57a679 = True
    try:
        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_1
        return None
    except _Return as returned:
        return returned.value
