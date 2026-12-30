# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_wideWrite_54693____39402e3a28 = False
def fn_t2p_rt_core_ts_wideWrite_54693____39402e3a28(state, local_t2p_l386_24bcf44e94_0, local_t2p_l387_4172b1a838_1, local_t2p_l388_6f31287587_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_wideWrite_54693____39402e3a28"
    if not _by_value:
        local_t2p_l386_24bcf44e94_0 = local_t2p_l386_24bcf44e94_0._value if not local_t2p_l386_24bcf44e94_0._state else local_t2p_l386_24bcf44e94_0.get()
        local_t2p_l387_4172b1a838_1 = local_t2p_l387_4172b1a838_1._value if not local_t2p_l387_4172b1a838_1._state else local_t2p_l387_4172b1a838_1.get()
        local_t2p_l388_6f31287587_2 = local_t2p_l388_6f31287587_2._value if not local_t2p_l388_6f31287587_2._state else local_t2p_l388_6f31287587_2.get()
    global _linked_fn_t2p_rt_core_ts_wideWrite_54693____39402e3a28, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_wideWrite_54693____39402e3a28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_wideWrite_54693____39402e3a28 = True
    try:
        value_4 = local_t2p_l386_24bcf44e94_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
        value_7 = value_6 == 3.0
        if value_7:
            value_9 = local_t2p_l388_6f31287587_2
            value_10 = fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_9, True)
            value_8 = value_10
        else:
            value_11 = local_t2p_l388_6f31287587_2
            value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_11, True)
            value_8 = value_12
        local_t2p_l389_3da7494dc8_12 = value_8
        value_14 = local_t2p_l387_4172b1a838_1
        value_15 = value_14 < 0.0
        if value_15:
            return None
        else:
            pass
        value_16 = local_t2p_l386_24bcf44e94_0
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
        local_t2p_l390_a7b6cdc305_20 = value_20
        value_22 = local_t2p_l386_24bcf44e94_0
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
        value_25 = local_t2p_l387_4172b1a838_1
        value_26 = local_t2p_l386_24bcf44e94_0
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypedElementSize_53290__0194a8fb65(state, value_28, True)
        value_30 = value_25 * value_29
        value_31 = value_24 + value_30
        local_t2p_l391_0a6d4143c5_31 = value_31
        value_33 = local_t2p_l386_24bcf44e94_0
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = (value_34._fields[3].get() if value_34._addressed & (1 << 3) else value_34._fields[3])
        value_36 = value_35 < 3.0
        if value_36:
            value_37 = local_t2p_l390_a7b6cdc305_20
            value_38 = local_t2p_l391_0a6d4143c5_31
            value_39 = local_t2p_l389_3da7494dc8_12
            value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_storeWord_53542____d22e4a807f(state, value_37, value_38, value_39, True)
            return None
        else:
            pass
        value_41 = local_t2p_l389_3da7494dc8_12
        value_42 = value_41 < 0.0
        if value_42:
            value_44 = local_t2p_l389_3da7494dc8_12
            value_45 = -(value_44)
            value_43 = value_45
        else:
            value_46 = local_t2p_l389_3da7494dc8_12
            value_43 = value_46
        local_t2p_l392_0156687b58_46 = value_43
        local_t2p_l393_684f42a4bb_47 = 1023.0
        local_t2p_l394_ee865972b1_48 = 0.0
        value_50 = local_t2p_l389_3da7494dc8_12
        value_51 = local_t2p_l389_3da7494dc8_12
        value_52 = value_50 != value_51
        if value_52:
            local_t2p_l393_684f42a4bb_47 = 2047.0
            local_t2p_l394_ee865972b1_48 = 0.5
            local_t2p_l392_0156687b58_46 = 0.0
        else:
            value_53 = local_t2p_l392_0156687b58_46
            if 0.0 == 0.0:
                value_54 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
            else:
                value_54 = 1.0 / 0.0
            value_55 = value_53 == value_54
            if value_55:
                local_t2p_l393_684f42a4bb_47 = 2047.0
            else:
                value_56 = local_t2p_l392_0156687b58_46
                value_57 = value_56 == 0.0
                if value_57:
                    local_t2p_l393_684f42a4bb_47 = 0.0
                else:
                    while True:
                        value_58 = local_t2p_l392_0156687b58_46
                        value_59 = value_58 >= 2.0
                        value_60 = value_59
                        if not value_60:
                            break
                        try:
                            value_61 = local_t2p_l392_0156687b58_46
                            if 2.0 == 0.0:
                                value_62 = float('nan') if value_61 == 0.0 or math.isnan(value_61) else math.copysign(float('inf'), value_61 * math.copysign(1.0, 2.0))
                            else:
                                value_62 = value_61 / 2.0
                            local_t2p_l392_0156687b58_46 = value_62
                            value_63 = local_t2p_l393_684f42a4bb_47
                            value_64 = value_63 + 1.0
                            local_t2p_l393_684f42a4bb_47 = value_64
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
                        value_65 = local_t2p_l392_0156687b58_46
                        value_66 = value_65 < 1.0
                        value_67 = value_66
                        if value_66:
                            value_68 = local_t2p_l393_684f42a4bb_47
                            value_69 = value_68 > 1.0
                            value_67 = value_69
                        value_70 = value_67
                        if not value_70:
                            break
                        try:
                            value_71 = local_t2p_l392_0156687b58_46
                            value_72 = value_71 * 2.0
                            local_t2p_l392_0156687b58_46 = value_72
                            value_73 = local_t2p_l393_684f42a4bb_47
                            value_74 = value_73 - 1.0
                            local_t2p_l393_684f42a4bb_47 = value_74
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
                    value_75 = local_t2p_l392_0156687b58_46
                    value_76 = value_75 < 1.0
                    if value_76:
                        local_t2p_l393_684f42a4bb_47 = 0.0
                        value_77 = local_t2p_l392_0156687b58_46
                        local_t2p_l394_ee865972b1_48 = value_77
                    else:
                        value_78 = local_t2p_l392_0156687b58_46
                        value_79 = value_78 - 1.0
                        local_t2p_l394_ee865972b1_48 = value_79
        value_80 = local_t2p_l394_ee865972b1_48
        value_81 = value_80 * 4503599627370496.0
        local_t2p_l395_a63f6b0a08_81 = value_81
        value_83 = local_t2p_l395_a63f6b0a08_81
        if 4294967296.0 == 0.0:
            value_84 = float('nan')
        else:
            try:
                value_84 = math.fmod(value_83, 4294967296.0)
            except ValueError:
                value_84 = float('nan')
        local_t2p_l396_9ca710b6bd_84 = value_84
        value_86 = local_t2p_l390_a7b6cdc305_20
        value_87 = local_t2p_l391_0a6d4143c5_31
        value_88 = local_t2p_l396_9ca710b6bd_84
        value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_storeWord_53542____d22e4a807f(state, value_86, value_87, value_88, True)
        value_90 = local_t2p_l390_a7b6cdc305_20
        value_91 = local_t2p_l391_0a6d4143c5_31
        value_92 = value_91 + 4.0
        value_93 = local_t2p_l395_a63f6b0a08_81
        value_94 = local_t2p_l396_9ca710b6bd_84
        value_95 = value_93 - value_94
        if 4294967296.0 == 0.0:
            value_96 = float('nan') if value_95 == 0.0 or math.isnan(value_95) else math.copysign(float('inf'), value_95 * math.copysign(1.0, 4294967296.0))
        else:
            value_96 = value_95 / 4294967296.0
        value_97 = local_t2p_l393_684f42a4bb_47
        value_98 = value_97 * 1048576.0
        value_99 = value_96 + value_98
        value_100 = local_t2p_l389_3da7494dc8_12
        value_101 = value_100 < 0.0
        value_102 = value_101
        if not value_101:
            value_103 = local_t2p_l389_3da7494dc8_12
            value_104 = value_103 == 0.0
            value_105 = value_104
            if value_104:
                value_106 = local_t2p_l389_3da7494dc8_12
                if value_106 == 0.0:
                    value_107 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_106))
                else:
                    value_107 = 1.0 / value_106
                value_108 = value_107 < 0.0
                value_105 = value_108
            value_102 = value_105
        if value_102:
            value_109 = 2147483648.0
        else:
            value_109 = 0.0
        value_110 = value_99 + value_109
        value_111 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_storeWord_53542____d22e4a807f(state, value_90, value_92, value_110, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378 = False
def fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, local_t2p_l468_2160f67ed6_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378"
    if not _by_value:
        local_t2p_l468_2160f67ed6_0 = local_t2p_l468_2160f67ed6_0._value if not local_t2p_l468_2160f67ed6_0._state else local_t2p_l468_2160f67ed6_0.get()
    global _linked_fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378 = True
    try:
        value_2 = local_t2p_l468_2160f67ed6_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l468_2160f67ed6_0
            if value_6.tag != 7:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
            value_10 = _storage._read_tag_f170232bf178d6(value_9, None)
            value_11 = value_10 == 3
            value_5 = value_11
        if value_5:
            value_12 = local_t2p_l468_2160f67ed6_0
            if value_12.tag != 7:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
            if value_15.tag != 3:
                raise PortableFault(1, None)
            value_16 = (value_15._payload[2] if type(value_15._payload) is tuple else value_15._payload[2].get())
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
            return value_18
        else:
            pass
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: this array operation needs its source receiver protocol", True)
        return 0.0
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717 = False
def fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717(state, local_t2p_l497_ae6655a79d_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717"
    if not _by_value:
        local_t2p_l497_ae6655a79d_0 = local_t2p_l497_ae6655a79d_0._value if not local_t2p_l497_ae6655a79d_0._state else local_t2p_l497_ae6655a79d_0.get()
    global _linked_fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717, unit_232313f05355, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717 = True
    try:
        value_2 = local_t2p_l497_ae6655a79d_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        if value_4:
            def value_5():
                def invoke(argument0, argument1):
                    return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_speciesThis_67086____7b0c3b9e4a(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_5()
                return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_speciesThis_67086____7b0c3b9e4a, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_speciesThis_67086____7b0c3b9e4a), (state, ))
            value_6 = value_5()
            value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get [Symbol.species]", 0.0, value_6, True)
            local_t2p_l498_469f77a78e_7 = value_7
            value_9 = None
            try:
                value_11 = local_t2p_l497_ae6655a79d_0
                if value_11.tag != 7:
                    raise PortableFault(1, None)
                value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_10 = value_13
            except PortableFault as value_14:
                value_9 = value_14
                value_10 = None
            value_15 = local_t2p_l498_469f77a78e_7
            if value_9 is not None:
                raise value_9
            value_10._cell(7).value = value_15
            value_16 = local_t2p_l497_ae6655a79d_0
            if value_16.tag != 7:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "species", True)
            value_19 = local_t2p_l498_469f77a78e_7
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414(state, value_17, value_18, value_19, value_20, False, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db = False
def fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, local_t2p_l541_21c83f85b0_0, local_t2p_l542_38d677de85_1, local_t2p_l543_2f6cc98940_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db"
    if not _by_value:
        local_t2p_l541_21c83f85b0_0 = local_t2p_l541_21c83f85b0_0._value if not local_t2p_l541_21c83f85b0_0._state else local_t2p_l541_21c83f85b0_0.get()
        local_t2p_l542_38d677de85_1 = local_t2p_l542_38d677de85_1._value if not local_t2p_l542_38d677de85_1._state else local_t2p_l542_38d677de85_1.get()
        local_t2p_l543_2f6cc98940_2 = local_t2p_l543_2f6cc98940_2._value if not local_t2p_l543_2f6cc98940_2._state else local_t2p_l543_2f6cc98940_2.get()
    global _linked_fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db = True
    try:
        value_4 = local_t2p_l541_21c83f85b0_0
        value_5 = local_t2p_l543_2f6cc98940_2
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_6,))
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_4, "length", value_7, False, False, True, True)
        value_9 = local_t2p_l541_21c83f85b0_0
        value_10 = local_t2p_l542_38d677de85_1
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_9, "name", value_12, False, False, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5 = False
def fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5(state, local_t2p_l584_57f02854f9_0, local_t2p_l585_ac66cdd81c_1):
    "Generated function: fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5"
    global _linked_fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5 = True
    try:
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_1d5c90aad8 = False
def fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_1d5c90aad8(state, local_t2p_l644_1fb6468999_0, local_t2p_l645_e74e9d1d11_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_1d5c90aad8"
    if not _by_value:
        local_t2p_l644_1fb6468999_0 = local_t2p_l644_1fb6468999_0._value if not local_t2p_l644_1fb6468999_0._state else local_t2p_l644_1fb6468999_0.get()
        local_t2p_l645_e74e9d1d11_1 = local_t2p_l645_e74e9d1d11_1._value if not local_t2p_l645_e74e9d1d11_1._state else local_t2p_l645_e74e9d1d11_1.get()
    global _linked_fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_1d5c90aad8, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_1d5c90aad8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_1d5c90aad8 = True
    try:
        value_3 = local_t2p_l644_1fb6468999_0
        value_4 = local_t2p_l645_e74e9d1d11_1
        value_5 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_constructReceiver_96477___213c9bc33b(state, value_3, value_4, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_125_c0f3bca4ee = False
def fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_125_c0f3bca4ee(state, local_t2p_l939_cbe7f05893_0, local_t2p_l940_d44095e315_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_125_c0f3bca4ee"
    if not _by_value:
        local_t2p_l939_cbe7f05893_0 = local_t2p_l939_cbe7f05893_0._value if not local_t2p_l939_cbe7f05893_0._state else local_t2p_l939_cbe7f05893_0.get()
        local_t2p_l940_d44095e315_1 = local_t2p_l940_d44095e315_1._value if not local_t2p_l940_d44095e315_1._state else local_t2p_l940_d44095e315_1.get()
    global _linked_fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_125_c0f3bca4ee, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_125_c0f3bca4ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_125_c0f3bca4ee = True
    try:
        value_3 = local_t2p_l939_cbe7f05893_0
        value_4 = local_t2p_l940_d44095e315_1
        value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_ordinaryPrimitive_372447__62bfabb4bd(state, value_3, value_4, "", True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26 = False
def fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, local_t2p_l1015_0e45ce844a_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26"
    if not _by_value:
        local_t2p_l1015_0e45ce844a_0 = local_t2p_l1015_0e45ce844a_0._value if not local_t2p_l1015_0e45ce844a_0._state else local_t2p_l1015_0e45ce844a_0.get()
    global _linked_fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26 = True
    try:
        value_2 = local_t2p_l1015_0e45ce844a_0
        value_3 = value_2.tag
        local_t2p_l1016_c31e294762_3 = value_3
        value_5 = local_t2p_l1016_c31e294762_3
        value_6 = value_5 == 0
        if value_6:
            return "undefined"
        else:
            value_7 = local_t2p_l1016_c31e294762_3
            value_8 = value_7 == 1
            if value_8:
                return "object"
            else:
                value_9 = local_t2p_l1016_c31e294762_3
                value_10 = value_9 == 2
                if value_10:
                    return "boolean"
                else:
                    value_11 = local_t2p_l1016_c31e294762_3
                    value_12 = value_11 == 3
                    if value_12:
                        return "number"
                    else:
                        value_13 = local_t2p_l1016_c31e294762_3
                        value_14 = value_13 == 5
                        if value_14:
                            return "string"
                        else:
                            value_15 = local_t2p_l1016_c31e294762_3
                            value_16 = value_15 == 4
                            if value_16:
                                def value_17():
                                    nonlocal local_t2p_l1015_0e45ce844a_0, local_t2p_l1016_c31e294762_3
                                    raise _Return("string")
                                value_17()
                            else:
                                def value_18():
                                    nonlocal local_t2p_l1015_0e45ce844a_0, local_t2p_l1016_c31e294762_3
                                    value_19 = local_t2p_l1016_c31e294762_3
                                    value_20 = value_19 == 6
                                    if value_20:
                                        raise _Return("symbol")
                                    else:
                                        value_21 = local_t2p_l1016_c31e294762_3
                                        value_22 = value_21 == 8
                                        if value_22:
                                            raise _Return("bigint")
                                        else:
                                            value_23 = local_t2p_l1016_c31e294762_3
                                            value_24 = value_23 == 7
                                            if value_24:
                                                value_25 = local_t2p_l1015_0e45ce844a_0
                                                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_25, True)
                                                if value_26:
                                                    raise _Return("function")
                                                else:
                                                    pass
                                                raise _Return("object")
                                            else:
                                                pass
                                value_18()
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintCompareText_142424__dbd9f81ac0 = False
def fn_t2p_rt_core_ts_bigintCompareText_142424__dbd9f81ac0(state, local_t2p_l1088_6ec90a5108_0, local_t2p_l1089_a8052eb324_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_bigintCompareText_142424__dbd9f81ac0"
    if not _by_value:
        local_t2p_l1088_6ec90a5108_0 = local_t2p_l1088_6ec90a5108_0._value if not local_t2p_l1088_6ec90a5108_0._state else local_t2p_l1088_6ec90a5108_0.get()
        local_t2p_l1089_a8052eb324_1 = local_t2p_l1089_a8052eb324_1._value if not local_t2p_l1089_a8052eb324_1._state else local_t2p_l1089_a8052eb324_1.get()
    global _linked_fn_t2p_rt_core_ts_bigintCompareText_142424__dbd9f81ac0, unit_4d89f1d7a209, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_bigintCompareText_142424__dbd9f81ac0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_bigintCompareText_142424__dbd9f81ac0 = True
    try:
        value_3 = local_t2p_l1088_6ec90a5108_0
        value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintNegative_140163____3fdd2c1d11(state, value_3, True)
        local_t2p_l1090_04032e6ced_4 = value_4
        value_6 = local_t2p_l1089_a8052eb324_1
        value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintNegative_140163____3fdd2c1d11(state, value_6, True)
        local_t2p_l1091_b2f5ec971b_7 = value_7
        value_9 = local_t2p_l1090_04032e6ced_4
        value_10 = local_t2p_l1091_b2f5ec971b_7
        value_11 = value_9 != value_10
        if value_11:
            value_12 = local_t2p_l1090_04032e6ced_4
            if value_12:
                value_14 = -(1.0)
                value_13 = value_14
            else:
                value_13 = 1.0
            return value_13
        else:
            pass
        value_15 = local_t2p_l1088_6ec90a5108_0
        value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintMagnitude_139907____9031924e0b(state, value_15, True)
        value_17 = local_t2p_l1089_a8052eb324_1
        value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintMagnitude_139907____9031924e0b(state, value_17, True)
        value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_digitTextCompare_142199___edad7b806e(state, value_16, value_18, True)
        local_t2p_l1092_b1d9b8ff39_19 = value_19
        value_21 = local_t2p_l1090_04032e6ced_4
        if value_21:
            value_23 = local_t2p_l1092_b1d9b8ff39_19
            value_24 = -(value_23)
            value_22 = value_24
        else:
            value_25 = local_t2p_l1092_b1d9b8ff39_19
            value_22 = value_25
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_primitiveToBigInt_145223__3048d9f4fa = False
def fn_t2p_rt_core_ts_primitiveToBigInt_145223__3048d9f4fa(state, local_t2p_l1108_afe448de57_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_primitiveToBigInt_145223__3048d9f4fa"
    if not _by_value:
        local_t2p_l1108_afe448de57_0 = local_t2p_l1108_afe448de57_0._value if not local_t2p_l1108_afe448de57_0._state else local_t2p_l1108_afe448de57_0.get()
    global _linked_fn_t2p_rt_core_ts_primitiveToBigInt_145223__3048d9f4fa, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_primitiveToBigInt_145223__3048d9f4fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_primitiveToBigInt_145223__3048d9f4fa = True
    try:
        value_2 = local_t2p_l1108_afe448de57_0
        value_3 = value_2.tag
        value_4 = value_3 == 8
        if value_4:
            value_5 = local_t2p_l1108_afe448de57_0
            return value_5
        else:
            pass
        value_6 = local_t2p_l1108_afe448de57_0
        value_7 = value_6.tag
        value_8 = value_7 == 2
        if value_8:
            value_9 = local_t2p_l1108_afe448de57_0
            if value_9.tag != 2:
                raise PortableFault(1, None)
            value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
            if value_10:
                value_11 = 1.0
            else:
                value_11 = 0.0
            value_12 = _Cell(value_11)
            value_13 = _Vector([value_12], 1)
            local_t2p_l1109_d7d3661532_13 = _Cell(value_13)
            value_15 = local_t2p_l1109_d7d3661532_13
            value_16 = value_15
            value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintFromDigits_139385___cee58eaf79(state, False, value_16, True)
            return value_17
        else:
            pass
        value_18 = local_t2p_l1108_afe448de57_0
        value_19 = value_18.tag
        value_20 = value_19 == 4
        if value_20:
            value_21 = local_t2p_l1108_afe448de57_0
            if value_21.tag != 4:
                raise PortableFault(1, None)
            value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
            value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a(state, value_22, True)
            local_t2p_l1110_fb1984120f_23 = value_23
            value_25 = local_t2p_l1110_fb1984120f_23
            value_26 = value_25.tag
            value_27 = value_26 == 8
            if value_27:
                value_28 = local_t2p_l1110_fb1984120f_23
                return value_28
            else:
                pass
            value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state)
            value_30 = local_t2p_l1108_afe448de57_0
            if value_30.tag != 4:
                raise PortableFault(1, None)
            value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
            value_32 = "Cannot convert " + value_31
            value_33 = value_32 + " to a BigInt"
            value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_29, value_33, True)
            value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_34, True)
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_36
        else:
            pass
        value_37 = local_t2p_l1108_afe448de57_0
        value_38 = value_37.tag
        value_39 = value_38 == 6
        if value_39:
            value_40 = local_t2p_l1108_afe448de57_0
            if value_40.tag != 6:
                raise PortableFault(1, None)
            value_41 = (value_40._payload[0] if type(value_40._payload) is tuple else value_40._payload[0].get())
            value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_41, True)
            value_43 = "Cannot convert " + value_42
            value_44 = value_43 + " to a BigInt"
            value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_44, True)
            return value_45
        else:
            pass
        value_46 = local_t2p_l1108_afe448de57_0
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_46, True)
        value_48 = "Cannot convert " + value_47
        value_49 = value_48 + " to a BigInt"
        value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_49, True)
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565 = False
def fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565(state):
    "Generated function: fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565"
    global _linked_fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_bigintGlobalCache_139247__9731ad94a4
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintCall_145864____070c505b79(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintCall_145864____070c505b79, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintCall_145864____070c505b79), (state, ))
            value_5 = value_4()
            value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "BigInt", 1.0, value_5, True)
            local_t2p_l1138_803c20f5a9_6 = value_6
            value_8 = local_t2p_l1138_803c20f5a9_6
            state.global_t2p_rt_core_ts_bigintGlobalCache_139247__9731ad94a4.value = value_8
            value_9 = local_t2p_l1138_803c20f5a9_6
            value_10 = value_9.tag
            value_11 = value_10 == 7
            if value_11:
                value_12 = local_t2p_l1138_803c20f5a9_6
                if value_12.tag != 7:
                    raise PortableFault(1, None)
                value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
                value_14 = state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71
                value_14 = value_14._value if not value_14._state else value_14.get()
                value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_14, True)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_13, "prototype", value_15, False, False, False, True)
            else:
                pass
            value_17 = state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71
            value_17 = value_17._value if not value_17._state else value_17.get()
            value_18 = local_t2p_l1138_803c20f5a9_6
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_17, "constructor", value_18, False, True, True, True)
            value_20 = state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71
            value_20 = value_20._value if not value_20._state else value_20.get()
            def value_21():
                def invoke(argument0, argument1):
                    return unit_f3e69b8f1871.fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_21()
                return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943), (state, ))
            value_22 = value_21()
            value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "toString", 0.0, value_22, True)
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_20, "toString", value_23, False, True, True, True)
            value_25 = state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71
            value_25 = value_25._value if not value_25._state else value_25.get()
            def value_26():
                def invoke(argument0, argument1):
                    return unit_73e301235121.fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_26()
                return _Function(unit_73e301235121.fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d), (state, ))
            value_27 = value_26()
            value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "valueOf", 0.0, value_27, True)
            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_25, "valueOf", value_28, False, True, True, True)
            value_30 = state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71
            value_30 = value_30._value if not value_30._state else value_30.get()
            def value_31():
                def invoke(argument0, argument1):
                    return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_31()
                return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f), (state, ))
            value_32 = value_31()
            value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "toLocaleString", 0.0, value_32, True)
            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_30, "toLocaleString", value_33, False, True, True, True)
            value_35 = state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71
            value_35 = value_35._value if not value_35._state else value_35.get()
            value_36 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
            value_37 = "BigInt"
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_35, value_36, value_38, False, False, True, True)
        else:
            pass
        value_40 = state.global_t2p_rt_core_ts_bigintGlobalCache_139247__9731ad94a4
        value_40 = value_40._value if not value_40._state else value_40.get()
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsStringUnitRange_161234__f04f024947 = False
def fn_t2p_rt_core_ts_jsStringUnitRange_161234__f04f024947(state, local_t2p_l1256_db7b8302ba_0, local_t2p_l1257_e4bec27cc2_1, local_t2p_l1258_ee2b8dadb8_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsStringUnitRange_161234__f04f024947"
    if not _by_value:
        local_t2p_l1256_db7b8302ba_0 = local_t2p_l1256_db7b8302ba_0._value if not local_t2p_l1256_db7b8302ba_0._state else local_t2p_l1256_db7b8302ba_0.get()
        local_t2p_l1257_e4bec27cc2_1 = local_t2p_l1257_e4bec27cc2_1._value if not local_t2p_l1257_e4bec27cc2_1._state else local_t2p_l1257_e4bec27cc2_1.get()
        local_t2p_l1258_ee2b8dadb8_2 = local_t2p_l1258_ee2b8dadb8_2._value if not local_t2p_l1258_ee2b8dadb8_2._state else local_t2p_l1258_ee2b8dadb8_2.get()
    global _linked_fn_t2p_rt_core_ts_jsStringUnitRange_161234__f04f024947, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsStringUnitRange_161234__f04f024947:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsStringUnitRange_161234__f04f024947 = True
    try:
        value_4 = local_t2p_l1256_db7b8302ba_0
        value_5 = local_t2p_l1257_e4bec27cc2_1
        value_6 = local_t2p_l1258_ee2b8dadb8_2
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_4, value_5, value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_argUnits_163799____4650281b43 = False
def fn_t2p_rt_core_ts_argUnits_163799____4650281b43(state, local_t2p_l1279_3218deda96_0, local_t2p_l1280_d765974cf1_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_argUnits_163799____4650281b43"
    if not _by_value:
        local_t2p_l1279_3218deda96_0 = local_t2p_l1279_3218deda96_0._value if not local_t2p_l1279_3218deda96_0._state else local_t2p_l1279_3218deda96_0.get()
        local_t2p_l1280_d765974cf1_1 = local_t2p_l1280_d765974cf1_1._value if not local_t2p_l1280_d765974cf1_1._state else local_t2p_l1280_d765974cf1_1.get()
    global _linked_fn_t2p_rt_core_ts_argUnits_163799____4650281b43, unit_51fda80c043a, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_argUnits_163799____4650281b43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_argUnits_163799____4650281b43 = True
    try:
        value_3 = local_t2p_l1279_3218deda96_0
        value_4 = local_t2p_l1280_d765974cf1_1
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, value_4, True)
        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_5, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736 = False
def fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736(state, local_t2p_l1291_6c83bfb5c3_0, local_t2p_l1292_b7f473c893_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736"
    if not _by_value:
        local_t2p_l1291_6c83bfb5c3_0 = local_t2p_l1291_6c83bfb5c3_0._value if not local_t2p_l1291_6c83bfb5c3_0._state else local_t2p_l1291_6c83bfb5c3_0.get()
        local_t2p_l1292_b7f473c893_1 = local_t2p_l1292_b7f473c893_1._value if not local_t2p_l1292_b7f473c893_1._state else local_t2p_l1292_b7f473c893_1.get()
    global _linked_fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736, unit_7b3fe7ddb961, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736 = True
    try:
        value_3 = local_t2p_l1291_6c83bfb5c3_0
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l1292_b7f473c893_1
            value_6 = value_5 + " must not be a regular expression"
            value_7 = "First argument to String.prototype." + value_6
            value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_7, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520 = False
def fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520(state, local_t2p_l1383_af411e62a2_0, local_t2p_l1384_fdd4fd397e_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520"
    if not _by_value:
        local_t2p_l1383_af411e62a2_0 = local_t2p_l1383_af411e62a2_0._value if not local_t2p_l1383_af411e62a2_0._state else local_t2p_l1383_af411e62a2_0.get()
    global _linked_fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520 = True
    try:
        value_3 = local_t2p_l1383_af411e62a2_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20(state, value_3, "trim", True, True, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b = False
def fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b(state, local_t2p_l1428_22cf8ad1d7_0, local_t2p_l1429_2adeb15a29_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b"
    if not _by_value:
        local_t2p_l1428_22cf8ad1d7_0 = local_t2p_l1428_22cf8ad1d7_0._value if not local_t2p_l1428_22cf8ad1d7_0._state else local_t2p_l1428_22cf8ad1d7_0.get()
        local_t2p_l1429_2adeb15a29_1 = local_t2p_l1429_2adeb15a29_1._value if not local_t2p_l1429_2adeb15a29_1._state else local_t2p_l1429_2adeb15a29_1.get()
    global _linked_fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b = True
    try:
        value_3 = local_t2p_l1428_22cf8ad1d7_0
        value_4 = value_3.tag
        value_5 = value_4 == 0
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l1428_22cf8ad1d7_0
            value_8 = value_7.tag
            value_9 = value_8 == 1
            value_6 = value_9
        if value_6:
            value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "String.prototype.split called on null or undefined", True)
            return value_10
        else:
            pass
        value_11 = local_t2p_l1429_2adeb15a29_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        local_t2p_l1430_1111e09a5c_12 = value_12
        value_14 = local_t2p_l1429_2adeb15a29_1
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
        local_t2p_l1431_9c67c33386_15 = value_15
        value_17 = local_t2p_l1430_1111e09a5c_12
        value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolMethod_125185____93900da000(state, value_17, "split", True)
        local_t2p_l1432_f66f0d12da_18 = value_18
        value_20 = local_t2p_l1432_f66f0d12da_18
        value_21 = value_20.tag
        value_22 = value_21 != 0
        if value_22:
            value_23 = local_t2p_l1432_f66f0d12da_18
            value_24 = local_t2p_l1430_1111e09a5c_12
            value_25 = local_t2p_l1428_22cf8ad1d7_0
            value_26 = _Cell(value_25)
            value_27 = local_t2p_l1431_9c67c33386_15
            value_28 = _Cell(value_27)
            value_29 = _Vector([value_26, value_28], 2)
            local_t2p_l1433_0edc1c16a8_29 = _Cell(value_29)
            value_31 = local_t2p_l1433_0edc1c16a8_29
            value_32 = value_31
            value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_23, value_24, value_32, True)
            return value_33
        else:
            pass
        value_34 = local_t2p_l1428_22cf8ad1d7_0
        value_35 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_34, "split", True)
        local_t2p_l1434_1598aff987_35 = value_35
        value_37 = local_t2p_l1431_9c67c33386_15
        value_38 = value_37.tag
        value_39 = value_38 == 0
        if value_39:
            value_40 = 4294967295.0
        else:
            value_41 = local_t2p_l1431_9c67c33386_15
            value_42 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_41, True)
            value_40 = value_42
        local_t2p_l1435_bc94475ec9_42 = value_40
        value_44 = local_t2p_l1430_1111e09a5c_12
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_44, True)
        value_46 = value_45.encode('utf-16-le')
        def value_47(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_48 = value_47(value_46)
        local_t2p_l1436_130cf73c22_48 = _Cell(value_48)
        value_50 = local_t2p_l1436_130cf73c22_48
        value_51 = value_50
        local_t2p_l1437_9a268fad33_51 = value_51
        value_53 = _Vector([], 0)
        local_t2p_l1438_abc0c0ef06_53 = _Cell(value_53)
        value_55 = local_t2p_l1438_abc0c0ef06_53
        value_56 = value_55
        local_t2p_l1439_1cd52adf1f_56 = value_56
        value_58 = local_t2p_l1435_bc94475ec9_42
        value_59 = value_58 == 0.0
        if value_59:
            value_60 = local_t2p_l1439_1cd52adf1f_56
            value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_60, True)
            return value_61
        else:
            pass
        value_62 = local_t2p_l1430_1111e09a5c_12
        value_63 = value_62.tag
        value_64 = value_63 == 0
        if value_64:
            value_65 = local_t2p_l1439_1cd52adf1f_56
            if value_65 is None:
                raise PortableFault(1, None)
            value_66 = value_65._value if not value_65._state else value_65.get()
            value_67 = local_t2p_l1434_1598aff987_35
            value_68 = value_67
            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
            value_70 = value_66.capacity
            try:
                value_66.cells.append(_Cell(value_69))
                value_71 = len(value_66.cells)
                value_66.capacity = value_70 if value_71 <= value_70 else max(value_71, max(1, value_70 * 2))
                if value_66.capacity != value_70:
                    value_66.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_72 = local_t2p_l1439_1cd52adf1f_56
            value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_72, True)
            return value_73
        else:
            pass
        value_74 = local_t2p_l1434_1598aff987_35
        value_75 = value_74.encode('utf-16-le')
        def value_76(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_77 = value_76(value_75)
        local_t2p_l1440_c582685831_77 = _Cell(value_77)
        value_79 = local_t2p_l1440_c582685831_77
        value_80 = value_79
        local_t2p_l1441_1104785d51_80 = value_80
        value_82 = local_t2p_l1437_9a268fad33_51
        if value_82 is None:
            raise PortableFault(1, None)
        value_83 = value_82._value if not value_82._state else value_82.get()
        value_84 = len(value_83.cells)
        value_85 = int(value_84) & ((1 << 64) - 1)
        value_86 = float(value_85)
        value_87 = value_86 == 0.0
        if value_87:
            value_88 = local_t2p_l1435_bc94475ec9_42
            value_89 = local_t2p_l1441_1104785d51_80
            if value_89 is None:
                raise PortableFault(1, None)
            value_90 = value_89._value if not value_89._state else value_89.get()
            value_91 = len(value_90.cells)
            value_92 = int(value_91) & ((1 << 64) - 1)
            value_93 = float(value_92)
            value_94 = value_88 < value_93
            if value_94:
                value_96 = local_t2p_l1435_bc94475ec9_42
                value_95 = value_96
            else:
                value_97 = local_t2p_l1441_1104785d51_80
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97._value if not value_97._state else value_97.get()
                value_99 = len(value_98.cells)
                value_100 = int(value_99) & ((1 << 64) - 1)
                value_101 = float(value_100)
                value_95 = value_101
            local_t2p_l1442_929abd217e_101 = value_95
            local_t2p_l1443_15e02f24ea_102 = 0.0
            while True:
                value_104 = local_t2p_l1443_15e02f24ea_102
                value_105 = local_t2p_l1442_929abd217e_101
                value_106 = value_104 < value_105
                value_107 = value_106
                if not value_107:
                    break
                try:
                    value_108 = local_t2p_l1439_1cd52adf1f_56
                    if value_108 is None:
                        raise PortableFault(1, None)
                    value_109 = value_108._value if not value_108._state else value_108.get()
                    value_110 = local_t2p_l1441_1104785d51_80
                    value_111 = local_t2p_l1443_15e02f24ea_102
                    value_112 = local_t2p_l1443_15e02f24ea_102
                    value_113 = value_112 + 1.0
                    value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_110, value_111, value_113, True)
                    value_115 = value_109.capacity
                    try:
                        value_109.cells.append(_Cell(value_114))
                        value_116 = len(value_109.cells)
                        value_109.capacity = value_115 if value_116 <= value_115 else max(value_116, max(1, value_115 * 2))
                        if value_109.capacity != value_115:
                            value_109.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_117 = local_t2p_l1443_15e02f24ea_102
                    value_118 = value_117 + 1.0
                    local_t2p_l1443_15e02f24ea_102 = value_118
                except _Continue:
                    continue
                except _Break:
                    break
            value_119 = local_t2p_l1439_1cd52adf1f_56
            value_120 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_119, True)
            return value_120
        else:
            pass
        value_121 = local_t2p_l1441_1104785d51_80
        if value_121 is None:
            raise PortableFault(1, None)
        value_122 = value_121._value if not value_121._state else value_121.get()
        value_123 = len(value_122.cells)
        value_124 = int(value_123) & ((1 << 64) - 1)
        value_125 = float(value_124)
        value_126 = value_125 == 0.0
        if value_126:
            value_127 = local_t2p_l1439_1cd52adf1f_56
            if value_127 is None:
                raise PortableFault(1, None)
            value_128 = value_127._value if not value_127._state else value_127.get()
            value_129 = local_t2p_l1434_1598aff987_35
            value_130 = value_129
            value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
            value_132 = value_128.capacity
            try:
                value_128.cells.append(_Cell(value_131))
                value_133 = len(value_128.cells)
                value_128.capacity = value_132 if value_133 <= value_132 else max(value_133, max(1, value_132 * 2))
                if value_128.capacity != value_132:
                    value_128.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_134 = local_t2p_l1439_1cd52adf1f_56
            value_135 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_134, True)
            return value_135
        else:
            pass
        local_t2p_l1444_54e75e0d24_135 = 0.0
        value_137 = local_t2p_l1441_1104785d51_80
        value_138 = local_t2p_l1437_9a268fad33_51
        value_139 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1(state, value_137, value_138, 0.0, True)
        local_t2p_l1445_e3624a5e63_139 = value_139
        while True:
            value_141 = local_t2p_l1445_e3624a5e63_139
            value_142 = value_141 >= 0.0
            value_143 = value_142
            if not value_143:
                break
            try:
                value_144 = local_t2p_l1439_1cd52adf1f_56
                if value_144 is None:
                    raise PortableFault(1, None)
                value_145 = value_144._value if not value_144._state else value_144.get()
                value_146 = local_t2p_l1441_1104785d51_80
                value_147 = local_t2p_l1444_54e75e0d24_135
                value_148 = local_t2p_l1445_e3624a5e63_139
                value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_146, value_147, value_148, True)
                value_150 = value_145.capacity
                try:
                    value_145.cells.append(_Cell(value_149))
                    value_151 = len(value_145.cells)
                    value_145.capacity = value_150 if value_151 <= value_150 else max(value_151, max(1, value_150 * 2))
                    if value_145.capacity != value_150:
                        value_145.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_152 = local_t2p_l1439_1cd52adf1f_56
                if value_152 is None:
                    raise PortableFault(1, None)
                value_153 = value_152._value if not value_152._state else value_152.get()
                value_154 = len(value_153.cells)
                value_155 = int(value_154) & ((1 << 64) - 1)
                value_156 = float(value_155)
                value_157 = local_t2p_l1435_bc94475ec9_42
                value_158 = value_156 == value_157
                if value_158:
                    value_159 = local_t2p_l1439_1cd52adf1f_56
                    value_160 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_159, True)
                    return value_160
                else:
                    pass
                value_161 = local_t2p_l1445_e3624a5e63_139
                value_162 = local_t2p_l1437_9a268fad33_51
                if value_162 is None:
                    raise PortableFault(1, None)
                value_163 = value_162._value if not value_162._state else value_162.get()
                value_164 = len(value_163.cells)
                value_165 = int(value_164) & ((1 << 64) - 1)
                value_166 = float(value_165)
                value_167 = value_161 + value_166
                local_t2p_l1444_54e75e0d24_135 = value_167
                value_168 = local_t2p_l1441_1104785d51_80
                value_169 = local_t2p_l1437_9a268fad33_51
                value_170 = local_t2p_l1444_54e75e0d24_135
                value_171 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1(state, value_168, value_169, value_170, True)
                local_t2p_l1445_e3624a5e63_139 = value_171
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
        value_172 = local_t2p_l1439_1cd52adf1f_56
        if value_172 is None:
            raise PortableFault(1, None)
        value_173 = value_172._value if not value_172._state else value_172.get()
        value_174 = local_t2p_l1441_1104785d51_80
        value_175 = local_t2p_l1444_54e75e0d24_135
        value_176 = local_t2p_l1441_1104785d51_80
        if value_176 is None:
            raise PortableFault(1, None)
        value_177 = value_176._value if not value_176._state else value_176.get()
        value_178 = len(value_177.cells)
        value_179 = int(value_178) & ((1 << 64) - 1)
        value_180 = float(value_179)
        value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_174, value_175, value_180, True)
        value_182 = value_173.capacity
        try:
            value_173.cells.append(_Cell(value_181))
            value_183 = len(value_173.cells)
            value_173.capacity = value_182 if value_183 <= value_182 else max(value_183, max(1, value_182 * 2))
            if value_173.capacity != value_182:
                value_173.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_184 = local_t2p_l1439_1cd52adf1f_56
        value_185 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_184, True)
        return value_185
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_caseRangeContains_190053__45911be943(state, local_t2p_l1590_bf43ab69f7_0, local_t2p_l1591_6a01b3a610_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_caseRangeContains_190053__45911be943"
    if not _by_value:
        local_t2p_l1590_bf43ab69f7_0 = local_t2p_l1590_bf43ab69f7_0._value if not local_t2p_l1590_bf43ab69f7_0._state else local_t2p_l1590_bf43ab69f7_0.get()
        local_t2p_l1591_6a01b3a610_1 = local_t2p_l1591_6a01b3a610_1._value if not local_t2p_l1591_6a01b3a610_1._state else local_t2p_l1591_6a01b3a610_1.get()
    try:
        local_t2p_l1592_e56ce52d78_2 = 0.0
        value_4 = local_t2p_l1590_bf43ab69f7_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        if 2.0 == 0.0:
            value_9 = float('nan') if value_8 == 0.0 or math.isnan(value_8) else math.copysign(float('inf'), value_8 * math.copysign(1.0, 2.0))
        else:
            value_9 = value_8 / 2.0
        local_t2p_l1593_28a1848bf9_9 = value_9
        while True:
            value_11 = local_t2p_l1592_e56ce52d78_2
            value_12 = local_t2p_l1593_28a1848bf9_9
            value_13 = value_11 < value_12
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l1592_e56ce52d78_2
                value_16 = local_t2p_l1593_28a1848bf9_9
                value_17 = local_t2p_l1592_e56ce52d78_2
                value_18 = value_16 - value_17
                value_19 = local_t2p_l1593_28a1848bf9_9
                value_20 = local_t2p_l1592_e56ce52d78_2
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
                local_t2p_l1594_3dcc330c67_25 = value_25
                value_27 = local_t2p_l1591_6a01b3a610_1
                value_28 = local_t2p_l1590_bf43ab69f7_0
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = local_t2p_l1594_3dcc330c67_25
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
                value_34 = value_29.cells[value_33]
                value_34 = value_34._value if not value_34._state else value_34.get()
                value_35 = value_27 < value_34
                if value_35:
                    value_36 = local_t2p_l1594_3dcc330c67_25
                    local_t2p_l1593_28a1848bf9_9 = value_36
                else:
                    value_37 = local_t2p_l1591_6a01b3a610_1
                    value_38 = local_t2p_l1590_bf43ab69f7_0
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = local_t2p_l1594_3dcc330c67_25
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
                    value_45 = value_39.cells[value_44]
                    value_45 = value_45._value if not value_45._state else value_45.get()
                    value_46 = value_37 > value_45
                    if value_46:
                        value_47 = local_t2p_l1594_3dcc330c67_25
                        value_48 = value_47 + 1.0
                        local_t2p_l1592_e56ce52d78_2 = value_48
                    else:
                        return True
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
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__6b21a71590 = False
def fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__6b21a71590(state, local_t2p_l1619_815cffc3c1_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__6b21a71590"
    if not _by_value:
        local_t2p_l1619_815cffc3c1_0 = local_t2p_l1619_815cffc3c1_0._value if not local_t2p_l1619_815cffc3c1_0._state else local_t2p_l1619_815cffc3c1_0.get()
    global _linked_fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__6b21a71590, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__6b21a71590:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__6b21a71590 = True
    try:
        value_2 = local_t2p_l1619_815cffc3c1_0
        value_3 = _Vector([], 0)
        local_t2p_l1620_77574b5ffb_3 = _Cell(value_3)
        value_5 = local_t2p_l1620_77574b5ffb_3
        value_6 = value_5
        value_7 = _Cell(value_6)
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_stringToLowerCase_191893__85597c953b(state, value_2, value_7, True)
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c = False
def fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c(state, local_t2p_l1657_176301b59b_0, local_t2p_l1658_8720df9d88_1, local_t2p_l1659_bbf23fe095_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c"
    if not _by_value:
        local_t2p_l1657_176301b59b_0 = local_t2p_l1657_176301b59b_0._value if not local_t2p_l1657_176301b59b_0._state else local_t2p_l1657_176301b59b_0.get()
        local_t2p_l1658_8720df9d88_1 = local_t2p_l1658_8720df9d88_1._value if not local_t2p_l1658_8720df9d88_1._state else local_t2p_l1658_8720df9d88_1.get()
        local_t2p_l1659_bbf23fe095_2 = local_t2p_l1659_bbf23fe095_2._value if not local_t2p_l1659_bbf23fe095_2._state else local_t2p_l1659_bbf23fe095_2.get()
    global _linked_fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c = True
    try:
        value_4 = local_t2p_l1657_176301b59b_0
        value_5 = value_4.tag
        value_6 = value_5 == 0
        if value_6:
            value_7 = local_t2p_l1659_bbf23fe095_2
            return value_7
        else:
            pass
        value_8 = local_t2p_l1657_176301b59b_0
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_8, True)
        local_t2p_l1660_fd26f1426b_9 = value_9
        value_11 = local_t2p_l1660_fd26f1426b_9
        value_12 = value_11 < 0.0
        if value_12:
            value_13 = local_t2p_l1658_8720df9d88_1
            value_14 = local_t2p_l1660_fd26f1426b_9
            value_15 = value_13 + value_14
            local_t2p_l1661_52dbb4c987_15 = value_15
            value_17 = local_t2p_l1661_52dbb4c987_15
            value_18 = value_17 < 0.0
            if value_18:
                value_19 = 0.0
            else:
                value_20 = local_t2p_l1661_52dbb4c987_15
                value_19 = value_20
            return value_19
        else:
            pass
        value_21 = local_t2p_l1660_fd26f1426b_9
        value_22 = local_t2p_l1658_8720df9d88_1
        value_23 = value_21 > value_22
        if value_23:
            value_25 = local_t2p_l1658_8720df9d88_1
            value_24 = value_25
        else:
            value_26 = local_t2p_l1660_fd26f1426b_9
            value_24 = value_26
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b = False
def fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b(state, local_t2p_l1773_d2f56b3abe_0, local_t2p_l1774_3bfeff7585_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b"
    if not _by_value:
        local_t2p_l1773_d2f56b3abe_0 = local_t2p_l1773_d2f56b3abe_0._value if not local_t2p_l1773_d2f56b3abe_0._state else local_t2p_l1773_d2f56b3abe_0.get()
        local_t2p_l1774_3bfeff7585_1 = local_t2p_l1774_3bfeff7585_1._value if not local_t2p_l1774_3bfeff7585_1._state else local_t2p_l1774_3bfeff7585_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b = True
    try:
        value_3 = local_t2p_l1773_d2f56b3abe_0
        value_4 = fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1775_97ccce7152_4 = value_4
        value_6 = local_t2p_l1774_3bfeff7585_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l1776_f2ca7f733e_7 = value_7
        value_9 = local_t2p_l1776_f2ca7f733e_7
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_9, True)
        value_11 = local_t2p_l1774_3bfeff7585_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        local_t2p_l1777_47f7a2cd25_12 = value_12
        local_t2p_l1778_85a84d4ab1_13 = 0.0
        while True:
            value_15 = local_t2p_l1778_85a84d4ab1_13
            value_16 = local_t2p_l1775_97ccce7152_4
            value_17 = value_15 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l1773_d2f56b3abe_0
                value_20 = local_t2p_l1778_85a84d4ab1_13
                local_t2p_l1779_f7c40e9cf6_20 = value_20
                value_22 = local_t2p_l1779_f7c40e9cf6_20
                value_23 = value_22 == 0.0
                if value_23:
                    value_24 = "0"
                else:
                    value_25 = local_t2p_l1779_f7c40e9cf6_20
                    value_26 = _t2p_float_text(value_25, 64, "Decimal")
                    value_24 = value_26
                value_27 = value_24
                value_28 = "" + value_27
                value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_19, value_28, True)
                if value_29:
                    value_30 = local_t2p_l1776_f2ca7f733e_7
                    value_31 = local_t2p_l1777_47f7a2cd25_12
                    value_32 = local_t2p_l1773_d2f56b3abe_0
                    value_33 = local_t2p_l1778_85a84d4ab1_13
                    value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_32, value_33, True)
                    value_35 = _Cell(value_34)
                    value_36 = local_t2p_l1778_85a84d4ab1_13
                    value_37 = value_36
                    value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_37,))
                    value_39 = _Cell(value_38)
                    value_40 = local_t2p_l1773_d2f56b3abe_0
                    value_41 = _Cell(value_40)
                    value_42 = _Vector([value_35, value_39, value_41], 3)
                    local_t2p_l1780_ea4bdc3f08_42 = _Cell(value_42)
                    value_44 = local_t2p_l1780_ea4bdc3f08_42
                    value_45 = value_44
                    value_46 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_30, value_31, value_45, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_47 = local_t2p_l1778_85a84d4ab1_13
                value_48 = value_47 + 1.0
                local_t2p_l1778_85a84d4ab1_13 = value_48
            except _Continue:
                continue
            except _Break:
                break
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_49
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_sortSlice_217714____e81eb4a01d(state, local_t2p_l1961_2b72974e14_0, local_t2p_l1962_a090753d35_1, local_t2p_l1963_76f0b6ca26_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_sortSlice_217714____e81eb4a01d"
    if not _by_value:
        local_t2p_l1961_2b72974e14_0 = local_t2p_l1961_2b72974e14_0._value if not local_t2p_l1961_2b72974e14_0._state else local_t2p_l1961_2b72974e14_0.get()
        local_t2p_l1962_a090753d35_1 = local_t2p_l1962_a090753d35_1._value if not local_t2p_l1962_a090753d35_1._state else local_t2p_l1962_a090753d35_1.get()
        local_t2p_l1963_76f0b6ca26_2 = local_t2p_l1963_76f0b6ca26_2._value if not local_t2p_l1963_76f0b6ca26_2._state else local_t2p_l1963_76f0b6ca26_2.get()
    try:
        value_4 = _Vector([], 0)
        local_t2p_l1964_7d83f17a53_4 = _Cell(value_4)
        value_6 = local_t2p_l1964_7d83f17a53_4
        value_7 = value_6
        local_t2p_l1965_cec1d26e1f_7 = value_7
        local_t2p_l1966_03eb18d02c_8 = 0.0
        while True:
            value_10 = local_t2p_l1966_03eb18d02c_8
            value_11 = local_t2p_l1963_76f0b6ca26_2
            value_12 = value_10 < value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l1965_cec1d26e1f_7
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = local_t2p_l1961_2b72974e14_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l1962_a090753d35_1
                value_19 = local_t2p_l1966_03eb18d02c_8
                value_20 = value_18 + value_19
                value_21 = value_20
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                if value_22 < 0 or value_22 >= len(value_17.cells):
                    raise PortableFault(1, None)
                value_23 = value_17.cells[value_22]
                value_23 = value_23._value if not value_23._state else value_23.get()
                value_24 = value_15.capacity
                try:
                    value_15.cells.append(_Cell(value_23))
                    value_25 = len(value_15.cells)
                    value_15.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
                    if value_15.capacity != value_24:
                        value_15.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_26 = local_t2p_l1966_03eb18d02c_8
                value_27 = value_26 + 1.0
                local_t2p_l1966_03eb18d02c_8 = value_27
            except _Continue:
                continue
            except _Break:
                break
        value_28 = local_t2p_l1965_cec1d26e1f_7
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55 = False
def fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55(state, local_t2p_l2147_f4b405b5bc_0, local_t2p_l2148_b0c31e9121_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55"
    if not _by_value:
        local_t2p_l2147_f4b405b5bc_0 = local_t2p_l2147_f4b405b5bc_0._value if not local_t2p_l2147_f4b405b5bc_0._state else local_t2p_l2147_f4b405b5bc_0.get()
        local_t2p_l2148_b0c31e9121_1 = local_t2p_l2148_b0c31e9121_1._value if not local_t2p_l2148_b0c31e9121_1._state else local_t2p_l2148_b0c31e9121_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55 = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l2149_7e8e6a5ec7_3 = _Cell(value_3)
        value_5 = local_t2p_l2149_7e8e6a5ec7_3
        value_6 = value_5
        local_t2p_l2150_67249b4711_6 = value_6
        value_8 = local_t2p_l2147_f4b405b5bc_0
        value_9 = value_8.tag
        value_10 = value_9 != 7
        if value_10:
            value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "CreateListFromArrayLike called on non-object", True)
            value_12 = local_t2p_l2150_67249b4711_6
            return value_12
        else:
            pass
        value_13 = local_t2p_l2147_f4b405b5bc_0
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "length", True)
        value_15 = fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_14, True)
        local_t2p_l2151_c22b369a8e_15 = value_15
        local_t2p_l2152_c7ee8a98fe_16 = 0.0
        value_18 = local_t2p_l2151_c22b369a8e_15
        value_19 = value_18 > 0.0
        if value_19:
            value_20 = local_t2p_l2151_c22b369a8e_15
            value_21 = local_t2p_l2151_c22b369a8e_15
            if 1.0 == 0.0:
                value_22 = float('nan')
            else:
                try:
                    value_22 = math.fmod(value_21, 1.0)
                except ValueError:
                    value_22 = float('nan')
            value_23 = value_20 - value_22
            local_t2p_l2152_c7ee8a98fe_16 = value_23
        else:
            pass
        value_24 = local_t2p_l2151_c22b369a8e_15
        if 0.0 == 0.0:
            value_25 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
        else:
            value_25 = 1.0 / 0.0
        value_26 = value_24 == value_25
        value_27 = value_26
        if not value_26:
            value_28 = local_t2p_l2152_c7ee8a98fe_16
            value_29 = value_28 > 65536.0
            value_27 = value_29
        if value_27:
            value_30 = local_t2p_l2148_b0c31e9121_1
            value_31 = value_30 + " argument list exceeds the admitted 65536-element resource bound"
            value_32 = "t2p: " + value_31
            value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_32, True)
            value_34 = local_t2p_l2150_67249b4711_6
            return value_34
        else:
            pass
        local_t2p_l2153_4c8d611b52_34 = 0.0
        while True:
            value_36 = local_t2p_l2153_4c8d611b52_34
            value_37 = local_t2p_l2152_c7ee8a98fe_16
            value_38 = value_36 < value_37
            value_39 = value_38
            if not value_39:
                break
            try:
                value_40 = local_t2p_l2150_67249b4711_6
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = local_t2p_l2147_f4b405b5bc_0
                value_43 = local_t2p_l2153_4c8d611b52_34
                local_t2p_l2154_e34bf3a406_43 = value_43
                value_45 = local_t2p_l2154_e34bf3a406_43
                value_46 = value_45 == 0.0
                if value_46:
                    value_47 = "0"
                else:
                    value_48 = local_t2p_l2154_e34bf3a406_43
                    value_49 = _t2p_float_text(value_48, 64, "Decimal")
                    value_47 = value_49
                value_50 = value_47
                value_51 = value_50 + ""
                value_52 = "" + value_51
                value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, value_52, True)
                value_54 = value_41.capacity
                try:
                    value_41.cells.append(_Cell(value_53))
                    value_55 = len(value_41.cells)
                    value_41.capacity = value_54 if value_55 <= value_54 else max(value_55, max(1, value_54 * 2))
                    if value_41.capacity != value_54:
                        value_41.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_56 = local_t2p_l2153_4c8d611b52_34
                value_57 = value_56 + 1.0
                local_t2p_l2153_4c8d611b52_34 = value_57
            except _Continue:
                continue
            except _Break:
                break
        value_58 = local_t2p_l2150_67249b4711_6
        return value_58
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setWithReceiver_242575____96695f781e = False
def fn_t2p_rt_core_ts_setWithReceiver_242575____96695f781e(state, local_t2p_l2193_ac1846a32d_0, local_t2p_l2194_af407fae4f_1, local_t2p_l2195_c3c4fc91dd_2, local_t2p_l2196_3c6419624f_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_setWithReceiver_242575____96695f781e"
    if not _by_value:
        local_t2p_l2193_ac1846a32d_0 = local_t2p_l2193_ac1846a32d_0._value if not local_t2p_l2193_ac1846a32d_0._state else local_t2p_l2193_ac1846a32d_0.get()
        local_t2p_l2194_af407fae4f_1 = local_t2p_l2194_af407fae4f_1._value if not local_t2p_l2194_af407fae4f_1._state else local_t2p_l2194_af407fae4f_1.get()
        local_t2p_l2195_c3c4fc91dd_2 = local_t2p_l2195_c3c4fc91dd_2._value if not local_t2p_l2195_c3c4fc91dd_2._state else local_t2p_l2195_c3c4fc91dd_2.get()
        local_t2p_l2196_3c6419624f_3 = local_t2p_l2196_3c6419624f_3._value if not local_t2p_l2196_3c6419624f_3._state else local_t2p_l2196_3c6419624f_3.get()
    global _linked_fn_t2p_rt_core_ts_setWithReceiver_242575____96695f781e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_setWithReceiver_242575____96695f781e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_setWithReceiver_242575____96695f781e = True
    try:
        value_5 = local_t2p_l2193_ac1846a32d_0
        value_6 = local_t2p_l2194_af407fae4f_1
        value_7 = local_t2p_l2195_c3c4fc91dd_2
        value_8 = local_t2p_l2196_3c6419624f_3
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874(state, value_5, value_6, value_7, value_8, False, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9 = False
def fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9(state, local_t2p_l2325_789cbcde28_0, local_t2p_l2326_9b686c294e_1, local_t2p_l2327_98267f3242_2, local_t2p_l2328_da0195a850_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9"
    if not _by_value:
        local_t2p_l2325_789cbcde28_0 = local_t2p_l2325_789cbcde28_0._value if not local_t2p_l2325_789cbcde28_0._state else local_t2p_l2325_789cbcde28_0.get()
        local_t2p_l2326_9b686c294e_1 = local_t2p_l2326_9b686c294e_1._value if not local_t2p_l2326_9b686c294e_1._state else local_t2p_l2326_9b686c294e_1.get()
        local_t2p_l2327_98267f3242_2 = local_t2p_l2327_98267f3242_2._value if not local_t2p_l2327_98267f3242_2._state else local_t2p_l2327_98267f3242_2.get()
        local_t2p_l2328_da0195a850_3 = local_t2p_l2328_da0195a850_3._value if not local_t2p_l2328_da0195a850_3._state else local_t2p_l2328_da0195a850_3.get()
    global _linked_fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9 = True
    try:
        value_5 = local_t2p_l2325_789cbcde28_0
        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_5, "defineProperty", True)
        local_t2p_l2329_8e6d2ee034_6 = value_6
        value_8 = local_t2p_l2329_8e6d2ee034_6
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        local_t2p_l2330_255b5c6196_10 = value_10
        value_12 = local_t2p_l2329_8e6d2ee034_6
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
        local_t2p_l2331_76127f7e43_14 = value_14
        value_16 = local_t2p_l2331_76127f7e43_14
        value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_16, "defineProperty", True)
        local_t2p_l2332_e339670bfa_17 = value_17
        value_19 = local_t2p_l2332_e339670bfa_17
        value_20 = value_19.tag
        value_21 = value_20 == 0
        if value_21:
            value_22 = local_t2p_l2328_da0195a850_3
            value_23 = not (value_22)
            if value_23:
                value_24 = local_t2p_l2330_255b5c6196_10
                value_25 = local_t2p_l2326_9b686c294e_1
                value_26 = local_t2p_l2327_98267f3242_2
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911(state, value_24, value_25, value_26, True)
                return value_27
            else:
                pass
            value_28 = local_t2p_l2330_255b5c6196_10
            value_29 = local_t2p_l2326_9b686c294e_1
            value_30 = local_t2p_l2327_98267f3242_2
            value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b(state, value_28, value_29, value_30, True)
            return True
        else:
            pass
        value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2333_92c1e304d8_32 = value_32
        value_34 = [_Cell(item) for item in ("value", "writable", "get", "set", "enumerable", "configurable",)]
        value_35 = _Vector(value_34, 6)
        local_t2p_l2334_7c5c646add_35 = _Cell(value_35)
        value_37 = local_t2p_l2334_7c5c646add_35
        value_38 = value_37
        local_t2p_l2335_208d976d6f_38 = value_38
        local_t2p_l2336_749f3353a0_39 = 0.0
        while True:
            value_41 = local_t2p_l2336_749f3353a0_39
            value_42 = local_t2p_l2335_208d976d6f_38
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = len(value_43.cells)
            value_45 = int(value_44) & ((1 << 64) - 1)
            value_46 = float(value_45)
            value_47 = value_41 < value_46
            value_48 = value_47
            if not value_48:
                break
            try:
                value_49 = local_t2p_l2335_208d976d6f_38
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = local_t2p_l2336_749f3353a0_39
                value_52 = value_51
                if math.isnan(value_52):
                    value_52 = 0
                elif math.isinf(value_52):
                    value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                else:
                    value_52 = int(value_52)
                value_53 = int(value_52) & ((1 << 64) - 1)
                if value_53 < 0 or value_53 >= len(value_50.cells):
                    raise PortableFault(1, None)
                value_54 = value_50.cells[value_53]
                value_54 = value_54._value if not value_54._state else value_54.get()
                local_t2p_l2337_9ad04fbb3f_54 = value_54
                value_56 = local_t2p_l2327_98267f3242_2
                value_57 = local_t2p_l2337_9ad04fbb3f_54
                value_58 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_56, value_57, True)
                if value_58:
                    value_59 = local_t2p_l2333_92c1e304d8_32
                    value_60 = local_t2p_l2337_9ad04fbb3f_54
                    value_61 = local_t2p_l2327_98267f3242_2
                    value_62 = local_t2p_l2337_9ad04fbb3f_54
                    value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, value_62, True)
                    value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_59, value_60, value_63, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_65 = local_t2p_l2336_749f3353a0_39
                value_66 = value_65 + 1.0
                local_t2p_l2336_749f3353a0_39 = value_66
            except _Continue:
                continue
            except _Break:
                break
        value_67 = local_t2p_l2326_9b686c294e_1
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_67, True)
        value_69 = "'" + value_68
        value_70 = value_69 + "'"
        local_t2p_l2338_8fc45c7d22_70 = value_70
        local_t2p_l2339_171167be62_71 = "'defineProperty' on proxy: trap returned "
        value_73 = local_t2p_l2332_e339670bfa_17
        value_74 = local_t2p_l2331_76127f7e43_14
        value_75 = local_t2p_l2330_255b5c6196_10
        value_76 = _Cell(value_75)
        value_77 = local_t2p_l2326_9b686c294e_1
        value_78 = _Cell(value_77)
        value_79 = local_t2p_l2333_92c1e304d8_32
        value_80 = _Cell(value_79)
        value_81 = _Vector([value_76, value_78, value_80], 3)
        local_t2p_l2340_8fa05b7b78_81 = _Cell(value_81)
        value_83 = local_t2p_l2340_8fa05b7b78_81
        value_84 = value_83
        value_85 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_73, value_74, value_84, True)
        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_85, True)
        value_87 = not (value_86)
        if value_87:
            value_88 = local_t2p_l2328_da0195a850_3
            if value_88:
                value_89 = local_t2p_l2339_171167be62_71
                value_90 = value_89 + "falsish for property "
                value_91 = local_t2p_l2338_8fc45c7d22_70
                value_92 = value_90 + value_91
                value_93 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_92, True)
            else:
                pass
            return False
        else:
            pass
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_95 = _Cell(value_94)
        value_96 = local_t2p_l2330_255b5c6196_10
        value_97 = _Cell(value_96)
        value_98 = local_t2p_l2326_9b686c294e_1
        value_99 = _Cell(value_98)
        value_100 = _Vector([value_97, value_99], 2)
        local_t2p_l2341_083491e715_100 = _Cell(value_100)
        value_102 = local_t2p_l2341_083491e715_100
        value_103 = value_102
        value_104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_95, value_103, True)
        local_t2p_l2342_2f737e7ace_104 = value_104
        value_106 = local_t2p_l2330_255b5c6196_10
        value_107 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_106, True)
        local_t2p_l2343_dd5209a7e6_107 = value_107
        value_109 = local_t2p_l2327_98267f3242_2
        value_110 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_109, "configurable", True)
        value_111 = value_110
        if value_110:
            value_112 = local_t2p_l2327_98267f3242_2
            value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_112, "configurable", True)
            value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_113, True)
            value_115 = not (value_114)
            value_111 = value_115
        local_t2p_l2344_70d877a1d5_115 = value_111
        value_117 = local_t2p_l2342_2f737e7ace_104
        value_118 = value_117.tag
        value_119 = value_118 == 0
        value_120 = value_119
        if value_119:
            value_121 = local_t2p_l2343_dd5209a7e6_107
            value_122 = not (value_121)
            value_120 = value_122
        if value_120:
            value_123 = local_t2p_l2339_171167be62_71
            value_124 = value_123 + "truish for adding property "
            value_125 = local_t2p_l2338_8fc45c7d22_70
            value_126 = value_124 + value_125
            value_127 = value_126 + "  to the non-extensible proxy target"
            value_128 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_127, True)
        else:
            pass
        value_129 = local_t2p_l2342_2f737e7ace_104
        value_130 = value_129.tag
        value_131 = value_130 != 0
        value_132 = value_131
        if value_131:
            value_133 = local_t2p_l2342_2f737e7ace_104
            value_134 = local_t2p_l2327_98267f3242_2
            value_135 = local_t2p_l2343_dd5209a7e6_107
            value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4(state, value_133, value_134, value_135, True)
            value_137 = not (value_136)
            value_132 = value_137
        if value_132:
            value_138 = local_t2p_l2339_171167be62_71
            value_139 = value_138 + "truish for adding property "
            value_140 = local_t2p_l2338_8fc45c7d22_70
            value_141 = value_139 + value_140
            value_142 = value_141 + "  that is incompatible with the existing property in the proxy target"
            value_143 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_142, True)
        else:
            pass
        value_144 = local_t2p_l2344_70d877a1d5_115
        value_145 = value_144
        if value_144:
            value_146 = local_t2p_l2342_2f737e7ace_104
            value_147 = value_146.tag
            value_148 = value_147 == 0
            value_149 = value_148
            if not value_148:
                value_150 = local_t2p_l2342_2f737e7ace_104
                value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_150, "configurable", True)
                value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_151, True)
                value_149 = value_152
            value_145 = value_149
        if value_145:
            value_153 = local_t2p_l2339_171167be62_71
            value_154 = value_153 + "truish for defining non-configurable property "
            value_155 = local_t2p_l2338_8fc45c7d22_70
            value_156 = value_154 + value_155
            value_157 = value_156 + " which is either non-existent or configurable in the proxy target"
            value_158 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_157, True)
        else:
            pass
        value_159 = local_t2p_l2342_2f737e7ace_104
        value_160 = value_159.tag
        value_161 = value_160 != 0
        value_162 = value_161
        if value_161:
            value_163 = local_t2p_l2342_2f737e7ace_104
            value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_163, "configurable", True)
            value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_164, True)
            value_166 = not (value_165)
            value_162 = value_166
        value_167 = value_162
        if value_162:
            value_168 = local_t2p_l2342_2f737e7ace_104
            value_169 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_168, "writable", True)
            value_167 = value_169
        value_170 = value_167
        if value_167:
            value_171 = local_t2p_l2342_2f737e7ace_104
            value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_171, "writable", True)
            value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_172, True)
            value_170 = value_173
        value_174 = value_170
        if value_170:
            value_175 = local_t2p_l2327_98267f3242_2
            value_176 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_175, "writable", True)
            value_174 = value_176
        value_177 = value_174
        if value_174:
            value_178 = local_t2p_l2327_98267f3242_2
            value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_178, "writable", True)
            value_180 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_179, True)
            value_181 = not (value_180)
            value_177 = value_181
        if value_177:
            value_182 = local_t2p_l2339_171167be62_71
            value_183 = value_182 + "truish for defining non-configurable property "
            value_184 = local_t2p_l2338_8fc45c7d22_70
            value_185 = value_183 + value_184
            value_186 = value_185 + " which cannot be non-writable, unless there exists a corresponding non-configurable, non-writable own property of the target object."
            value_187 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_186, True)
        else:
            pass
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_271689____19175f5f1c = False
def fn_t2p_rt_core_ts_t2p_top_271689____19175f5f1c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271689____19175f5f1c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271689____19175f5f1c, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271689____19175f5f1c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_top_271689____19175f5f1c = True
    try:
        value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = ""
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2,))
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "name", value_3, False, False, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_271868____4774544b2d = False
def fn_t2p_rt_core_ts_t2p_top_271868____4774544b2d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271868____4774544b2d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271868____4774544b2d, unit_232313f05355, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271868____4774544b2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271868____4774544b2d = True
    try:
        value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_8bbb157562b1.fn_t2p_rt_core_ts_functionCall_233380____163220df3b(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_functionCall_233380____163220df3b, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_functionCall_233380____163220df3b), (state, ))
        value_3 = value_2()
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "call", 1.0, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "call", value_4, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272417____d27955e067 = False
def fn_t2p_rt_core_ts_t2p_top_272417____d27955e067(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272417____d27955e067"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272417____d27955e067, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272417____d27955e067:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272417____d27955e067 = True
    try:
        value_1 = None
        try:
            value_3 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_8f5497e958
            value_3 = value_3._value if not value_3._state else value_3.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3._value if not value_3._state else value_3.get()
            value_2 = value_4
        except PortableFault as value_5:
            value_1 = value_5
            value_2 = None
        if value_1 is not None:
            raise value_1
        value_2._cell(8).value = "AsyncFunction"
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272796____c9ec7be7e6 = False
def fn_t2p_rt_core_ts_t2p_top_272796____c9ec7be7e6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272796____c9ec7be7e6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272796____c9ec7be7e6, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272796____c9ec7be7e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_272796____c9ec7be7e6 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "join", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272839____1098666691 = False
def fn_t2p_rt_core_ts_t2p_top_272839____1098666691(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272839____1098666691"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272839____1098666691, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272839____1098666691:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272839____1098666691 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayToString_198961____d45307805f(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayToString_198961____d45307805f, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayToString_198961____d45307805f), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "toString", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2 = False
def fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, local_t2p_l2538_280bc3d4f9_0, local_t2p_l2539_daa7cef0fa_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2"
    if not _by_value:
        local_t2p_l2538_280bc3d4f9_0 = local_t2p_l2538_280bc3d4f9_0._value if not local_t2p_l2538_280bc3d4f9_0._state else local_t2p_l2538_280bc3d4f9_0.get()
        local_t2p_l2539_daa7cef0fa_1 = local_t2p_l2539_daa7cef0fa_1._value if not local_t2p_l2539_daa7cef0fa_1._state else local_t2p_l2539_daa7cef0fa_1.get()
    global _linked_fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2 = True
    try:
        value_3 = local_t2p_l2539_daa7cef0fa_1
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_3, True)
        local_t2p_l2540_b2f77fab54_4 = value_4
        value_6 = local_t2p_l2540_b2f77fab54_4
        value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_6, 0.0, True)
        local_t2p_l2541_83c3150047_7 = value_7
        while True:
            value_9 = local_t2p_l2541_83c3150047_7
            value_10 = value_9 >= 0.0
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l2538_280bc3d4f9_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = local_t2p_l2540_b2f77fab54_4
                value_15 = local_t2p_l2541_83c3150047_7
                value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_14, value_15, True)
                value_17 = value_13.capacity
                try:
                    value_13.cells.append(_Cell(value_16))
                    value_18 = len(value_13.cells)
                    value_13.capacity = value_17 if value_18 <= value_17 else max(value_18, max(1, value_17 * 2))
                    if value_13.capacity != value_17:
                        value_13.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_19 = local_t2p_l2540_b2f77fab54_4
                value_20 = local_t2p_l2541_83c3150047_7
                value_21 = value_20 + 1.0
                value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_19, value_21, True)
                local_t2p_l2541_83c3150047_7 = value_22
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

_linked_fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd = False
def fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd(state, local_t2p_l2553_eb9a87f8f5_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd"
    if not _by_value:
        local_t2p_l2553_eb9a87f8f5_0 = local_t2p_l2553_eb9a87f8f5_0._value if not local_t2p_l2553_eb9a87f8f5_0._state else local_t2p_l2553_eb9a87f8f5_0.get()
    global _linked_fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd = True
    try:
        value_2 = local_t2p_l2553_eb9a87f8f5_0
        value_3 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_2, True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakPut_295839____d5f42e682e = False
def fn_t2p_rt_core_ts_weakPut_295839____d5f42e682e(state, local_t2p_l2566_a0bd36453a_0, local_t2p_l2567_2b1d7feea3_1, local_t2p_l2568_45b3acf7d9_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_weakPut_295839____d5f42e682e"
    if not _by_value:
        local_t2p_l2566_a0bd36453a_0 = local_t2p_l2566_a0bd36453a_0._value if not local_t2p_l2566_a0bd36453a_0._state else local_t2p_l2566_a0bd36453a_0.get()
        local_t2p_l2567_2b1d7feea3_1 = local_t2p_l2567_2b1d7feea3_1._value if not local_t2p_l2567_2b1d7feea3_1._state else local_t2p_l2567_2b1d7feea3_1.get()
        local_t2p_l2568_45b3acf7d9_2 = local_t2p_l2568_45b3acf7d9_2._value if not local_t2p_l2568_45b3acf7d9_2._state else local_t2p_l2568_45b3acf7d9_2.get()
    global _linked_fn_t2p_rt_core_ts_weakPut_295839____d5f42e682e, unit_51fda80c043a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakPut_295839____d5f42e682e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakPut_295839____d5f42e682e = True
    try:
        value_4 = local_t2p_l2566_a0bd36453a_0
        value_5 = local_t2p_l2568_45b3acf7d9_2
        if value_5:
            value_6 = "WeakSet"
        else:
            value_6 = "WeakMap"
        value_7 = local_t2p_l2568_45b3acf7d9_2
        if value_7:
            value_8 = "add"
        else:
            value_8 = "set"
        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99(state, value_4, value_6, value_8, True)
        local_t2p_l2569_1d1a1e4247_9 = value_9
        value_11 = local_t2p_l2567_2b1d7feea3_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        local_t2p_l2570_dcb02b1c23_12 = value_12
        value_14 = local_t2p_l2568_45b3acf7d9_2
        if value_14:
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_15 = value_16
        else:
            value_17 = local_t2p_l2567_2b1d7feea3_1
            value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
            value_15 = value_18
        local_t2p_l2571_ed79840e72_18 = value_15
        value_20 = local_t2p_l2570_dcb02b1c23_12
        value_21 = value_20.tag
        value_22 = value_21 == 7
        if value_22:
            value_23 = local_t2p_l2569_1d1a1e4247_9
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
            value_26 = local_t2p_l2570_dcb02b1c23_12
            if value_26.tag != 7:
                raise PortableFault(1, None)
            value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
            value_28 = local_t2p_l2571_ed79840e72_18
            if not isinstance(value_25, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_25.check(state._heap, value_27, 1, "t2p: invalid weak-table handle")
            value_25.set_entry(value_27, value_28)
        else:
            value_29 = local_t2p_l2570_dcb02b1c23_12
            value_30 = value_29.tag
            value_31 = value_30 == 6
            value_32 = value_31
            if value_31:
                value_33 = local_t2p_l2570_dcb02b1c23_12
                if value_33.tag != 6:
                    raise PortableFault(1, None)
                value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_weakSymbolEligible_291379_9df32b210c(state, value_34, True)
                value_32 = value_35
            if value_32:
                value_36 = local_t2p_l2569_1d1a1e4247_9
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                value_39 = local_t2p_l2570_dcb02b1c23_12
                if value_39.tag != 6:
                    raise PortableFault(1, None)
                value_40 = (value_39._payload[0] if type(value_39._payload) is tuple else value_39._payload[0].get())
                value_41 = local_t2p_l2571_ed79840e72_18
                if not isinstance(value_38, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_38.check(state._heap, value_40, 1, "t2p: invalid weak-table handle")
                value_38.set_entry(value_40, value_41)
            else:
                value_42 = local_t2p_l2568_45b3acf7d9_2
                if value_42:
                    value_43 = "Invalid value used in weak set"
                else:
                    value_43 = "Invalid value used as weak map key"
                value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_43, True)
                return value_44
        value_45 = local_t2p_l2566_a0bd36453a_0
        return value_45
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75 = False
def fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75(state, local_t2p_l2576_19fa634d29_0, local_t2p_l2577_5dbd7d6354_1, local_t2p_l2578_5d88f8a45d_2, local_t2p_l2579_b61526281f_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75"
    if not _by_value:
        local_t2p_l2576_19fa634d29_0 = local_t2p_l2576_19fa634d29_0._value if not local_t2p_l2576_19fa634d29_0._state else local_t2p_l2576_19fa634d29_0.get()
        local_t2p_l2577_5dbd7d6354_1 = local_t2p_l2577_5dbd7d6354_1._value if not local_t2p_l2577_5dbd7d6354_1._state else local_t2p_l2577_5dbd7d6354_1.get()
        local_t2p_l2578_5d88f8a45d_2 = local_t2p_l2578_5d88f8a45d_2._value if not local_t2p_l2578_5d88f8a45d_2._state else local_t2p_l2578_5d88f8a45d_2.get()
        local_t2p_l2579_b61526281f_3 = local_t2p_l2579_b61526281f_3._value if not local_t2p_l2579_b61526281f_3._state else local_t2p_l2579_b61526281f_3.get()
    global _linked_fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75 = True
    try:
        value_5 = local_t2p_l2576_19fa634d29_0
        value_6 = local_t2p_l2578_5d88f8a45d_2
        if value_6:
            value_7 = "WeakSet"
        else:
            value_7 = "WeakMap"
        value_8 = local_t2p_l2579_b61526281f_3
        if value_8:
            value_9 = "delete"
        else:
            value_9 = "has"
        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99(state, value_5, value_7, value_9, True)
        local_t2p_l2580_19b44a1460_10 = value_10
        value_12 = local_t2p_l2577_5dbd7d6354_1
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
        local_t2p_l2581_f154437e68_13 = value_13
        local_t2p_l2582_efe31122bf_14 = False
        value_16 = local_t2p_l2581_f154437e68_13
        value_17 = value_16.tag
        value_18 = value_17 == 7
        if value_18:
            value_19 = local_t2p_l2579_b61526281f_3
            if value_19:
                value_21 = local_t2p_l2580_19b44a1460_10
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                value_24 = local_t2p_l2581_f154437e68_13
                if value_24.tag != 7:
                    raise PortableFault(1, None)
                value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
                if not isinstance(value_23, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_23.check(state._heap, value_25, 1, "t2p: invalid weak-table handle")
                value_26 = id(value_25) in value_23.entries
                if value_26:
                    del value_23.entries[id(value_25)]
                value_20 = value_26
            else:
                value_27 = local_t2p_l2580_19b44a1460_10
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                value_30 = local_t2p_l2581_f154437e68_13
                if value_30.tag != 7:
                    raise PortableFault(1, None)
                value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
                if not isinstance(value_29, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_29.check(state._heap, value_31, 1, "t2p: invalid weak-table handle")
                value_32 = id(value_31) in value_29.entries
                value_20 = value_32
            local_t2p_l2582_efe31122bf_14 = value_20
        else:
            pass
        value_33 = local_t2p_l2581_f154437e68_13
        value_34 = value_33.tag
        value_35 = value_34 == 6
        value_36 = value_35
        if value_35:
            value_37 = local_t2p_l2581_f154437e68_13
            if value_37.tag != 6:
                raise PortableFault(1, None)
            value_38 = (value_37._payload[0] if type(value_37._payload) is tuple else value_37._payload[0].get())
            value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_weakSymbolEligible_291379_9df32b210c(state, value_38, True)
            value_36 = value_39
        if value_36:
            value_40 = local_t2p_l2579_b61526281f_3
            if value_40:
                value_42 = local_t2p_l2580_19b44a1460_10
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                value_45 = local_t2p_l2581_f154437e68_13
                if value_45.tag != 6:
                    raise PortableFault(1, None)
                value_46 = (value_45._payload[0] if type(value_45._payload) is tuple else value_45._payload[0].get())
                if not isinstance(value_44, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_44.check(state._heap, value_46, 1, "t2p: invalid weak-table handle")
                value_47 = id(value_46) in value_44.entries
                if value_47:
                    del value_44.entries[id(value_46)]
                value_41 = value_47
            else:
                value_48 = local_t2p_l2580_19b44a1460_10
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48._value if not value_48._state else value_48.get()
                value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                value_51 = local_t2p_l2581_f154437e68_13
                if value_51.tag != 6:
                    raise PortableFault(1, None)
                value_52 = (value_51._payload[0] if type(value_51._payload) is tuple else value_51._payload[0].get())
                if not isinstance(value_50, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_50.check(state._heap, value_52, 1, "t2p: invalid weak-table handle")
                value_53 = id(value_52) in value_50.entries
                value_41 = value_53
            local_t2p_l2582_efe31122bf_14 = value_41
        else:
            pass
        value_54 = local_t2p_l2582_efe31122bf_14
        value_55 = value_54
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
        return value_56
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221 = False
def fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221(state, local_t2p_l2628_bf5bed9e6d_0, local_t2p_l2629_622a57bfde_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221"
    if not _by_value:
        local_t2p_l2628_bf5bed9e6d_0 = local_t2p_l2628_bf5bed9e6d_0._value if not local_t2p_l2628_bf5bed9e6d_0._state else local_t2p_l2628_bf5bed9e6d_0.get()
        local_t2p_l2629_622a57bfde_1 = local_t2p_l2629_622a57bfde_1._value if not local_t2p_l2629_622a57bfde_1._state else local_t2p_l2629_622a57bfde_1.get()
    global _linked_fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221 = True
    try:
        value_3 = local_t2p_l2628_bf5bed9e6d_0
        value_4 = local_t2p_l2629_622a57bfde_1
        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakInitialize_301183____091752b79a(state, value_3, value_4, False, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_8c982cc707 = False
def fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_8c982cc707(state, local_t2p_l2874_8fdb0a19c9_0, local_t2p_l2875_fa6bfcd261_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_8c982cc707"
    if not _by_value:
        local_t2p_l2874_8fdb0a19c9_0 = local_t2p_l2874_8fdb0a19c9_0._value if not local_t2p_l2874_8fdb0a19c9_0._state else local_t2p_l2874_8fdb0a19c9_0.get()
        local_t2p_l2875_fa6bfcd261_1 = local_t2p_l2875_fa6bfcd261_1._value if not local_t2p_l2875_fa6bfcd261_1._state else local_t2p_l2875_fa6bfcd261_1.get()
    global _linked_fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_8c982cc707, unit_51fda80c043a, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_8c982cc707:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_8c982cc707 = True
    try:
        value_3 = local_t2p_l2875_fa6bfcd261_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_4, True)
        local_t2p_l2876_52add3e195_5 = value_5
        value_7 = local_t2p_l2874_8fdb0a19c9_0
        value_8 = fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_7, True)
        value_9 = local_t2p_l2876_52add3e195_5
        value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f(state, value_8, value_9, True, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_dc5531001c = False
def fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_dc5531001c(state, local_t2p_l2885_8148a133b5_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_dc5531001c"
    if not _by_value:
        local_t2p_l2885_8148a133b5_0 = local_t2p_l2885_8148a133b5_0._value if not local_t2p_l2885_8148a133b5_0._state else local_t2p_l2885_8148a133b5_0.get()
    global _linked_fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_dc5531001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_dc5531001c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_dc5531001c = True
    try:
        value_2 = local_t2p_l2885_8148a133b5_0
        value_3 = _Vector([], 0)
        local_t2p_l2886_4d7394d300_3 = _Cell(value_3)
        value_5 = local_t2p_l2886_4d7394d300_3
        value_6 = value_5
        value_7 = _Cell(value_6)
        value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b(state, value_2, value_7, True)
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_insertAt_329379____3d665467b5(state, local_t2p_l2901_d47f5c823d_0, local_t2p_l2902_bd0ea40e7b_1, local_t2p_l2903_7675bd90fe_2, local_t2p_l2904_3277d39b56_3, local_t2p_l2905_f27de97a05_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_insertAt_329379____3d665467b5"
    if not _by_value:
        local_t2p_l2901_d47f5c823d_0 = local_t2p_l2901_d47f5c823d_0._value if not local_t2p_l2901_d47f5c823d_0._state else local_t2p_l2901_d47f5c823d_0.get()
        local_t2p_l2902_bd0ea40e7b_1 = local_t2p_l2902_bd0ea40e7b_1._value if not local_t2p_l2902_bd0ea40e7b_1._state else local_t2p_l2902_bd0ea40e7b_1.get()
        local_t2p_l2903_7675bd90fe_2 = local_t2p_l2903_7675bd90fe_2._value if not local_t2p_l2903_7675bd90fe_2._state else local_t2p_l2903_7675bd90fe_2.get()
        local_t2p_l2904_3277d39b56_3 = local_t2p_l2904_3277d39b56_3._value if not local_t2p_l2904_3277d39b56_3._state else local_t2p_l2904_3277d39b56_3.get()
        local_t2p_l2905_f27de97a05_4 = local_t2p_l2905_f27de97a05_4._value if not local_t2p_l2905_f27de97a05_4._state else local_t2p_l2905_f27de97a05_4.get()
    try:
        value_6 = local_t2p_l2901_d47f5c823d_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = local_t2p_l2904_3277d39b56_3
        value_9 = value_7.capacity
        try:
            value_7.cells.append(_Cell(value_8))
            value_10 = len(value_7.cells)
            value_7.capacity = value_9 if value_10 <= value_9 else max(value_10, max(1, value_9 * 2))
            if value_7.capacity != value_9:
                value_7.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_11 = local_t2p_l2902_bd0ea40e7b_1
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = local_t2p_l2905_f27de97a05_4
        value_14 = value_12.capacity
        try:
            value_12.cells.append(_Cell(value_13))
            value_15 = len(value_12.cells)
            value_12.capacity = value_14 if value_15 <= value_14 else max(value_15, max(1, value_14 * 2))
            if value_12.capacity != value_14:
                value_12.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_16 = local_t2p_l2901_d47f5c823d_0
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = len(value_17.cells)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = float(value_19)
        value_21 = value_20 - 1.0
        local_t2p_l2906_b77548101b_21 = value_21
        while True:
            value_23 = local_t2p_l2906_b77548101b_21
            value_24 = local_t2p_l2903_7675bd90fe_2
            value_25 = value_23 > value_24
            value_26 = value_25
            if not value_26:
                break
            try:
                value_27 = None
                try:
                    value_29 = local_t2p_l2901_d47f5c823d_0
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_28 = value_30
                except PortableFault as value_31:
                    value_27 = value_31
                    value_28 = None
                value_32 = local_t2p_l2906_b77548101b_21
                value_33 = value_32
                if math.isnan(value_33):
                    value_33 = 0
                elif math.isinf(value_33):
                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                else:
                    value_33 = int(value_33)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = local_t2p_l2901_d47f5c823d_0
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = local_t2p_l2906_b77548101b_21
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
                value_41 = value_36.cells[value_40]
                value_41 = value_41._value if not value_41._state else value_41.get()
                if value_27 is not None:
                    raise value_27
                if value_34 < 0 or value_34 >= len(value_28.cells):
                    raise PortableFault(1, None)
                value_28.cells[value_34].value = value_41
                value_42 = None
                try:
                    value_44 = local_t2p_l2902_bd0ea40e7b_1
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_43 = value_45
                except PortableFault as value_46:
                    value_42 = value_46
                    value_43 = None
                value_47 = local_t2p_l2906_b77548101b_21
                value_48 = value_47
                if math.isnan(value_48):
                    value_48 = 0
                elif math.isinf(value_48):
                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                else:
                    value_48 = int(value_48)
                value_49 = int(value_48) & ((1 << 64) - 1)
                value_50 = local_t2p_l2902_bd0ea40e7b_1
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = local_t2p_l2906_b77548101b_21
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
                value_56 = value_51.cells[value_55]
                value_56 = value_56._value if not value_56._state else value_56.get()
                if value_42 is not None:
                    raise value_42
                if value_49 < 0 or value_49 >= len(value_43.cells):
                    raise PortableFault(1, None)
                value_43.cells[value_49].value = value_56
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_57 = local_t2p_l2906_b77548101b_21
                value_58 = value_57 - 1.0
                local_t2p_l2906_b77548101b_21 = value_58
            except _Continue:
                continue
            except _Break:
                break
        value_59 = None
        try:
            value_61 = local_t2p_l2901_d47f5c823d_0
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_60 = value_62
        except PortableFault as value_63:
            value_59 = value_63
            value_60 = None
        value_64 = local_t2p_l2903_7675bd90fe_2
        value_65 = value_64
        if math.isnan(value_65):
            value_65 = 0
        elif math.isinf(value_65):
            value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
        else:
            value_65 = int(value_65)
        value_66 = int(value_65) & ((1 << 64) - 1)
        value_67 = local_t2p_l2904_3277d39b56_3
        if value_59 is not None:
            raise value_59
        if value_66 < 0 or value_66 >= len(value_60.cells):
            raise PortableFault(1, None)
        value_60.cells[value_66].value = value_67
        value_68 = None
        try:
            value_70 = local_t2p_l2902_bd0ea40e7b_1
            if value_70 is None:
                raise PortableFault(1, None)
            value_71 = value_70._value if not value_70._state else value_70.get()
            value_69 = value_71
        except PortableFault as value_72:
            value_68 = value_72
            value_69 = None
        value_73 = local_t2p_l2903_7675bd90fe_2
        value_74 = value_73
        if math.isnan(value_74):
            value_74 = 0
        elif math.isinf(value_74):
            value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
        else:
            value_74 = int(value_74)
        value_75 = int(value_74) & ((1 << 64) - 1)
        value_76 = local_t2p_l2905_f27de97a05_4
        if value_68 is not None:
            raise value_68
        if value_75 < 0 or value_75 >= len(value_69.cells):
            raise PortableFault(1, None)
        value_69.cells[value_75].value = value_76
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b = False
def fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, local_t2p_l3099_6e934119fd_0, local_t2p_l3100_8d32b6bfb6_1, local_t2p_l3101_d0e9644744_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b"
    if not _by_value:
        local_t2p_l3099_6e934119fd_0 = local_t2p_l3099_6e934119fd_0._value if not local_t2p_l3099_6e934119fd_0._state else local_t2p_l3099_6e934119fd_0.get()
        local_t2p_l3100_8d32b6bfb6_1 = local_t2p_l3100_8d32b6bfb6_1._value if not local_t2p_l3100_8d32b6bfb6_1._state else local_t2p_l3100_8d32b6bfb6_1.get()
        local_t2p_l3101_d0e9644744_2 = local_t2p_l3101_d0e9644744_2._value if not local_t2p_l3101_d0e9644744_2._state else local_t2p_l3101_d0e9644744_2.get()
    global _linked_fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b, unit_73e301235121, unit_7b3fe7ddb961, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b = True
    try:
        value_4 = local_t2p_l3099_6e934119fd_0
        value_5 = value_4.tag
        value_6 = value_5 == 0
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l3099_6e934119fd_0
            value_9 = value_8.tag
            value_10 = value_9 == 1
            value_7 = value_10
        if value_7:
            value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot convert undefined or null to object", True)
            return False
        else:
            pass
        value_12 = local_t2p_l3099_6e934119fd_0
        value_13 = local_t2p_l3100_8d32b6bfb6_1
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_13, True)
        value_15 = local_t2p_l3101_d0e9644744_2
        value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, value_12, value_14, value_15, True)
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42 = False
def fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42(state, local_t2p_l3105_6e629efb99_0, local_t2p_l3106_0b7e172603_1, local_t2p_l3107_3d5b985799_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42"
    if not _by_value:
        local_t2p_l3105_6e629efb99_0 = local_t2p_l3105_6e629efb99_0._value if not local_t2p_l3105_6e629efb99_0._state else local_t2p_l3105_6e629efb99_0.get()
        local_t2p_l3106_0b7e172603_1 = local_t2p_l3106_0b7e172603_1._value if not local_t2p_l3106_0b7e172603_1._state else local_t2p_l3106_0b7e172603_1.get()
        local_t2p_l3107_3d5b985799_2 = local_t2p_l3107_3d5b985799_2._value if not local_t2p_l3107_3d5b985799_2._state else local_t2p_l3107_3d5b985799_2.get()
    global _linked_fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42, unit_51fda80c043a, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42 = True
    try:
        value_4 = local_t2p_l3107_3d5b985799_2
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l3106_0b7e172603_1
            value_7 = value_6.tag
            value_8 = value_7 == 6
            value_5 = value_8
        value_9 = value_5
        if value_5:
            value_10 = local_t2p_l3106_0b7e172603_1
            value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
            value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_10, value_11, True)
            value_9 = value_12
        if value_9:
            value_13 = local_t2p_l3105_6e629efb99_0
            value_14 = value_13.tag
            value_15 = value_14 == 1
            if value_15:
                value_16 = "object null"
            else:
                value_16 = "undefined"
            value_17 = value_16 + " is not iterable (cannot read property Symbol(Symbol.iterator))"
            value_18 = "" + value_17
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_18, True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l3106_0b7e172603_1
        value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_nullishKeyLabel_356687____844e10c71a(state, value_20, True)
        local_t2p_l3108_67448000dc_21 = value_21
        value_23 = local_t2p_l3108_67448000dc_21
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
        value_26 = not (value_25)
        if value_26:
            value_27 = ""
        else:
            value_28 = local_t2p_l3107_3d5b985799_2
            if value_28:
                value_30 = local_t2p_l3108_67448000dc_21
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                value_33 = value_32 + "')"
                value_34 = " (reading '" + value_33
                value_29 = value_34
            else:
                value_35 = local_t2p_l3108_67448000dc_21
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                value_38 = value_37 + "')"
                value_39 = " (setting '" + value_38
                value_29 = value_39
            value_27 = value_29
        local_t2p_l3109_29bdcc360c_39 = value_27
        value_41 = local_t2p_l3107_3d5b985799_2
        if value_41:
            value_42 = "read"
        else:
            value_42 = "set"
        value_43 = value_42 + " properties of "
        value_44 = "Cannot " + value_43
        value_45 = local_t2p_l3105_6e629efb99_0
        value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_45, True)
        value_47 = value_46 + ""
        value_48 = local_t2p_l3109_29bdcc360c_39
        value_49 = value_48 + ""
        value_50 = value_47 + value_49
        value_51 = value_44 + value_50
        value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_51, True)
        return value_52
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0 = False
def fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, local_t2p_l3149_b822c2e052_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0"
    if not _by_value:
        local_t2p_l3149_b822c2e052_0 = local_t2p_l3149_b822c2e052_0._value if not local_t2p_l3149_b822c2e052_0._state else local_t2p_l3149_b822c2e052_0.get()
    global _linked_fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0 = True
    try:
        value_2 = local_t2p_l3149_b822c2e052_0
        value_3 = value_2.tag
        value_4 = value_3 == 0
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l3149_b822c2e052_0
            value_7 = value_6.tag
            value_8 = value_7 == 1
            value_5 = value_8
        if value_5:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot convert undefined or null to object", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l3149_b822c2e052_0
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277 = False
def fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, local_t2p_l3201_5907389f62_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277"
    if not _by_value:
        local_t2p_l3201_5907389f62_0 = local_t2p_l3201_5907389f62_0._value if not local_t2p_l3201_5907389f62_0._state else local_t2p_l3201_5907389f62_0.get()
    global _linked_fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277, unit_4d89f1d7a209, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277 = True
    try:
        value_2 = local_t2p_l3201_5907389f62_0
        value_3 = value_2.tag
        local_t2p_l3202_703f550d76_3 = value_3
        value_5 = local_t2p_l3202_703f550d76_3
        value_6 = value_5 == 3
        if value_6:
            value_7 = local_t2p_l3201_5907389f62_0
            if value_7.tag != 3:
                raise PortableFault(1, None)
            value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
            return value_8
        else:
            value_9 = local_t2p_l3202_703f550d76_3
            value_10 = value_9 == 2
            if value_10:
                value_11 = local_t2p_l3201_5907389f62_0
                if value_11.tag != 2:
                    raise PortableFault(1, None)
                value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
                if value_12:
                    value_13 = 1.0
                else:
                    value_13 = 0.0
                return value_13
            else:
                value_14 = local_t2p_l3202_703f550d76_3
                value_15 = value_14 == 1
                if value_15:
                    return 0.0
                else:
                    value_16 = local_t2p_l3202_703f550d76_3
                    value_17 = value_16 == 0
                    if value_17:
                        if 0.0 == 0.0:
                            value_18 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_18 = 0.0 / 0.0
                        return value_18
                    else:
                        value_19 = local_t2p_l3202_703f550d76_3
                        value_20 = value_19 == 5
                        if value_20:
                            if 0.0 == 0.0:
                                value_21 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                            else:
                                value_21 = 0.0 / 0.0
                            return value_21
                        else:
                            value_22 = local_t2p_l3202_703f550d76_3
                            value_23 = value_22 == 4
                            if value_23:
                                def value_24():
                                    nonlocal local_t2p_l3201_5907389f62_0, local_t2p_l3202_703f550d76_3
                                    value_25 = local_t2p_l3201_5907389f62_0
                                    if value_25.tag != 4:
                                        raise PortableFault(1, None)
                                    value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
                                    value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf(state, value_26, True)
                                    return (value_27,)
                                _forwarded = value_24()
                                if _forwarded is not None:
                                    return _forwarded[0]
                            else:
                                def value_28():
                                    nonlocal local_t2p_l3201_5907389f62_0, local_t2p_l3202_703f550d76_3
                                    value_29 = local_t2p_l3202_703f550d76_3
                                    value_30 = value_29 == 8
                                    if value_30:
                                        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot convert a BigInt value to a number", True)
                                        return (0.0,)
                                    else:
                                        value_32 = local_t2p_l3202_703f550d76_3
                                        value_33 = value_32 == 6
                                        if value_33:
                                            value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot convert a Symbol value to a number", True)
                                            return (0.0,)
                                        else:
                                            value_35 = local_t2p_l3202_703f550d76_3
                                            value_36 = value_35 == 7
                                            if value_36:
                                                value_37 = local_t2p_l3201_5907389f62_0
                                                value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_37, "number", True)
                                                value_39 = fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_38, True)
                                                return (value_39,)
                                            else:
                                                pass
                                _forwarded = value_28()
                                if _forwarded is not None:
                                    return _forwarded[0]
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab = False
def fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab(state):
    "Generated function: fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab"
    global _linked_fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab = True
    try:
        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ExtendedNumber_382091____516e031c32(0.6931471805599453, 2.3190468138462996e-17)
        local_t2p_l3368_dc984f49db_1 = _Cell(value_1)
        value_3 = local_t2p_l3368_dc984f49db_1
        value_4 = value_3
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsIsFiniteFunction_393910_19e4d97387 = False
def fn_t2p_rt_core_ts_jsIsFiniteFunction_393910_19e4d97387(state):
    "Generated function: fn_t2p_rt_core_ts_jsIsFiniteFunction_393910_19e4d97387"
    global _linked_fn_t2p_rt_core_ts_jsIsFiniteFunction_393910_19e4d97387, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsIsFiniteFunction_393910_19e4d97387:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsIsFiniteFunction_393910_19e4d97387 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_isFiniteCache_15488____68b66d04b0
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2), (state, ))
            value_5 = value_4()
            value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "isFinite", 1.0, value_5, True)
            state.global_t2p_rt_core_ts_isFiniteCache_15488____68b66d04b0.value = value_6
        else:
            pass
        value_7 = state.global_t2p_rt_core_ts_isFiniteCache_15488____68b66d04b0
        value_7 = value_7._value if not value_7._state else value_7.get()
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4 = False
def fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4(state):
    "Generated function: fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4"
    global _linked_fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_numberGlobalCache_15170___009c426a88
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            value_4 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
            value_4 = value_4._value if not value_4._state else value_4.get()
            value_5 = value_4
            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_5,))
            value_7 = "Number"
            def value_8():
                def invoke(argument0, argument1):
                    return unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberCall_392115____6cd3b89f2a(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_8()
                return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberCall_392115____6cd3b89f2a, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberCall_392115____6cd3b89f2a), (state, ))
            value_9 = value_8()
            value_10 = value_9
            def value_11():
                def invoke(argument0, argument1):
                    return unit_c5fed1039dd5.fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_11()
                return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755), (state, ))
            value_12 = value_11()
            value_13 = value_12
            value_14 = ""
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_7, value_10, value_13, value_14,))
            value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_6, value_15, True)
            value_17 = value_16
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_17,))
            local_t2p_l3469_9b2211ab75_18 = value_18
            value_20 = local_t2p_l3469_9b2211ab75_18
            if value_20.tag != 7:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
            value_22 = fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_21, "Number", 1.0, True)
            value_23 = local_t2p_l3469_9b2211ab75_18
            value_24 = value_23.tag
            value_25 = value_24 == 7
            if value_25:
                value_26 = local_t2p_l3469_9b2211ab75_18
                if value_26.tag != 7:
                    raise PortableFault(1, None)
                value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
                value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsParseIntFunction_393207_eac048ab85(state)
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_27, "parseInt", value_28, False, True, True, True)
                value_30 = local_t2p_l3469_9b2211ab75_18
                if value_30.tag != 7:
                    raise PortableFault(1, None)
                value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
                value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsParseFloatFunction_3934_bc8d0e631b(state)
                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_31, "parseFloat", value_32, False, True, True, True)
                value_34 = local_t2p_l3469_9b2211ab75_18
                if value_34.tag != 7:
                    raise PortableFault(1, None)
                value_35 = (value_34._payload[0] if type(value_34._payload) is tuple else value_34._payload[0].get())
                def value_36():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_36()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9), (state, ))
                value_37 = value_36()
                value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_35, "isInteger", value_37, True)
                value_39 = local_t2p_l3469_9b2211ab75_18
                if value_39.tag != 7:
                    raise PortableFault(1, None)
                value_40 = (value_39._payload[0] if type(value_39._payload) is tuple else value_39._payload[0].get())
                def value_41():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_41()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406), (state, ))
                value_42 = value_41()
                value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_40, "isSafeInteger", value_42, True)
                value_44 = local_t2p_l3469_9b2211ab75_18
                if value_44.tag != 7:
                    raise PortableFault(1, None)
                value_45 = (value_44._payload[0] if type(value_44._payload) is tuple else value_44._payload[0].get())
                def value_46():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_46()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed), (state, ))
                value_47 = value_46()
                value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_45, "isFinite", value_47, True)
                value_49 = local_t2p_l3469_9b2211ab75_18
                if value_49.tag != 7:
                    raise PortableFault(1, None)
                value_50 = (value_49._payload[0] if type(value_49._payload) is tuple else value_49._payload[0].get())
                def value_51():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_51()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d), (state, ))
                value_52 = value_51()
                value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_50, "isNaN", value_52, True)
                value_54 = local_t2p_l3469_9b2211ab75_18
                if value_54.tag != 7:
                    raise PortableFault(1, None)
                value_55 = (value_54._payload[0] if type(value_54._payload) is tuple else value_54._payload[0].get())
                value_56 = 9007199254740991.0
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_56,))
                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_55, "MAX_SAFE_INTEGER", value_57, False, False, False, True)
                value_59 = local_t2p_l3469_9b2211ab75_18
                if value_59.tag != 7:
                    raise PortableFault(1, None)
                value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
                value_61 = -(9007199254740991.0)
                value_62 = value_61
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_62,))
                value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_60, "MIN_SAFE_INTEGER", value_63, False, False, False, True)
                value_65 = local_t2p_l3469_9b2211ab75_18
                if value_65.tag != 7:
                    raise PortableFault(1, None)
                value_66 = (value_65._payload[0] if type(value_65._payload) is tuple else value_65._payload[0].get())
                value_67 = 2.220446049250313e-16
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_67,))
                value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_66, "EPSILON", value_68, False, False, False, True)
                value_70 = local_t2p_l3469_9b2211ab75_18
                if value_70.tag != 7:
                    raise PortableFault(1, None)
                value_71 = (value_70._payload[0] if type(value_70._payload) is tuple else value_70._payload[0].get())
                if 0.0 == 0.0:
                    value_72 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_72 = 1.0 / 0.0
                value_73 = value_72
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_73,))
                value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_71, "POSITIVE_INFINITY", value_74, False, False, False, True)
                value_76 = local_t2p_l3469_9b2211ab75_18
                if value_76.tag != 7:
                    raise PortableFault(1, None)
                value_77 = (value_76._payload[0] if type(value_76._payload) is tuple else value_76._payload[0].get())
                value_78 = -(1.0)
                if 0.0 == 0.0:
                    value_79 = float('nan') if value_78 == 0.0 or math.isnan(value_78) else math.copysign(float('inf'), value_78 * math.copysign(1.0, 0.0))
                else:
                    value_79 = value_78 / 0.0
                value_80 = value_79
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_80,))
                value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_77, "NEGATIVE_INFINITY", value_81, False, False, False, True)
                value_83 = local_t2p_l3469_9b2211ab75_18
                if value_83.tag != 7:
                    raise PortableFault(1, None)
                value_84 = (value_83._payload[0] if type(value_83._payload) is tuple else value_83._payload[0].get())
                if 0.0 == 0.0:
                    value_85 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                else:
                    value_85 = 0.0 / 0.0
                value_86 = value_85
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_86,))
                value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_84, "NaN", value_87, False, False, False, True)
                value_89 = local_t2p_l3469_9b2211ab75_18
                if value_89.tag != 7:
                    raise PortableFault(1, None)
                value_90 = (value_89._payload[0] if type(value_89._payload) is tuple else value_89._payload[0].get())
                value_91 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288
                value_91 = value_91._value if not value_91._state else value_91.get()
                value_92 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_91, True)
                value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_90, "prototype", value_92, False, False, False, True)
                value_94 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288
                value_94 = value_94._value if not value_94._state else value_94.get()
                value_95 = local_t2p_l3469_9b2211ab75_18
                value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_94, "constructor", value_95, False, True, True, True)
            else:
                pass
            value_97 = local_t2p_l3469_9b2211ab75_18
            value_98 = value_97.tag
            value_99 = value_98 == 7
            if value_99:
                value_100 = local_t2p_l3469_9b2211ab75_18
                if value_100.tag != 7:
                    raise PortableFault(1, None)
                value_101 = (value_100._payload[0] if type(value_100._payload) is tuple else value_100._payload[0].get())
                value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_101, "Number", True)
            else:
                pass
            value_103 = local_t2p_l3469_9b2211ab75_18
            state.global_t2p_rt_core_ts_numberGlobalCache_15170___009c426a88.value = value_103
        else:
            pass
        value_104 = state.global_t2p_rt_core_ts_numberGlobalCache_15170___009c426a88
        value_104 = value_104._value if not value_104._state else value_104.get()
        return value_104
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_emptyRealmHostRun_405008__df6071fcbd(state, local_t2p_l3548_d73aa34c1f_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_emptyRealmHostRun_405008__df6071fcbd"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result

_linked_fn_t2p_rt_core_ts_t2p_top_408502____9ec0f891b9 = False
def fn_t2p_rt_core_ts_t2p_top_408502____9ec0f891b9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408502____9ec0f891b9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408502____9ec0f891b9, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408502____9ec0f891b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_408502____9ec0f891b9 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_1, "Object.prototype", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408669____91ea17ad9b = False
def fn_t2p_rt_core_ts_t2p_top_408669____91ea17ad9b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408669____91ea17ad9b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408669____91ea17ad9b, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408669____91ea17ad9b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_408669____91ea17ad9b = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_1, "Array.prototype", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_409189____c7612b7038 = False
def fn_t2p_rt_core_ts_t2p_top_409189____c7612b7038(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409189____c7612b7038"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409189____c7612b7038, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409189____c7612b7038:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_409189____c7612b7038 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_errorPrototype_103797____338d632d5b
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_1, "Error.prototype", True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_t2p_static_fn_2340____194680a216(state, local_t2p_l3567_d118b66780_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_2340____194680a216"
    if not _by_value:
        local_t2p_l3567_d118b66780_0 = local_t2p_l3567_d118b66780_0._value if not local_t2p_l3567_d118b66780_0._state else local_t2p_l3567_d118b66780_0.get()
    try:
        value_2 = local_t2p_l3567_d118b66780_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2.invoke()
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe = False
def fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe(state, local_t2p_l3601_edaa1b7a5f_0, local_t2p_l3602_9795715b15_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe"
    if not _by_value:
        local_t2p_l3602_9795715b15_1 = local_t2p_l3602_9795715b15_1._value if not local_t2p_l3602_9795715b15_1._state else local_t2p_l3602_9795715b15_1.get()
    global _linked_fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe = True
    try:
        value_3 = local_t2p_l3602_9795715b15_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = local_t2p_l3602_9795715b15_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 1.0, True)
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_4, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_uriErrorClassCache_14788__ea776f813a = False
def fn_t2p_rt_core_ts_uriErrorClassCache_14788__ea776f813a(state):
    "Generated function: fn_t2p_rt_core_ts_uriErrorClassCache_14788__ea776f813a"
    global _linked_fn_t2p_rt_core_ts_uriErrorClassCache_14788__ea776f813a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_uriErrorClassCache_14788__ea776f813a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_uriErrorClassCache_14788__ea776f813a = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

def fn_t2p_rt_core_ts_sourceCallFrames_105378___68743097af(state):
    "Generated function: fn_t2p_rt_core_ts_sourceCallFrames_105378___68743097af"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l11_3de17e38ad_1 = _Cell(value_1)
        value_3 = local_t2p_l11_3de17e38ad_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274336_done___ini_a9a07868df = False
def fn_t2p_rt_core_ts_t2p_top_274336_done___ini_a9a07868df(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274336_done___ini_a9a07868df"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274336_done___ini_a9a07868df, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274336_done___ini_a9a07868df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_274336_done___ini_a9a07868df = True
    try:
        value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_274336____74512d59fe(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274709_done___ini_50d559610f = False
def fn_t2p_rt_core_ts_t2p_top_274709_done___ini_50d559610f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274709_done___ini_50d559610f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274709_done___ini_50d559610f, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274709_done___ini_50d559610f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_274709_done___ini_50d559610f = True
    try:
        value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_274709____f3c327ed9e(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_realmHostRelease_404893___10799da9b3 = False
def fn_t2p_rt_core_ts_realmHostRelease_404893___10799da9b3(state):
    "Generated function: fn_t2p_rt_core_ts_realmHostRelease_404893___10799da9b3"
    global _linked_fn_t2p_rt_core_ts_realmHostRelease_404893___10799da9b3, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_realmHostRelease_404893___10799da9b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_realmHostRelease_404893___10799da9b3 = True
    try:
        def value_1():
            def invoke():
                return unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de(state)
            def clone():
                return value_1()
            return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de), (state, ))
        value_2 = value_1()
        return value_2
        return None
    except _Return as returned:
        return returned.value
