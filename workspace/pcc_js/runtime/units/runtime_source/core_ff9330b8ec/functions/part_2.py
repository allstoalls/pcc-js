# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_nativeCallableMetadata_12_6bd857a628 = False
def fn_t2p_rt_core_ts_nativeCallableMetadata_12_6bd857a628(state, local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_nativeCallableMetadata_12_6bd857a628"
    if not _by_value:
        local_t2p_l57_b6d032597d_0 = local_t2p_l57_b6d032597d_0._value if not local_t2p_l57_b6d032597d_0._state else local_t2p_l57_b6d032597d_0.get()
        local_t2p_l58_6c79e4146d_1 = local_t2p_l58_6c79e4146d_1._value if not local_t2p_l58_6c79e4146d_1._state else local_t2p_l58_6c79e4146d_1.get()
        local_t2p_l59_1390630493_2 = local_t2p_l59_1390630493_2._value if not local_t2p_l59_1390630493_2._state else local_t2p_l59_1390630493_2.get()
    global _linked_fn_t2p_rt_core_ts_nativeCallableMetadata_12_6bd857a628, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_nativeCallableMetadata_12_6bd857a628:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_nativeCallableMetadata_12_6bd857a628 = True
    try:
        value_4 = local_t2p_l57_b6d032597d_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l59_1390630493_2
            value_9 = value_8 < 0.0
            value_7 = value_9
        if value_7:
            return None
        else:
            pass
        value_10 = local_t2p_l57_b6d032597d_0
        if value_10.tag != 7:
            raise PortableFault(1, None)
        value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[6].get() if value_12._addressed & (1 << 6) else value_12._fields[6])
        value_14 = _storage._copy_f170232bf178d6(value_13, False)
        local_t2p_l60_9f8a8b22eb_14 = value_14
        value_16 = local_t2p_l60_9f8a8b22eb_14
        value_17 = _storage._read_tag_f170232bf178d6(value_16, None)
        value_18 = value_17 != 4
        if value_18:
            return None
        else:
            pass
        value_19 = _Vector([], 0)
        local_t2p_l61_2f58a2b6a6_19 = _Cell(value_19)
        value_21 = local_t2p_l61_2f58a2b6a6_19
        value_22 = value_21
        local_t2p_l62_b3013a9588_22 = value_22
        value_24 = local_t2p_l57_b6d032597d_0
        if value_24.tag != 7:
            raise PortableFault(1, None)
        value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
        value_26 = local_t2p_l59_1390630493_2
        value_27 = value_26
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_25, "length", value_28, False, False, True, True)
        value_30 = local_t2p_l57_b6d032597d_0
        if value_30.tag != 7:
            raise PortableFault(1, None)
        value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
        value_32 = local_t2p_l58_6c79e4146d_1
        value_33 = value_32
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_31, "name", value_34, False, False, True, True)
        value_36 = local_t2p_l57_b6d032597d_0
        if value_36.tag != 7:
            raise PortableFault(1, None)
        value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
        value_38 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_37, "length", True)
        local_t2p_l63_db453540ac_38 = value_38
        value_40 = local_t2p_l57_b6d032597d_0
        if value_40.tag != 7:
            raise PortableFault(1, None)
        value_41 = (value_40._payload[0] if type(value_40._payload) is tuple else value_40._payload[0].get())
        value_42 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_41, "name", True)
        local_t2p_l64_adcd6ff785_42 = value_42
        value_44 = local_t2p_l62_b3013a9588_22
        if value_44 is None:
            raise PortableFault(1, None)
        value_45 = value_44._value if not value_44._state else value_44.get()
        value_46 = local_t2p_l57_b6d032597d_0
        if value_46.tag != 7:
            raise PortableFault(1, None)
        value_47 = (value_46._payload[0] if type(value_46._payload) is tuple else value_46._payload[0].get())
        if value_47 is None:
            raise PortableFault(1, None)
        value_48 = value_47._value if not value_47._state else value_47.get()
        value_49 = (value_48._fields[3].get() if value_48._addressed & (1 << 3) else value_48._fields[3])
        if value_49 is None:
            raise PortableFault(1, None)
        value_50 = value_49._value if not value_49._state else value_49.get()
        value_51 = local_t2p_l63_db453540ac_38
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
        value_55 = value_45.capacity
        try:
            value_45.cells.append(_Cell(value_54))
            value_56 = len(value_45.cells)
            value_45.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
            if value_45.capacity != value_55:
                value_45.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_57 = local_t2p_l62_b3013a9588_22
        if value_57 is None:
            raise PortableFault(1, None)
        value_58 = value_57._value if not value_57._state else value_57.get()
        value_59 = local_t2p_l57_b6d032597d_0
        if value_59.tag != 7:
            raise PortableFault(1, None)
        value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = (value_61._fields[3].get() if value_61._addressed & (1 << 3) else value_61._fields[3])
        if value_62 is None:
            raise PortableFault(1, None)
        value_63 = value_62._value if not value_62._state else value_62.get()
        value_64 = local_t2p_l64_adcd6ff785_42
        value_65 = value_64
        if math.isnan(value_65):
            value_65 = 0
        elif math.isinf(value_65):
            value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
        else:
            value_65 = int(value_65)
        value_66 = int(value_65) & ((1 << 64) - 1)
        if value_66 < 0 or value_66 >= len(value_63.cells):
            raise PortableFault(1, None)
        value_67 = value_63.cells[value_66]
        value_67 = value_67._value if not value_67._state else value_67.get()
        value_68 = value_58.capacity
        try:
            value_58.cells.append(_Cell(value_67))
            value_69 = len(value_58.cells)
            value_58.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
            if value_58.capacity != value_68:
                value_58.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        local_t2p_l65_f9c133897b_69 = 0.0
        while True:
            value_71 = local_t2p_l65_f9c133897b_69
            value_72 = local_t2p_l57_b6d032597d_0
            if value_72.tag != 7:
                raise PortableFault(1, None)
            value_73 = (value_72._payload[0] if type(value_72._payload) is tuple else value_72._payload[0].get())
            if value_73 is None:
                raise PortableFault(1, None)
            value_74 = value_73._value if not value_73._state else value_73.get()
            value_75 = (value_74._fields[3].get() if value_74._addressed & (1 << 3) else value_74._fields[3])
            if value_75 is None:
                raise PortableFault(1, None)
            value_76 = value_75._value if not value_75._state else value_75.get()
            value_77 = len(value_76.cells)
            value_78 = int(value_77) & ((1 << 64) - 1)
            value_79 = float(value_78)
            value_80 = value_71 < value_79
            value_81 = value_80
            if not value_81:
                break
            try:
                value_82 = local_t2p_l57_b6d032597d_0
                if value_82.tag != 7:
                    raise PortableFault(1, None)
                value_83 = (value_82._payload[0] if type(value_82._payload) is tuple else value_82._payload[0].get())
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83._value if not value_83._state else value_83.get()
                value_85 = (value_84._fields[3].get() if value_84._addressed & (1 << 3) else value_84._fields[3])
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85._value if not value_85._state else value_85.get()
                value_87 = local_t2p_l65_f9c133897b_69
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
                local_t2p_l66_5e235f308e_90 = value_90
                value_92 = local_t2p_l66_5e235f308e_90
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92._value if not value_92._state else value_92.get()
                value_94 = (value_93._fields[0].get() if value_93._addressed & (1 << 0) else value_93._fields[0])
                value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_94, "length", True)
                value_96 = not (value_95)
                value_97 = value_96
                if value_96:
                    value_98 = local_t2p_l66_5e235f308e_90
                    if value_98 is None:
                        raise PortableFault(1, None)
                    value_99 = value_98._value if not value_98._state else value_98.get()
                    value_100 = (value_99._fields[0].get() if value_99._addressed & (1 << 0) else value_99._fields[0])
                    value_101 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_100, "name", True)
                    value_102 = not (value_101)
                    value_97 = value_102
                if value_97:
                    value_103 = local_t2p_l62_b3013a9588_22
                    if value_103 is None:
                        raise PortableFault(1, None)
                    value_104 = value_103._value if not value_103._state else value_103.get()
                    value_105 = local_t2p_l66_5e235f308e_90
                    value_106 = value_104.capacity
                    try:
                        value_104.cells.append(_Cell(value_105))
                        value_107 = len(value_104.cells)
                        value_104.capacity = value_106 if value_107 <= value_106 else max(value_107, max(1, value_106 * 2))
                        if value_104.capacity != value_106:
                            value_104.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_108 = local_t2p_l65_f9c133897b_69
                value_109 = value_108 + 1.0
                local_t2p_l65_f9c133897b_69 = value_109
            except _Continue:
                continue
            except _Break:
                break
        value_110 = local_t2p_l57_b6d032597d_0
        if value_110.tag != 7:
            raise PortableFault(1, None)
        value_111 = (value_110._payload[0] if type(value_110._payload) is tuple else value_110._payload[0].get())
        value_112 = local_t2p_l62_b3013a9588_22
        value_113 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, value_111, value_112, True)
        value_114 = None
        try:
            value_116 = local_t2p_l57_b6d032597d_0
            if value_116.tag != 7:
                raise PortableFault(1, None)
            value_117 = (value_116._payload[0] if type(value_116._payload) is tuple else value_116._payload[0].get())
            if value_117 is None:
                raise PortableFault(1, None)
            value_118 = value_117._value if not value_117._state else value_117.get()
            value_115 = value_118
        except PortableFault as value_119:
            value_114 = value_119
            value_115 = None
        value_120 = local_t2p_l58_6c79e4146d_1
        value_121 = value_120
        value_122 = local_t2p_l60_9f8a8b22eb_14
        if value_122.tag != 4:
            raise PortableFault(1, None)
        value_123 = (value_122._payload[1] if type(value_122._payload) is tuple else value_122._payload[1].get())
        value_124 = value_123
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(9, (value_121, value_124,))
        if value_114 is not None:
            raise value_114
        value_115._cell(6).value = _storage._store_f170232bf178d6(value_115._cell(6).value, value_125)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsLiteralPrototype_21443__f38fd9ee8b(state, local_t2p_l116_1b5eaeac14_0, local_t2p_l117_eddef7ff3e_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsLiteralPrototype_21443__f38fd9ee8b"
    if not _by_value:
        local_t2p_l116_1b5eaeac14_0 = local_t2p_l116_1b5eaeac14_0._value if not local_t2p_l116_1b5eaeac14_0._state else local_t2p_l116_1b5eaeac14_0.get()
        local_t2p_l117_eddef7ff3e_1 = local_t2p_l117_eddef7ff3e_1._value if not local_t2p_l117_eddef7ff3e_1._state else local_t2p_l117_eddef7ff3e_1.get()
    try:
        value_3 = local_t2p_l116_1b5eaeac14_0
        value_4 = value_3.tag
        value_5 = value_4 == 7
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l117_eddef7ff3e_1
            value_8 = value_7.tag
            value_9 = value_8 == 7
            value_10 = value_9
            if not value_9:
                value_11 = local_t2p_l117_eddef7ff3e_1
                value_12 = value_11.tag
                value_13 = value_12 == 1
                value_10 = value_13
            value_6 = value_10
        if value_6:
            value_14 = None
            try:
                value_16 = local_t2p_l116_1b5eaeac14_0
                if value_16.tag != 7:
                    raise PortableFault(1, None)
                value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_15 = value_18
            except PortableFault as value_19:
                value_14 = value_19
                value_15 = None
            value_20 = local_t2p_l117_eddef7ff3e_1
            if value_14 is not None:
                raise value_14
            value_15._cell(0).value = value_20
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_defineAccessor_34615____f828626676 = False
def fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, local_t2p_l243_ca8ea9adc4_0, local_t2p_l244_a1c0e986e2_1, local_t2p_l245_2dbae27358_2, local_t2p_l246_0cb76d6b74_3, local_t2p_l247_8ba40fafca_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineAccessor_34615____f828626676"
    if not _by_value:
        local_t2p_l243_ca8ea9adc4_0 = local_t2p_l243_ca8ea9adc4_0._value if not local_t2p_l243_ca8ea9adc4_0._state else local_t2p_l243_ca8ea9adc4_0.get()
        local_t2p_l244_a1c0e986e2_1 = local_t2p_l244_a1c0e986e2_1._value if not local_t2p_l244_a1c0e986e2_1._state else local_t2p_l244_a1c0e986e2_1.get()
        local_t2p_l245_2dbae27358_2 = local_t2p_l245_2dbae27358_2._value if not local_t2p_l245_2dbae27358_2._state else local_t2p_l245_2dbae27358_2.get()
        local_t2p_l246_0cb76d6b74_3 = local_t2p_l246_0cb76d6b74_3._value if not local_t2p_l246_0cb76d6b74_3._state else local_t2p_l246_0cb76d6b74_3.get()
        local_t2p_l247_8ba40fafca_4 = local_t2p_l247_8ba40fafca_4._value if not local_t2p_l247_8ba40fafca_4._state else local_t2p_l247_8ba40fafca_4.get()
    global _linked_fn_t2p_rt_core_ts_defineAccessor_34615____f828626676, unit_3d0c4d3b503e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_defineAccessor_34615____f828626676:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_defineAccessor_34615____f828626676 = True
    try:
        value_6 = local_t2p_l243_ca8ea9adc4_0
        value_7 = local_t2p_l244_a1c0e986e2_1
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = local_t2p_l245_2dbae27358_2
        value_11 = local_t2p_l246_0cb76d6b74_3
        value_12 = local_t2p_l247_8ba40fafca_4
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414(state, value_6, value_9, value_10, value_11, value_12, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0 = False
def fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, local_t2p_l267_652bd99482_0, local_t2p_l268_7121389634_1, local_t2p_l269_2fffba3d24_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0"
    if not _by_value:
        local_t2p_l267_652bd99482_0 = local_t2p_l267_652bd99482_0._value if not local_t2p_l267_652bd99482_0._state else local_t2p_l267_652bd99482_0.get()
        local_t2p_l268_7121389634_1 = local_t2p_l268_7121389634_1._value if not local_t2p_l268_7121389634_1._state else local_t2p_l268_7121389634_1.get()
        local_t2p_l269_2fffba3d24_2 = local_t2p_l269_2fffba3d24_2._value if not local_t2p_l269_2fffba3d24_2._state else local_t2p_l269_2fffba3d24_2.get()
    global _linked_fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0 = True
    try:
        value_4 = local_t2p_l267_652bd99482_0
        value_5 = local_t2p_l268_7121389634_1
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = local_t2p_l269_2fffba3d24_2
        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_4, value_7, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsToUint8_55650____a781279c8d = False
def fn_t2p_rt_core_ts_jsToUint8_55650____a781279c8d(state, local_t2p_l397_42544d1d8d_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToUint8_55650____a781279c8d"
    if not _by_value:
        local_t2p_l397_42544d1d8d_0 = local_t2p_l397_42544d1d8d_0._value if not local_t2p_l397_42544d1d8d_0._state else local_t2p_l397_42544d1d8d_0.get()
    global _linked_fn_t2p_rt_core_ts_jsToUint8_55650____a781279c8d, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsToUint8_55650____a781279c8d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsToUint8_55650____a781279c8d = True
    try:
        value_2 = local_t2p_l397_42544d1d8d_0
        value_3 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_2, True)
        local_t2p_l398_6356d2a8f4_3 = value_3
        value_5 = local_t2p_l398_6356d2a8f4_3
        value_6 = local_t2p_l398_6356d2a8f4_3
        value_7 = value_5 != value_6
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l398_6356d2a8f4_3
            if 0.0 == 0.0:
                value_10 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
            else:
                value_10 = 1.0 / 0.0
            value_11 = value_9 == value_10
            value_8 = value_11
        value_12 = value_8
        if not value_8:
            value_13 = local_t2p_l398_6356d2a8f4_3
            value_14 = -(1.0)
            if 0.0 == 0.0:
                value_15 = float('nan') if value_14 == 0.0 or math.isnan(value_14) else math.copysign(float('inf'), value_14 * math.copysign(1.0, 0.0))
            else:
                value_15 = value_14 / 0.0
            value_16 = value_13 == value_15
            value_12 = value_16
        if value_12:
            return 0.0
        else:
            pass
        value_17 = local_t2p_l398_6356d2a8f4_3
        value_18 = local_t2p_l398_6356d2a8f4_3
        if 1.0 == 0.0:
            value_19 = float('nan')
        else:
            try:
                value_19 = math.fmod(value_18, 1.0)
            except ValueError:
                value_19 = float('nan')
        value_20 = value_17 - value_19
        if 256.0 == 0.0:
            value_21 = float('nan')
        else:
            try:
                value_21 = math.fmod(value_20, 256.0)
            except ValueError:
                value_21 = float('nan')
        local_t2p_l399_3667e9a70a_21 = value_21
        value_23 = local_t2p_l399_3667e9a70a_21
        value_24 = value_23 < 0.0
        if value_24:
            value_26 = local_t2p_l399_3667e9a70a_21
            value_27 = value_26 + 256.0
            value_25 = value_27
        else:
            value_28 = local_t2p_l399_3667e9a70a_21
            value_29 = value_28 == 0.0
            if value_29:
                value_30 = 0.0
            else:
                value_31 = local_t2p_l399_3667e9a70a_21
                value_30 = value_31
            value_25 = value_30
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsArrayLiteralHole_65204__aa88b632b9 = False
def fn_t2p_rt_core_ts_jsArrayLiteralHole_65204__aa88b632b9(state, local_t2p_l481_b96326ab50_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArrayLiteralHole_65204__aa88b632b9"
    if not _by_value:
        local_t2p_l481_b96326ab50_0 = local_t2p_l481_b96326ab50_0._value if not local_t2p_l481_b96326ab50_0._state else local_t2p_l481_b96326ab50_0.get()
    global _linked_fn_t2p_rt_core_ts_jsArrayLiteralHole_65204__aa88b632b9, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsArrayLiteralHole_65204__aa88b632b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsArrayLiteralHole_65204__aa88b632b9 = True
    try:
        value_2 = local_t2p_l481_b96326ab50_0
        value_3 = local_t2p_l481_b96326ab50_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        value_5 = value_4 + 1.0
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_6,))
        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsArraySetLength_59556____a2bf1b8afb(state, value_2, value_7, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb = False
def fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb"
    if not _by_value:
        local_t2p_l505_c54c4e8bce_0 = local_t2p_l505_c54c4e8bce_0._value if not local_t2p_l505_c54c4e8bce_0._state else local_t2p_l505_c54c4e8bce_0.get()
        local_t2p_l506_edb8dfdf9f_1 = local_t2p_l506_edb8dfdf9f_1._value if not local_t2p_l506_edb8dfdf9f_1._state else local_t2p_l506_edb8dfdf9f_1.get()
    global _linked_fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb = True
    try:
        value_3 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = value_3
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_4,))
        value_6 = local_t2p_l505_c54c4e8bce_0
        value_7 = value_6
        value_8 = local_t2p_l506_edb8dfdf9f_1
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, (value_7, value_9,))
        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_12,))
        local_t2p_l507_974132fc1e_13 = value_13
        value_15 = local_t2p_l507_974132fc1e_13
        if value_15.tag != 7:
            raise PortableFault(1, None)
        value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
        value_17 = local_t2p_l505_c54c4e8bce_0
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_16, "name", value_19, False, False, True, True)
        value_21 = local_t2p_l507_974132fc1e_13
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4 = False
def fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4(state, local_t2p_l606_548bfca67e_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4"
    if not _by_value:
        local_t2p_l606_548bfca67e_0 = local_t2p_l606_548bfca67e_0._value if not local_t2p_l606_548bfca67e_0._state else local_t2p_l606_548bfca67e_0.get()
    global _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4 = True
    try:
        value_2 = local_t2p_l606_548bfca67e_0
        if value_2:
            value_4 = state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_2a6c2fef2d
            value_4 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_4
        else:
            value_5 = state.global_t2p_rt_core_ts_generatorFunctionPrototyp_5c24217f41
            value_5 = value_5._value if not value_5._state else value_5.get()
            value_3 = value_5
        local_t2p_l607_d1388aeabe_5 = value_3
        value_7 = local_t2p_l607_d1388aeabe_5
        value_8 = value_7.tag
        value_9 = value_8 != 0
        if value_9:
            value_10 = local_t2p_l607_d1388aeabe_5
            return value_10
        else:
            pass
        value_11 = local_t2p_l606_548bfca67e_0
        if value_11:
            value_12 = "AsyncGeneratorFunction"
        else:
            value_12 = "GeneratorFunction"
        local_t2p_l608_0813a5c274_12 = value_12
        value_14 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_15,))
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_16, value_17, True)
        value_19 = value_18
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_19,))
        local_t2p_l609_8eb6f84026_20 = value_20
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8(state)
        value_23 = local_t2p_l608_0813a5c274_12
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(8, (value_24,))
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_22, value_25, True)
        value_27 = value_26
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_27,))
        local_t2p_l610_8fcb7e5587_28 = value_28
        value_30 = local_t2p_l609_8eb6f84026_20
        value_31 = value_30.tag
        value_32 = value_31 != 7
        value_33 = value_32
        if not value_32:
            value_34 = local_t2p_l610_8fcb7e5587_28
            value_35 = value_34.tag
            value_36 = value_35 != 7
            value_33 = value_36
        if value_33:
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_37
        else:
            pass
        value_38 = local_t2p_l610_8fcb7e5587_28
        if value_38.tag != 7:
            raise PortableFault(1, None)
        value_39 = (value_38._payload[0] if type(value_38._payload) is tuple else value_38._payload[0].get())
        value_40 = local_t2p_l608_0813a5c274_12
        value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_39, value_40, 1.0, True)
        value_42 = local_t2p_l610_8fcb7e5587_28
        if value_42.tag != 7:
            raise PortableFault(1, None)
        value_43 = (value_42._payload[0] if type(value_42._payload) is tuple else value_42._payload[0].get())
        value_44 = local_t2p_l609_8eb6f84026_20
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_43, "prototype", value_44, False, False, False, True)
        value_46 = local_t2p_l609_8eb6f84026_20
        if value_46.tag != 7:
            raise PortableFault(1, None)
        value_47 = (value_46._payload[0] if type(value_46._payload) is tuple else value_46._payload[0].get())
        value_48 = local_t2p_l610_8fcb7e5587_28
        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_47, "constructor", value_48, False, False, True, True)
        value_50 = local_t2p_l609_8eb6f84026_20
        if value_50.tag != 7:
            raise PortableFault(1, None)
        value_51 = (value_50._payload[0] if type(value_50._payload) is tuple else value_50._payload[0].get())
        value_52 = local_t2p_l608_0813a5c274_12
        value_53 = value_52 + ".prototype"
        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_51, value_53, True)
        value_55 = local_t2p_l610_8fcb7e5587_28
        if value_55.tag != 7:
            raise PortableFault(1, None)
        value_56 = (value_55._payload[0] if type(value_55._payload) is tuple else value_55._payload[0].get())
        value_57 = local_t2p_l608_0813a5c274_12
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_56, value_57, True)
        value_59 = local_t2p_l606_548bfca67e_0
        if value_59:
            value_60 = local_t2p_l609_8eb6f84026_20
            state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_2a6c2fef2d.value = value_60
        else:
            value_61 = local_t2p_l609_8eb6f84026_20
            state.global_t2p_rt_core_ts_generatorFunctionPrototyp_5c24217f41.value = value_61
        value_62 = local_t2p_l609_8eb6f84026_20
        return value_62
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_5c1e7ab5f6 = False
def fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_5c1e7ab5f6(state, local_t2p_l639_d53044111a_0, local_t2p_l640_85f8367caa_1, local_t2p_l641_85da2fe7a1_2, local_t2p_l642_998f1173c8_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_5c1e7ab5f6"
    if not _by_value:
        local_t2p_l639_d53044111a_0 = local_t2p_l639_d53044111a_0._value if not local_t2p_l639_d53044111a_0._state else local_t2p_l639_d53044111a_0.get()
        local_t2p_l640_85f8367caa_1 = local_t2p_l640_85f8367caa_1._value if not local_t2p_l640_85f8367caa_1._state else local_t2p_l640_85f8367caa_1.get()
        local_t2p_l641_85da2fe7a1_2 = local_t2p_l641_85da2fe7a1_2._value if not local_t2p_l641_85da2fe7a1_2._state else local_t2p_l641_85da2fe7a1_2.get()
        local_t2p_l642_998f1173c8_3 = local_t2p_l642_998f1173c8_3._value if not local_t2p_l642_998f1173c8_3._state else local_t2p_l642_998f1173c8_3.get()
    global _linked_fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_5c1e7ab5f6, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_5c1e7ab5f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_5c1e7ab5f6 = True
    try:
        value_5 = local_t2p_l639_d53044111a_0
        value_6 = local_t2p_l640_85f8367caa_1
        value_7 = local_t2p_l641_85da2fe7a1_2
        def value_8():
            def invoke(argument0, argument1):
                return unit_de618a50001c.fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_8()
            return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422), (state, ))
        value_9 = value_8()
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, value_5, value_6, value_7, value_9, True)
        local_t2p_l643_9b82357b6d_10 = value_10
        value_12 = local_t2p_l643_9b82357b6d_10
        value_13 = value_12.tag
        value_14 = value_13 == 7
        if value_14:
            value_15 = state.global_t2p_rt_core_ts_nativeAllocators_83630____7cabd943c1
            value_15 = value_15._value if not value_15._state else value_15.get()
            value_16 = local_t2p_l643_9b82357b6d_10
            if value_16.tag != 7:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            value_18 = local_t2p_l642_998f1173c8_3
            if not isinstance(value_15, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_15.check(state._heap, value_17, 1, "t2p: invalid weak-table handle")
            value_15.set_entry(value_17, value_18)
        else:
            pass
        value_19 = local_t2p_l643_9b82357b6d_10
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e = False
def fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e(state, local_t2p_l677_94601467aa_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e"
    if not _by_value:
        local_t2p_l677_94601467aa_0 = local_t2p_l677_94601467aa_0._value if not local_t2p_l677_94601467aa_0._state else local_t2p_l677_94601467aa_0.get()
    global _linked_fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e = True
    try:
        value_2 = local_t2p_l677_94601467aa_0
        value_3 = _Cell(value_2)
        def value_4(capture0):
            def invoke(argument1, argument2, argument3):
                return unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_static_fn_88351____013b16d2bf(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_5 = capture0._value if not capture0._state else capture0.get()
                value_6 = value_5.clone() if value_5 is not None else None
                value_7 = _Cell(value_6)
                return value_4(value_7)
            return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_static_fn_88351____013b16d2bf, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_static_fn_88351____013b16d2bf), (state, capture0,))
        value_8 = value_4(value_3)
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4 = False
def fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, local_t2p_l693_291882e2f9_0, local_t2p_l694_4663863b8a_1, local_t2p_l695_c036deef79_2, local_t2p_l696_cdc11a75b6_3, local_t2p_l697_7c5a81d2ed_4, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4"
    if not _by_value:
        local_t2p_l693_291882e2f9_0 = local_t2p_l693_291882e2f9_0._value if not local_t2p_l693_291882e2f9_0._state else local_t2p_l693_291882e2f9_0.get()
        local_t2p_l694_4663863b8a_1 = local_t2p_l694_4663863b8a_1._value if not local_t2p_l694_4663863b8a_1._state else local_t2p_l694_4663863b8a_1.get()
        local_t2p_l695_c036deef79_2 = local_t2p_l695_c036deef79_2._value if not local_t2p_l695_c036deef79_2._state else local_t2p_l695_c036deef79_2.get()
        local_t2p_l696_cdc11a75b6_3 = local_t2p_l696_cdc11a75b6_3._value if not local_t2p_l696_cdc11a75b6_3._state else local_t2p_l696_cdc11a75b6_3.get()
        local_t2p_l697_7c5a81d2ed_4 = local_t2p_l697_7c5a81d2ed_4._value if not local_t2p_l697_7c5a81d2ed_4._state else local_t2p_l697_7c5a81d2ed_4.get()
    global _linked_fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4, unit_8bbb157562b1, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4 = True
    try:
        value_6 = local_t2p_l693_291882e2f9_0
        value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l693_291882e2f9_0
            value_9 = local_t2p_l694_4663863b8a_1
            value_10 = local_t2p_l695_c036deef79_2
            value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_8, value_9, value_10, True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l697_7c5a81d2ed_4
        value_13 = not (value_12)
        if value_13:
            value_14 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: this noncallable source expression needs its original callsite diagnostic", True)
            return value_14
        else:
            pass
        value_15 = local_t2p_l696_cdc11a75b6_3
        value_16 = value_15 + " is not a function"
        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16, True)
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsGetSuperProperty_91866__f8ce33ac45 = False
def fn_t2p_rt_core_ts_jsGetSuperProperty_91866__f8ce33ac45(state, local_t2p_l705_e7f5534963_0, local_t2p_l706_09657225a7_1, local_t2p_l707_808941561b_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsGetSuperProperty_91866__f8ce33ac45"
    if not _by_value:
        local_t2p_l705_e7f5534963_0 = local_t2p_l705_e7f5534963_0._value if not local_t2p_l705_e7f5534963_0._state else local_t2p_l705_e7f5534963_0.get()
        local_t2p_l706_09657225a7_1 = local_t2p_l706_09657225a7_1._value if not local_t2p_l706_09657225a7_1._state else local_t2p_l706_09657225a7_1.get()
        local_t2p_l707_808941561b_2 = local_t2p_l707_808941561b_2._value if not local_t2p_l707_808941561b_2._state else local_t2p_l707_808941561b_2.get()
    global _linked_fn_t2p_rt_core_ts_jsGetSuperProperty_91866__f8ce33ac45, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsGetSuperProperty_91866__f8ce33ac45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsGetSuperProperty_91866__f8ce33ac45 = True
    try:
        value_4 = local_t2p_l705_e7f5534963_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            value_7 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing class home object for super", True)
            return value_7
        else:
            pass
        value_8 = local_t2p_l705_e7f5534963_0
        if value_8.tag != 7:
            raise PortableFault(1, None)
        value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_9, True)
        local_t2p_l708_5e30f2c0b4_10 = value_10
        value_12 = local_t2p_l708_5e30f2c0b4_10
        value_13 = value_12.tag
        value_14 = value_13 == 1
        if value_14:
            value_15 = local_t2p_l708_5e30f2c0b4_10
            value_16 = local_t2p_l706_09657225a7_1
            value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, value_16, True)
            return value_17
        else:
            pass
        value_18 = local_t2p_l708_5e30f2c0b4_10
        value_19 = local_t2p_l706_09657225a7_1
        value_20 = local_t2p_l707_808941561b_2
        value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetFrom_37781____81ec7697a8(state, value_18, value_19, value_20, True)
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665 = False
def fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665(state, local_t2p_l721_7cc20d5e03_0, local_t2p_l722_eadf510c11_1, local_t2p_l723_b1605f31d7_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665"
    if not _by_value:
        local_t2p_l721_7cc20d5e03_0 = local_t2p_l721_7cc20d5e03_0._value if not local_t2p_l721_7cc20d5e03_0._state else local_t2p_l721_7cc20d5e03_0.get()
        local_t2p_l722_eadf510c11_1 = local_t2p_l722_eadf510c11_1._value if not local_t2p_l722_eadf510c11_1._state else local_t2p_l722_eadf510c11_1.get()
        local_t2p_l723_b1605f31d7_2 = local_t2p_l723_b1605f31d7_2._value if not local_t2p_l723_b1605f31d7_2._state else local_t2p_l723_b1605f31d7_2.get()
    global _linked_fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665, unit_232313f05355, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665 = True
    try:
        value_4 = local_t2p_l721_7cc20d5e03_0
        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_requireConstructBody_9305_ce9b454a20(state, value_4, True)
        value_6 = local_t2p_l721_7cc20d5e03_0
        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, value_6, True)
        value_8 = not (value_7)
        if value_8:
            value_9 = local_t2p_l721_7cc20d5e03_0
            value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_9, True)
            value_11 = value_10 + " is not a constructor"
            value_12 = "" + value_11
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_12, True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l723_b1605f31d7_2
        value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, value_14, True)
        value_16 = not (value_15)
        if value_16:
            value_17 = local_t2p_l723_b1605f31d7_2
            value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_17, True)
            value_19 = value_18 + " is not a constructor"
            value_20 = "" + value_19
            value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_20, True)
            return value_21
        else:
            pass
        value_22 = local_t2p_l721_7cc20d5e03_0
        value_23 = value_22.tag
        value_24 = value_23 == 7
        if value_24:
            value_25 = local_t2p_l721_7cc20d5e03_0
            if value_25.tag != 7:
                raise PortableFault(1, None)
            value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[6].get() if value_27._addressed & (1 << 6) else value_27._fields[6])
            value_29 = _storage._copy_f170232bf178d6(value_28, False)
            local_t2p_l724_f6c3da6884_29 = value_29
            value_31 = local_t2p_l724_f6c3da6884_29
            value_32 = _storage._read_tag_f170232bf178d6(value_31, None)
            value_33 = value_32 == 1
            if value_33:
                value_34 = local_t2p_l721_7cc20d5e03_0
                value_35 = local_t2p_l722_eadf510c11_1
                value_36 = local_t2p_l723_b1605f31d7_2
                value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyConstruct_252577____f5e6c20613(state, value_34, value_35, value_36, True)
                return value_37
            else:
                pass
            value_38 = local_t2p_l724_f6c3da6884_29
            value_39 = _storage._read_tag_f170232bf178d6(value_38, None)
            value_40 = value_39 == 6
            if value_40:
                value_41 = local_t2p_l724_f6c3da6884_29
                if value_41.tag != 6:
                    raise PortableFault(1, None)
                value_42 = (value_41._payload[0] if type(value_41._payload) is tuple else value_41._payload[0].get())
                value_43 = local_t2p_l724_f6c3da6884_29
                if value_43.tag != 6:
                    raise PortableFault(1, None)
                value_44 = (value_43._payload[2] if type(value_43._payload) is tuple else value_43._payload[2].get())
                value_45 = local_t2p_l722_eadf510c11_1
                value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_boundArguments_233595____e9ae2b4ee9(state, value_44, value_45, True)
                value_47 = local_t2p_l721_7cc20d5e03_0
                value_48 = local_t2p_l723_b1605f31d7_2
                value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_47, value_48, True)
                if value_49:
                    value_51 = local_t2p_l724_f6c3da6884_29
                    if value_51.tag != 6:
                        raise PortableFault(1, None)
                    value_52 = (value_51._payload[0] if type(value_51._payload) is tuple else value_51._payload[0].get())
                    value_50 = value_52
                else:
                    value_53 = local_t2p_l723_b1605f31d7_2
                    value_50 = value_53
                value_54 = fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665(state, value_42, value_46, value_50, True)
                return value_54
            else:
                pass
            value_55 = local_t2p_l724_f6c3da6884_29
            value_56 = _storage._read_tag_f170232bf178d6(value_55, None)
            value_57 = value_56 == 8
            if value_57:
                value_58 = local_t2p_l724_f6c3da6884_29
                if value_58.tag != 8:
                    raise PortableFault(1, None)
                value_59 = (value_58._payload[0] if type(value_58._payload) is tuple else value_58._payload[0].get())
                value_60 = local_t2p_l723_b1605f31d7_2
                value_61 = local_t2p_l722_eadf510c11_1
                value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_dynamicFunction_76678____366de35a19(state, value_59, value_60, value_61, True)
                return value_62
            else:
                pass
            value_63 = local_t2p_l724_f6c3da6884_29
            value_64 = _storage._read_tag_f170232bf178d6(value_63, None)
            value_65 = value_64 == 5
            if value_65:
                value_66 = local_t2p_l723_b1605f31d7_2
                value_67 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
                value_67 = value_67._value if not value_67._state else value_67.get()
                value_68 = value_67
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_68,))
                value_70 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_constructReceiver_96477___213c9bc33b(state, value_66, value_69, True)
                local_t2p_l725_4c74794d5e_70 = value_70
                value_72 = local_t2p_l721_7cc20d5e03_0
                value_73 = local_t2p_l724_f6c3da6884_29
                if value_73.tag != 5:
                    raise PortableFault(1, None)
                value_74 = (value_73._payload[0] if type(value_73._payload) is tuple else value_73._payload[0].get())
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SourceCallFrame_105218____0f8b9d040d(value_72, value_74, True, value_75)
                local_t2p_l726_e7c44aaf9c_76 = _Cell(value_76)
                value_78 = local_t2p_l726_e7c44aaf9c_76
                value_79 = value_78
                local_t2p_l727_e2574c6b2b_79 = value_79
                value_81 = local_t2p_l727_e2574c6b2b_79
                value_82 = local_t2p_l724_f6c3da6884_29
                if value_82.tag != 5:
                    raise PortableFault(1, None)
                value_83 = (value_82._payload[1] if type(value_82._payload) is tuple else value_82._payload[1].get())
                value_84 = local_t2p_l723_b1605f31d7_2
                value_85 = local_t2p_l725_4c74794d5e_70
                value_86 = local_t2p_l722_eadf510c11_1
                value_87 = unit_232313f05355.fn_t2p_rt_core_ts_invokeSource_105653____b2079a794a(state, value_81, value_83, value_84, value_85, value_86, True)
                value_88 = local_t2p_l727_e2574c6b2b_79
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88._value if not value_88._state else value_88.get()
                value_90 = (value_89._fields[3].get() if value_89._addressed & (1 << 3) else value_89._fields[3])
                value_91 = value_90.tag
                value_92 = value_91 == 7
                if value_92:
                    value_94 = local_t2p_l727_e2574c6b2b_79
                    if value_94 is None:
                        raise PortableFault(1, None)
                    value_95 = value_94._value if not value_94._state else value_94.get()
                    value_96 = (value_95._fields[3].get() if value_95._addressed & (1 << 3) else value_95._fields[3])
                    value_93 = value_96
                else:
                    value_97 = local_t2p_l725_4c74794d5e_70
                    value_93 = value_97
                return value_93
            else:
                pass
            value_98 = local_t2p_l724_f6c3da6884_29
            value_99 = _storage._read_tag_f170232bf178d6(value_98, None)
            value_100 = value_99 == 10
            if value_100:
                value_101 = state.global_t2p_rt_core_ts_nativeAllocators_83630____7cabd943c1
                value_101 = value_101._value if not value_101._state else value_101.get()
                value_102 = local_t2p_l721_7cc20d5e03_0
                if value_102.tag != 7:
                    raise PortableFault(1, None)
                value_103 = (value_102._payload[0] if type(value_102._payload) is tuple else value_102._payload[0].get())
                if not isinstance(value_101, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_101.check(state._heap, value_103, 1, "t2p: invalid weak-table handle")
                value_104 = id(value_103) in value_101.entries
                if value_104:
                    value_105 = state.global_t2p_rt_core_ts_nativeAllocators_83630____7cabd943c1
                    value_105 = value_105._value if not value_105._state else value_105.get()
                    value_106 = local_t2p_l721_7cc20d5e03_0
                    if value_106.tag != 7:
                        raise PortableFault(1, None)
                    value_107 = (value_106._payload[0] if type(value_106._payload) is tuple else value_106._payload[0].get())
                    def value_108():
                        def invoke(argument0, argument1):
                            return unit_de618a50001c.fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422(state, _Cell(argument0), _Cell(argument1))
                        def clone():
                            return value_108()
                        return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422), (state, ))
                    value_109 = value_108()
                    if not isinstance(value_105, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_105.check(state._heap, value_107, 1, "t2p: invalid weak-table handle")
                    value_110 = value_105.entries.get(id(value_107))
                    if value_110 is None:
                        value_111 = value_109
                    else:
                        value_111 = value_110[1]
                    value_112 = value_111
                    local_t2p_l728_caa1846780_112 = value_112
                    value_114 = local_t2p_l728_caa1846780_112
                    value_115 = local_t2p_l723_b1605f31d7_2
                    value_116 = local_t2p_l722_eadf510c11_1
                    if value_114 is None:
                        raise PortableFault(1, None)
                    value_117 = value_114.invoke(value_115, value_116)
                    return value_117
                else:
                    pass
                value_118 = local_t2p_l721_7cc20d5e03_0
                value_119 = state.global_t2p_rt_core_ts_objectGlobalCache_15008___2e7446a37a
                value_119 = value_119._value if not value_119._state else value_119.get()
                value_120 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_118, value_119, True)
                value_121 = value_120
                if value_120:
                    value_122 = local_t2p_l723_b1605f31d7_2
                    value_123 = local_t2p_l721_7cc20d5e03_0
                    value_124 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_122, value_123, True)
                    value_121 = value_124
                if value_121:
                    value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_126 = _Cell(value_125)
                    value_127 = local_t2p_l722_eadf510c11_1
                    value_128 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_126, value_127, True)
                    return value_128
                else:
                    pass
                value_129 = local_t2p_l723_b1605f31d7_2
                value_130 = local_t2p_l722_eadf510c11_1
                value_131 = local_t2p_l724_f6c3da6884_29
                if value_131.tag != 10:
                    raise PortableFault(1, None)
                value_132 = (value_131._payload[2] if type(value_131._payload) is tuple else value_131._payload[2].get())
                value_133 = local_t2p_l721_7cc20d5e03_0
                value_134 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_nativeConstructPrototype__1325fb1d21(state, value_133, True)
                value_135 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_constructWith_96715____ffd6ef6c78(state, value_129, value_130, value_132, value_134, True)
                return value_135
            else:
                pass
            value_136 = local_t2p_l724_f6c3da6884_29
            value_137 = _storage._read_tag_f170232bf178d6(value_136, None)
            value_138 = value_137 == 11
            if value_138:
                value_139 = local_t2p_l721_7cc20d5e03_0
                value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1(state, value_139, True)
                value_141 = state.global_t2p_rt_core_ts_sourceDerivedClasses_8620_8b8f53a77c
                value_141 = value_141._value if not value_141._state else value_141.get()
                value_142 = local_t2p_l721_7cc20d5e03_0
                if value_142.tag != 7:
                    raise PortableFault(1, None)
                value_143 = (value_142._payload[0] if type(value_142._payload) is tuple else value_142._payload[0].get())
                if not isinstance(value_141, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_141.check(state._heap, value_143, 1, "t2p: invalid weak-table handle")
                value_144 = id(value_143) in value_141.entries
                if value_144:
                    value_145 = local_t2p_l723_b1605f31d7_2
                    value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireDerivedPrototype_8_4242a1dd95(state, value_145, True)
                else:
                    pass
                value_147 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
                value_147 = value_147._value if not value_147._state else value_147.get()
                value_148 = value_147
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_148,))
                local_t2p_l729_b24802e782_149 = _Cell(value_149)
                value_151 = local_t2p_l721_7cc20d5e03_0
                value_152 = state.global_t2p_rt_core_ts_errorClassCache_14561____9d500e96cb
                value_152 = value_152._value if not value_152._state else value_152.get()
                value_153 = _storage._equal_e18b50ad06c684(value_151, value_152)
                value_154 = value_153
                if not value_153:
                    value_155 = local_t2p_l721_7cc20d5e03_0
                    value_156 = state.global_t2p_rt_core_ts_typeErrorClassCache_14614_11f3d19486
                    value_156 = value_156._value if not value_156._state else value_156.get()
                    value_157 = _storage._equal_e18b50ad06c684(value_155, value_156)
                    value_154 = value_157
                value_158 = value_154
                if not value_154:
                    value_159 = local_t2p_l721_7cc20d5e03_0
                    value_160 = state.global_t2p_rt_core_ts_rangeErrorClassCache_1467_da792dce35
                    value_160 = value_160._value if not value_160._state else value_160.get()
                    value_161 = _storage._equal_e18b50ad06c684(value_159, value_160)
                    value_158 = value_161
                value_162 = value_158
                if not value_158:
                    value_163 = local_t2p_l721_7cc20d5e03_0
                    value_164 = state.global_t2p_rt_core_ts_syntaxErrorClassCache_147_360e282f8e
                    value_164 = value_164._value if not value_164._state else value_164.get()
                    value_165 = _storage._equal_e18b50ad06c684(value_163, value_164)
                    value_162 = value_165
                value_166 = value_162
                if not value_162:
                    value_167 = local_t2p_l721_7cc20d5e03_0
                    value_168 = state.global_t2p_rt_core_ts_referenceErrorClassCache__996e475019
                    value_168 = value_168._value if not value_168._state else value_168.get()
                    value_169 = _storage._equal_e18b50ad06c684(value_167, value_168)
                    value_166 = value_169
                value_170 = value_166
                if not value_166:
                    value_171 = local_t2p_l721_7cc20d5e03_0
                    value_172 = state.global_t2p_rt_core_ts_mapClassCache_14906____ac5f533b23
                    value_172 = value_172._value if not value_172._state else value_172.get()
                    value_173 = _storage._equal_e18b50ad06c684(value_171, value_172)
                    value_170 = value_173
                value_174 = value_170
                if not value_170:
                    value_175 = local_t2p_l721_7cc20d5e03_0
                    value_176 = state.global_t2p_rt_core_ts_setClassCache_14957____01f8b970d4
                    value_176 = value_176._value if not value_176._state else value_176.get()
                    value_177 = _storage._equal_e18b50ad06c684(value_175, value_176)
                    value_174 = value_177
                if value_174:
                    value_178 = local_t2p_l721_7cc20d5e03_0
                    value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_178, "prototype", True)
                    local_t2p_l729_b24802e782_149._value = value_179
                    local_t2p_l729_b24802e782_149._state = 0
                else:
                    pass
                value_180 = local_t2p_l723_b1605f31d7_2
                value_181 = local_t2p_l729_b24802e782_149._value if not local_t2p_l729_b24802e782_149._state else local_t2p_l729_b24802e782_149.get()
                value_182 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_constructReceiver_96477___213c9bc33b(state, value_180, value_181, True)
                local_t2p_l730_a369769739_182 = value_182
                value_184 = local_t2p_l724_f6c3da6884_29
                if value_184.tag != 11:
                    raise PortableFault(1, None)
                value_185 = (value_184._payload[1] if type(value_184._payload) is tuple else value_184._payload[1].get())
                value_186 = local_t2p_l730_a369769739_182
                value_187 = local_t2p_l722_eadf510c11_1
                value_188 = local_t2p_l723_b1605f31d7_2
                if value_185 is None:
                    raise PortableFault(1, None)
                value_189 = value_185.invoke(value_186, value_187, value_188)
                local_t2p_l731_e461b371ea_189 = value_189
                value_191 = local_t2p_l731_e461b371ea_189
                value_192 = value_191.tag
                value_193 = value_192 == 7
                if value_193:
                    value_195 = local_t2p_l731_e461b371ea_189
                    value_194 = value_195
                else:
                    value_196 = local_t2p_l730_a369769739_182
                    value_194 = value_196
                return value_194
            else:
                pass
        else:
            pass
        value_197 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing constructor implementation", True)
        return value_197
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsErrorInitialize_104107__f689a5039a = False
def fn_t2p_rt_core_ts_jsErrorInitialize_104107__f689a5039a(state, local_t2p_l794_27b0d47a26_0, local_t2p_l795_04ea3e215e_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsErrorInitialize_104107__f689a5039a"
    if not _by_value:
        local_t2p_l794_27b0d47a26_0 = local_t2p_l794_27b0d47a26_0._value if not local_t2p_l794_27b0d47a26_0._state else local_t2p_l794_27b0d47a26_0.get()
        local_t2p_l795_04ea3e215e_1 = local_t2p_l795_04ea3e215e_1._value if not local_t2p_l795_04ea3e215e_1._state else local_t2p_l795_04ea3e215e_1.get()
    global _linked_fn_t2p_rt_core_ts_jsErrorInitialize_104107__f689a5039a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsErrorInitialize_104107__f689a5039a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsErrorInitialize_104107__f689a5039a = True
    try:
        value_3 = local_t2p_l794_27b0d47a26_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = local_t2p_l794_27b0d47a26_0
            return value_6
        else:
            pass
        value_7 = None
        try:
            value_9 = local_t2p_l794_27b0d47a26_0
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
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(12, ())
        if value_7 is not None:
            raise value_7
        value_8._cell(6).value = _storage._store_f170232bf178d6(value_8._cell(6).value, value_13)
        value_14 = local_t2p_l795_04ea3e215e_1
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        local_t2p_l796_5bc983b448_15 = value_15
        value_17 = local_t2p_l796_5bc983b448_15
        value_18 = value_17.tag
        value_19 = value_18 != 0
        if value_19:
            value_20 = local_t2p_l794_27b0d47a26_0
            if value_20.tag != 7:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
            value_22 = local_t2p_l796_5bc983b448_15
            value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_22, True)
            value_24 = value_23
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_21, "message", value_25, False, True, True, True)
        else:
            pass
        value_27 = local_t2p_l795_04ea3e215e_1
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_27, 1.0, True)
        local_t2p_l797_4bfa0013d6_28 = value_28
        value_30 = local_t2p_l797_4bfa0013d6_28
        value_31 = value_30.tag
        value_32 = value_31 == 7
        value_33 = value_32
        if value_32:
            value_34 = local_t2p_l797_4bfa0013d6_28
            value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_34, "cause", True)
            value_33 = value_35
        if value_33:
            value_36 = local_t2p_l794_27b0d47a26_0
            if value_36.tag != 7:
                raise PortableFault(1, None)
            value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
            value_38 = local_t2p_l797_4bfa0013d6_28
            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "cause", True)
            value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_37, "cause", value_39, False, True, True, True)
        else:
            pass
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_captureFrames_106220____d7dfb63ac1 = False
def fn_t2p_rt_core_ts_captureFrames_106220____d7dfb63ac1(state, local_t2p_l806_16615175a1_0, local_t2p_l807_11a7516021_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_captureFrames_106220____d7dfb63ac1"
    if not _by_value:
        local_t2p_l806_16615175a1_0 = local_t2p_l806_16615175a1_0._value if not local_t2p_l806_16615175a1_0._state else local_t2p_l806_16615175a1_0.get()
        local_t2p_l807_11a7516021_1 = local_t2p_l807_11a7516021_1._value if not local_t2p_l807_11a7516021_1._state else local_t2p_l807_11a7516021_1.get()
    global _linked_fn_t2p_rt_core_ts_captureFrames_106220____d7dfb63ac1, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_captureFrames_106220____d7dfb63ac1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_captureFrames_106220____d7dfb63ac1 = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l808_fcfd6368a8_3 = _Cell(value_3)
        value_5 = local_t2p_l808_fcfd6368a8_3
        value_6 = value_5
        local_t2p_l809_89e6ac0d34_6 = value_6
        value_8 = local_t2p_l807_11a7516021_1
        value_9 = value_8 >= 1.0
        value_10 = not (value_9)
        if value_10:
            value_11 = local_t2p_l809_89e6ac0d34_6
            return value_11
        else:
            pass
        value_12 = state.global_t2p_rt_core_ts_sourceCallFrames_105378___39d09d3b5f
        value_12 = value_12._value if not value_12._state else value_12.get()
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = len(value_13.cells)
        value_15 = int(value_14) & ((1 << 64) - 1)
        value_16 = float(value_15)
        value_17 = value_16 - 1.0
        local_t2p_l810_81e3dd0f30_17 = value_17
        value_19 = local_t2p_l806_16615175a1_0
        value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_19, True)
        if value_20:
            while True:
                value_21 = local_t2p_l810_81e3dd0f30_17
                value_22 = value_21 >= 0.0
                value_23 = value_22
                if value_22:
                    value_24 = state.global_t2p_rt_core_ts_sourceCallFrames_105378___39d09d3b5f
                    value_24 = value_24._value if not value_24._state else value_24.get()
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24._value if not value_24._state else value_24.get()
                    value_26 = local_t2p_l810_81e3dd0f30_17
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
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                    value_32 = local_t2p_l806_16615175a1_0
                    value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_31, value_32, True)
                    value_34 = not (value_33)
                    value_23 = value_34
                value_35 = value_23
                if not value_35:
                    break
                try:
                    value_36 = local_t2p_l810_81e3dd0f30_17
                    value_37 = value_36 - 1.0
                    local_t2p_l810_81e3dd0f30_17 = value_37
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
            value_38 = local_t2p_l810_81e3dd0f30_17
            value_39 = value_38 - 1.0
            local_t2p_l810_81e3dd0f30_17 = value_39
        else:
            pass
        while True:
            value_40 = local_t2p_l810_81e3dd0f30_17
            value_41 = value_40 >= 0.0
            value_42 = value_41
            if value_41:
                value_43 = local_t2p_l809_89e6ac0d34_6
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43._value if not value_43._state else value_43.get()
                value_45 = len(value_44.cells)
                value_46 = int(value_45) & ((1 << 64) - 1)
                value_47 = float(value_46)
                value_48 = value_47 + 1.0
                value_49 = local_t2p_l807_11a7516021_1
                value_50 = value_48 <= value_49
                value_42 = value_50
            value_51 = value_42
            if not value_51:
                break
            try:
                value_52 = state.global_t2p_rt_core_ts_sourceCallFrames_105378___39d09d3b5f
                value_52 = value_52._value if not value_52._state else value_52.get()
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = local_t2p_l810_81e3dd0f30_17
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
                local_t2p_l811_dbc73851c1_57 = value_57
                value_59 = local_t2p_l809_89e6ac0d34_6
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = local_t2p_l811_dbc73851c1_57
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61._value if not value_61._state else value_61.get()
                value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                value_64 = local_t2p_l811_dbc73851c1_57
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = (value_65._fields[2].get() if value_65._addressed & (1 << 2) else value_65._fields[2])
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_CapturedFrame_105318____311b205354(value_63, value_66)
                local_t2p_l812_8be75d12a9_67 = _Cell(value_67)
                value_69 = local_t2p_l812_8be75d12a9_67
                value_70 = value_69
                value_71 = value_60.capacity
                try:
                    value_60.cells.append(_Cell(value_70))
                    value_72 = len(value_60.cells)
                    value_60.capacity = value_71 if value_72 <= value_71 else max(value_72, max(1, value_71 * 2))
                    if value_60.capacity != value_71:
                        value_60.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_73 = local_t2p_l810_81e3dd0f30_17
                value_74 = value_73 - 1.0
                local_t2p_l810_81e3dd0f30_17 = value_74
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
        value_75 = local_t2p_l809_89e6ac0d34_6
        return value_75
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10 = False
def fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state):
    "Generated function: fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10"
    global _linked_fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10 = True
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
            value_6 = value_5.invoke("RangeError")
            return value_6
        else:
            pass
        value_7 = state.global_t2p_rt_core_ts_rangeErrorClassCache_1467_da792dce35
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = value_7.tag
        value_9 = value_8 == 0
        if value_9:
            value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb(state, "RangeError", True)
            state.global_t2p_rt_core_ts_rangeErrorClassCache_1467_da792dce35.value = value_10
        else:
            pass
        value_11 = state.global_t2p_rt_core_ts_rangeErrorClassCache_1467_da792dce35
        value_11 = value_11._value if not value_11._state else value_11.get()
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsReferenceErrorClass_114_73c2720ca3 = False
def fn_t2p_rt_core_ts_jsReferenceErrorClass_114_73c2720ca3(state):
    "Generated function: fn_t2p_rt_core_ts_jsReferenceErrorClass_114_73c2720ca3"
    global _linked_fn_t2p_rt_core_ts_jsReferenceErrorClass_114_73c2720ca3, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsReferenceErrorClass_114_73c2720ca3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsReferenceErrorClass_114_73c2720ca3 = True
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
            value_6 = value_5.invoke("ReferenceError")
            return value_6
        else:
            pass
        value_7 = state.global_t2p_rt_core_ts_referenceErrorClassCache__996e475019
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = value_7.tag
        value_9 = value_8 == 0
        if value_9:
            value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb(state, "ReferenceError", True)
            state.global_t2p_rt_core_ts_referenceErrorClassCache__996e475019.value = value_10
        else:
            pass
        value_11 = state.global_t2p_rt_core_ts_referenceErrorClassCache__996e475019
        value_11 = value_11._value if not value_11._state else value_11.get()
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, local_t2p_l873_0f0d041dcc_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe"
    if not _by_value:
        local_t2p_l873_0f0d041dcc_0 = local_t2p_l873_0f0d041dcc_0._value if not local_t2p_l873_0f0d041dcc_0._state else local_t2p_l873_0f0d041dcc_0.get()
    try:
        value_2 = local_t2p_l873_0f0d041dcc_0
        raise PortableFault(1, value_2)
        return None
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSymbolGlobal_122939____db22e16a66 = False
def fn_t2p_rt_core_ts_jsSymbolGlobal_122939____db22e16a66(state):
    "Generated function: fn_t2p_rt_core_ts_jsSymbolGlobal_122939____db22e16a66"
    global _linked_fn_t2p_rt_core_ts_jsSymbolGlobal_122939____db22e16a66, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsSymbolGlobal_122939____db22e16a66:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsSymbolGlobal_122939____db22e16a66 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_symbolGlobalCache_116439__0266787ff3
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return unit_de618a50001c.fn_t2p_rt_core_ts_symbolCall_120790____452e4679af(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_symbolCall_120790____452e4679af, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_symbolCall_120790____452e4679af), (state, ))
            value_5 = value_4()
            value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "Symbol", 0.0, value_5, True)
            local_t2p_l927_7bd715d3ff_6 = value_6
            value_8 = local_t2p_l927_7bd715d3ff_6
            state.global_t2p_rt_core_ts_symbolGlobalCache_116439__0266787ff3.value = value_8
            value_9 = local_t2p_l927_7bd715d3ff_6
            value_10 = value_9.tag
            value_11 = value_10 == 7
            if value_11:
                value_12 = local_t2p_l927_7bd715d3ff_6
                if value_12.tag != 7:
                    raise PortableFault(1, None)
                value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
                def value_14():
                    def invoke(argument0, argument1):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_14()
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda), (state, ))
                value_15 = value_14()
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "for", 1.0, value_15, True)
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_13, "for", value_16, False, True, True, True)
                value_18 = local_t2p_l927_7bd715d3ff_6
                if value_18.tag != 7:
                    raise PortableFault(1, None)
                value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
                def value_20():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_20()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663), (state, ))
                value_21 = value_20()
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "keyFor", 1.0, value_21, True)
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_19, "keyFor", value_22, False, True, True, True)
                value_24 = local_t2p_l927_7bd715d3ff_6
                if value_24.tag != 7:
                    raise PortableFault(1, None)
                value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
                value_26 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558
                value_26 = value_26._value if not value_26._state else value_26.get()
                value_27 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_26, True)
                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_25, "prototype", value_27, False, False, False, True)
                value_29 = [_Cell(item) for item in ("asyncIterator", "hasInstance", "isConcatSpreadable", "iterator", "match", "matchAll", "replace", "search", "species", "split", "toPrimitive", "toStringTag", "unscopables", "dispose", "asyncDispose",)]
                value_30 = _Vector(value_29, 15)
                local_t2p_l928_9ea648a8e3_30 = _Cell(value_30)
                value_32 = local_t2p_l928_9ea648a8e3_30
                value_33 = value_32
                local_t2p_l929_04d031ed53_33 = value_33
                local_t2p_l930_8fc8a77fd2_34 = 0.0
                while True:
                    value_36 = local_t2p_l930_8fc8a77fd2_34
                    value_37 = local_t2p_l929_04d031ed53_33
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = len(value_38.cells)
                    value_40 = int(value_39) & ((1 << 64) - 1)
                    value_41 = float(value_40)
                    value_42 = value_36 < value_41
                    value_43 = value_42
                    if not value_43:
                        break
                    try:
                        value_44 = local_t2p_l927_7bd715d3ff_6
                        if value_44.tag != 7:
                            raise PortableFault(1, None)
                        value_45 = (value_44._payload[0] if type(value_44._payload) is tuple else value_44._payload[0].get())
                        value_46 = local_t2p_l929_04d031ed53_33
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46._value if not value_46._state else value_46.get()
                        value_48 = local_t2p_l930_8fc8a77fd2_34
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
                        value_51 = value_47.cells[value_50]
                        value_51 = value_51._value if not value_51._state else value_51.get()
                        value_52 = local_t2p_l929_04d031ed53_33
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52._value if not value_52._state else value_52.get()
                        value_54 = local_t2p_l930_8fc8a77fd2_34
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
                        value_58 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_57, True)
                        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_45, value_51, value_58, False, False, False, True)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_60 = local_t2p_l930_8fc8a77fd2_34
                        value_61 = value_60 + 1.0
                        local_t2p_l930_8fc8a77fd2_34 = value_61
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_62 = local_t2p_l927_7bd715d3ff_6
                if value_62.tag != 7:
                    raise PortableFault(1, None)
                value_63 = (value_62._payload[0] if type(value_62._payload) is tuple else value_62._payload[0].get())
                value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_63, "Symbol", True)
            else:
                pass
            value_65 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558
            value_65 = value_65._value if not value_65._state else value_65.get()
            value_66 = local_t2p_l927_7bd715d3ff_6
            value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_65, "constructor", value_66, False, True, True, True)
            value_68 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558
            value_68 = value_68._value if not value_68._state else value_68.get()
            def value_69():
                def invoke(argument0, argument1):
                    return unit_232313f05355.fn_t2p_rt_core_ts_symbolToString_122493____0d7c9c59eb(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_69()
                return _Function(unit_232313f05355.fn_t2p_rt_core_ts_symbolToString_122493____0d7c9c59eb, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_symbolToString_122493____0d7c9c59eb), (state, ))
            value_70 = value_69()
            value_71 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "toString", 0.0, value_70, True)
            value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_68, "toString", value_71, False, True, True, True)
            value_73 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558
            value_73 = value_73._value if not value_73._state else value_73.get()
            def value_74():
                def invoke(argument0, argument1):
                    return unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolValueOf_122268____65b9035d3b(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_74()
                return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolValueOf_122268____65b9035d3b, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolValueOf_122268____65b9035d3b), (state, ))
            value_75 = value_74()
            value_76 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "valueOf", 0.0, value_75, True)
            value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_73, "valueOf", value_76, False, True, True, True)
            value_78 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558
            value_78 = value_78._value if not value_78._state else value_78.get()
            def value_79():
                def invoke(argument0, argument1):
                    return unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolDescription_122695__d847a2a1c7(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_79()
                return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolDescription_122695__d847a2a1c7, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolDescription_122695__d847a2a1c7), (state, ))
            value_80 = value_79()
            value_81 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get description", 0.0, value_80, True)
            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_83 = fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_78, "description", value_81, value_82, False, True)
            value_84 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558
            value_84 = value_84._value if not value_84._state else value_84.get()
            value_85 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toPrimitive", True)
            def value_86():
                def invoke(argument0, argument1):
                    return unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolToPrimitive_122372__25714cfc56(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_86()
                return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolToPrimitive_122372__25714cfc56, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolToPrimitive_122372__25714cfc56), (state, ))
            value_87 = value_86()
            value_88 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "[Symbol.toPrimitive]", 1.0, value_87, True)
            value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_84, value_85, value_88, False, False, True, True)
            value_90 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558
            value_90 = value_90._value if not value_90._state else value_90.get()
            value_91 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
            value_92 = "Symbol"
            value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
            value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_90, value_91, value_93, False, False, True, True)
            value_95 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558
            value_95 = value_95._value if not value_95._state else value_95.get()
            value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_95, "Symbol.prototype", True)
        else:
            pass
        value_97 = state.global_t2p_rt_core_ts_symbolGlobalCache_116439__0266787ff3
        value_97 = value_97._value if not value_97._state else value_97.get()
        return value_97
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_reflectGet_132981____65899318ce = False
def fn_t2p_rt_core_ts_reflectGet_132981____65899318ce(state, local_t2p_l1011_0b8148a55f_0, local_t2p_l1012_d9641f60b9_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_reflectGet_132981____65899318ce"
    if not _by_value:
        local_t2p_l1012_d9641f60b9_1 = local_t2p_l1012_d9641f60b9_1._value if not local_t2p_l1012_d9641f60b9_1._state else local_t2p_l1012_d9641f60b9_1.get()
    global _linked_fn_t2p_rt_core_ts_reflectGet_132981____65899318ce, unit_51fda80c043a, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_reflectGet_132981____65899318ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_reflectGet_132981____65899318ce = True
    try:
        value_3 = local_t2p_l1012_d9641f60b9_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l1013_78f7c393d1_4 = value_4
        value_6 = local_t2p_l1013_78f7c393d1_4
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Reflect.get called on non-object", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l1012_d9641f60b9_1
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_11, True)
        local_t2p_l1014_c613cca9a6_12 = value_12
        value_14 = local_t2p_l1013_78f7c393d1_4
        value_15 = local_t2p_l1014_c613cca9a6_12
        value_16 = local_t2p_l1012_d9641f60b9_1
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = len(value_17.cells)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = float(value_19)
        value_21 = value_20 < 3.0
        if value_21:
            value_23 = local_t2p_l1013_78f7c393d1_4
            value_22 = value_23
        else:
            value_24 = local_t2p_l1012_d9641f60b9_1
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = 2.0
            if math.isnan(value_26):
                value_26 = 0
            elif math.isinf(value_26):
                value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
            else:
                value_26 = int(value_26)
            value_27 = int(value_26) & ((1 << 64) - 1)
            if value_27 < 0 or value_27 >= len(value_25.cells):
                raise PortableFault(1, None)
            value_28 = value_25.cells[value_27]
            value_28 = value_28._value if not value_28._state else value_28.get()
            value_22 = value_28
        value_29 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_14, value_15, value_22, True)
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsToNumberChecked_133974__fc8aea5979(state, local_t2p_l1017_9476119c8e_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToNumberChecked_133974__fc8aea5979"
    if not _by_value:
        local_t2p_l1017_9476119c8e_0 = local_t2p_l1017_9476119c8e_0._value if not local_t2p_l1017_9476119c8e_0._state else local_t2p_l1017_9476119c8e_0.get()
    try:
        value_2 = local_t2p_l1017_9476119c8e_0
        value_3 = value_2.tag
        value_4 = value_3 == 3
        if value_4:
            value_5 = local_t2p_l1017_9476119c8e_0
            if value_5.tag != 3:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            return value_6
        else:
            pass
        value_7 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: a value the compiler types as number is not a number", True)
        return 0.0
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsToBooleanChecked_134341_1f2854ac4d(state, local_t2p_l1019_ac9ed1027f_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsToBooleanChecked_134341_1f2854ac4d"
    if not _by_value:
        local_t2p_l1019_ac9ed1027f_0 = local_t2p_l1019_ac9ed1027f_0._value if not local_t2p_l1019_ac9ed1027f_0._state else local_t2p_l1019_ac9ed1027f_0.get()
    try:
        value_2 = local_t2p_l1019_ac9ed1027f_0
        value_3 = value_2.tag
        value_4 = value_3 == 2
        if value_4:
            value_5 = local_t2p_l1019_ac9ed1027f_0
            if value_5.tag != 2:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            return value_6
        else:
            pass
        value_7 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: a value the compiler types as boolean is not a boolean", True)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintMultiplySigned_1507_a63322ff75 = False
def fn_t2p_rt_core_ts_bigintMultiplySigned_1507_a63322ff75(state, local_t2p_l1161_eed74e8b28_0, local_t2p_l1162_e6a8369cc0_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_bigintMultiplySigned_1507_a63322ff75"
    if not _by_value:
        local_t2p_l1161_eed74e8b28_0 = local_t2p_l1161_eed74e8b28_0._value if not local_t2p_l1161_eed74e8b28_0._state else local_t2p_l1161_eed74e8b28_0.get()
        local_t2p_l1162_e6a8369cc0_1 = local_t2p_l1162_e6a8369cc0_1._value if not local_t2p_l1162_e6a8369cc0_1._state else local_t2p_l1162_e6a8369cc0_1.get()
    global _linked_fn_t2p_rt_core_ts_bigintMultiplySigned_1507_a63322ff75, unit_524762336638, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_bigintMultiplySigned_1507_a63322ff75:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_bigintMultiplySigned_1507_a63322ff75 = True
    try:
        value_3 = local_t2p_l1161_eed74e8b28_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = len(value_6.cells)
        value_8 = int(value_7) & ((1 << 64) - 1)
        value_9 = float(value_8)
        value_10 = value_9 == 0.0
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l1162_e6a8369cc0_1
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_18 == 0.0
            value_11 = value_19
        if value_11:
            value_20 = _Vector([], 0)
            local_t2p_l1163_0385e4fdb4_20 = _Cell(value_20)
            value_22 = local_t2p_l1163_0385e4fdb4_20
            value_23 = value_22
            value_24 = unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(False, value_23)
            local_t2p_l1164_4b9bf41520_24 = _Cell(value_24)
            value_26 = local_t2p_l1164_4b9bf41520_24
            value_27 = value_26
            return value_27
        else:
            pass
        value_28 = local_t2p_l1161_eed74e8b28_0
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_digits64_149884____3f83515717(state, value_30, True)
        value_32 = local_t2p_l1162_e6a8369cc0_1
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_digits64_149884____3f83515717(state, value_34, True)
        value_36 = value_31 + value_35
        value_37 = state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__1f5d2e0577
        value_37 = value_37._value if not value_37._state else value_37.get()
        value_38 = value_36 > value_37
        if value_38:
            value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37(state)
            value_40 = local_t2p_l1161_eed74e8b28_0
            return value_40
        else:
            pass
        value_41 = local_t2p_l1161_eed74e8b28_0
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
        value_44 = local_t2p_l1162_e6a8369cc0_1
        if value_44 is None:
            raise PortableFault(1, None)
        value_45 = value_44._value if not value_44._state else value_44.get()
        value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
        value_47 = value_43 != value_46
        value_48 = local_t2p_l1161_eed74e8b28_0
        if value_48 is None:
            raise PortableFault(1, None)
        value_49 = value_48._value if not value_48._state else value_48.get()
        value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
        value_51 = local_t2p_l1162_e6a8369cc0_1
        if value_51 is None:
            raise PortableFault(1, None)
        value_52 = value_51._value if not value_51._state else value_51.get()
        value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
        value_54 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magMul_4072____153c3d16bc(state, value_50, value_53, True)
        value_55 = unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(value_47, value_54)
        local_t2p_l1165_8bd52573a1_55 = _Cell(value_55)
        value_57 = local_t2p_l1165_8bd52573a1_55
        value_58 = value_57
        return value_58
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a = False
def fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, local_t2p_l1251_5e5d7c8318_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a"
    if not _by_value:
        local_t2p_l1251_5e5d7c8318_0 = local_t2p_l1251_5e5d7c8318_0._value if not local_t2p_l1251_5e5d7c8318_0._state else local_t2p_l1251_5e5d7c8318_0.get()
    global _linked_fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a, unit_4d89f1d7a209, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a = True
    try:
        value_2 = local_t2p_l1251_5e5d7c8318_0
        value_3 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_2, "string", True)
        local_t2p_l1252_ccf57baf2e_3 = value_3
        value_5 = local_t2p_l1252_ccf57baf2e_3
        value_6 = value_5.tag
        value_7 = value_6 == 5
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l1252_ccf57baf2e_3
            value_10 = value_9.tag
            value_11 = value_10 == 4
            value_8 = value_11
        if value_8:
            value_12 = local_t2p_l1252_ccf57baf2e_3
            return value_12
        else:
            pass
        value_13 = local_t2p_l1252_ccf57baf2e_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_13, True)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8 = False
def fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, local_t2p_l1276_43936b19d9_0, local_t2p_l1277_94638e1996_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8"
    if not _by_value:
        local_t2p_l1276_43936b19d9_0 = local_t2p_l1276_43936b19d9_0._value if not local_t2p_l1276_43936b19d9_0._state else local_t2p_l1276_43936b19d9_0.get()
        local_t2p_l1277_94638e1996_1 = local_t2p_l1277_94638e1996_1._value if not local_t2p_l1277_94638e1996_1._state else local_t2p_l1277_94638e1996_1.get()
    global _linked_fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8 = True
    try:
        value_3 = local_t2p_l1276_43936b19d9_0
        value_4 = value_3.tag
        value_5 = value_4 == 5
        if value_5:
            value_6 = local_t2p_l1276_43936b19d9_0
            if value_6.tag != 5:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300(state, value_7, True)
            return value_8
        else:
            pass
        value_9 = local_t2p_l1276_43936b19d9_0
        value_10 = local_t2p_l1277_94638e1996_1
        value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_9, value_10, True)
        value_12 = value_11.encode('utf-16-le')
        def value_13(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_14 = value_13(value_12)
        local_t2p_l1278_68996767a6_14 = _Cell(value_14)
        value_16 = local_t2p_l1278_68996767a6_14
        value_17 = value_16
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, local_t2p_l1293_d1227a5353_0, local_t2p_l1294_54ab7f0ac5_1, local_t2p_l1295_bfe53dcffb_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c"
    if not _by_value:
        local_t2p_l1293_d1227a5353_0 = local_t2p_l1293_d1227a5353_0._value if not local_t2p_l1293_d1227a5353_0._state else local_t2p_l1293_d1227a5353_0.get()
        local_t2p_l1294_54ab7f0ac5_1 = local_t2p_l1294_54ab7f0ac5_1._value if not local_t2p_l1294_54ab7f0ac5_1._state else local_t2p_l1294_54ab7f0ac5_1.get()
        local_t2p_l1295_bfe53dcffb_2 = local_t2p_l1295_bfe53dcffb_2._value if not local_t2p_l1295_bfe53dcffb_2._state else local_t2p_l1295_bfe53dcffb_2.get()
    try:
        value_4 = local_t2p_l1293_d1227a5353_0
        value_5 = local_t2p_l1294_54ab7f0ac5_1
        value_6 = value_4 < value_5
        if value_6:
            value_7 = local_t2p_l1294_54ab7f0ac5_1
            return value_7
        else:
            pass
        value_8 = local_t2p_l1293_d1227a5353_0
        value_9 = local_t2p_l1295_bfe53dcffb_2
        value_10 = value_8 > value_9
        if value_10:
            value_11 = local_t2p_l1295_bfe53dcffb_2
            return value_11
        else:
            pass
        value_12 = local_t2p_l1293_d1227a5353_0
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e = False
def fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e(state, local_t2p_l1387_105cce1737_0, local_t2p_l1388_4c3a0f93fa_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e"
    if not _by_value:
        local_t2p_l1387_105cce1737_0 = local_t2p_l1387_105cce1737_0._value if not local_t2p_l1387_105cce1737_0._state else local_t2p_l1387_105cce1737_0.get()
    global _linked_fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e = True
    try:
        value_3 = local_t2p_l1387_105cce1737_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20(state, value_3, "trimEnd", False, True, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794 = False
def fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794(state, local_t2p_l1558_54aa10e485_0, local_t2p_l1559_4bd30f882e_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794"
    if not _by_value:
        local_t2p_l1558_54aa10e485_0 = local_t2p_l1558_54aa10e485_0._value if not local_t2p_l1558_54aa10e485_0._state else local_t2p_l1558_54aa10e485_0.get()
    global _linked_fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794 = True
    try:
        value_3 = local_t2p_l1558_54aa10e485_0
        value_4 = value_3.tag
        value_5 = value_4 == 5
        if value_5:
            value_6 = False
            value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_6,))
            return value_7
        else:
            pass
        value_8 = local_t2p_l1558_54aa10e485_0
        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_8, "isWellFormed", True)
        value_10 = True
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringToWellFormed_183406_c8e9ecf4d2 = False
def fn_t2p_rt_core_ts_stringToWellFormed_183406_c8e9ecf4d2(state, local_t2p_l1560_43509ccb20_0, local_t2p_l1561_edcb7472f4_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringToWellFormed_183406_c8e9ecf4d2"
    if not _by_value:
        local_t2p_l1560_43509ccb20_0 = local_t2p_l1560_43509ccb20_0._value if not local_t2p_l1560_43509ccb20_0._state else local_t2p_l1560_43509ccb20_0.get()
    global _linked_fn_t2p_rt_core_ts_stringToWellFormed_183406_c8e9ecf4d2, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringToWellFormed_183406_c8e9ecf4d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringToWellFormed_183406_c8e9ecf4d2 = True
    try:
        value_3 = local_t2p_l1560_43509ccb20_0
        value_4 = value_3.tag
        value_5 = value_4 == 5
        if value_5:
            value_6 = local_t2p_l1560_43509ccb20_0
            if value_6.tag != 5:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300(state, value_7, True)
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_wellFormedText_160319____a7f5550946(state, value_8, True)
            value_10 = value_9
            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
            return value_11
        else:
            pass
        value_12 = local_t2p_l1560_43509ccb20_0
        value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_12, "toWellFormed", True)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, local_t2p_l1967_f4d726422e_0, local_t2p_l1968_aa7fe8e065_1, local_t2p_l1969_f58017f353_2, local_t2p_l1970_b71adb3bff_3, local_t2p_l1971_717629dd55_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff"
    if not _by_value:
        local_t2p_l1967_f4d726422e_0 = local_t2p_l1967_f4d726422e_0._value if not local_t2p_l1967_f4d726422e_0._state else local_t2p_l1967_f4d726422e_0.get()
        local_t2p_l1968_aa7fe8e065_1 = local_t2p_l1968_aa7fe8e065_1._value if not local_t2p_l1968_aa7fe8e065_1._state else local_t2p_l1968_aa7fe8e065_1.get()
        local_t2p_l1969_f58017f353_2 = local_t2p_l1969_f58017f353_2._value if not local_t2p_l1969_f58017f353_2._state else local_t2p_l1969_f58017f353_2.get()
        local_t2p_l1970_b71adb3bff_3 = local_t2p_l1970_b71adb3bff_3._value if not local_t2p_l1970_b71adb3bff_3._state else local_t2p_l1970_b71adb3bff_3.get()
        local_t2p_l1971_717629dd55_4 = local_t2p_l1971_717629dd55_4._value if not local_t2p_l1971_717629dd55_4._state else local_t2p_l1971_717629dd55_4.get()
    try:
        value_6 = local_t2p_l1968_aa7fe8e065_1
        value_7 = local_t2p_l1970_b71adb3bff_3
        value_8 = value_6 < value_7
        if value_8:
            value_9 = local_t2p_l1971_717629dd55_4
            value_10 = value_9 - 1.0
            local_t2p_l1972_777f13de07_10 = value_10
            while True:
                value_12 = local_t2p_l1972_777f13de07_10
                value_13 = value_12 >= 0.0
                value_14 = value_13
                if not value_14:
                    break
                try:
                    value_15 = None
                    try:
                        value_17 = local_t2p_l1969_f58017f353_2
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17._value if not value_17._state else value_17.get()
                        value_16 = value_18
                    except PortableFault as value_19:
                        value_15 = value_19
                        value_16 = None
                    value_20 = local_t2p_l1970_b71adb3bff_3
                    value_21 = local_t2p_l1972_777f13de07_10
                    value_22 = value_20 + value_21
                    value_23 = value_22
                    if math.isnan(value_23):
                        value_23 = 0
                    elif math.isinf(value_23):
                        value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                    else:
                        value_23 = int(value_23)
                    value_24 = int(value_23) & ((1 << 64) - 1)
                    value_25 = local_t2p_l1967_f4d726422e_0
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25._value if not value_25._state else value_25.get()
                    value_27 = local_t2p_l1968_aa7fe8e065_1
                    value_28 = local_t2p_l1972_777f13de07_10
                    value_29 = value_27 + value_28
                    value_30 = value_29
                    if math.isnan(value_30):
                        value_30 = 0
                    elif math.isinf(value_30):
                        value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                    else:
                        value_30 = int(value_30)
                    value_31 = int(value_30) & ((1 << 64) - 1)
                    if value_31 < 0 or value_31 >= len(value_26.cells):
                        raise PortableFault(1, None)
                    value_32 = value_26.cells[value_31]
                    value_32 = value_32._value if not value_32._state else value_32.get()
                    if value_15 is not None:
                        raise value_15
                    if value_24 < 0 or value_24 >= len(value_16.cells):
                        raise PortableFault(1, None)
                    value_16.cells[value_24].value = value_32
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_33 = local_t2p_l1972_777f13de07_10
                    value_34 = value_33 - 1.0
                    local_t2p_l1972_777f13de07_10 = value_34
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            local_t2p_l1973_2f094d1985_34 = 0.0
            while True:
                value_36 = local_t2p_l1973_2f094d1985_34
                value_37 = local_t2p_l1971_717629dd55_4
                value_38 = value_36 < value_37
                value_39 = value_38
                if not value_39:
                    break
                try:
                    value_40 = None
                    try:
                        value_42 = local_t2p_l1969_f58017f353_2
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42._value if not value_42._state else value_42.get()
                        value_41 = value_43
                    except PortableFault as value_44:
                        value_40 = value_44
                        value_41 = None
                    value_45 = local_t2p_l1970_b71adb3bff_3
                    value_46 = local_t2p_l1973_2f094d1985_34
                    value_47 = value_45 + value_46
                    value_48 = value_47
                    if math.isnan(value_48):
                        value_48 = 0
                    elif math.isinf(value_48):
                        value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                    else:
                        value_48 = int(value_48)
                    value_49 = int(value_48) & ((1 << 64) - 1)
                    value_50 = local_t2p_l1967_f4d726422e_0
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50._value if not value_50._state else value_50.get()
                    value_52 = local_t2p_l1968_aa7fe8e065_1
                    value_53 = local_t2p_l1973_2f094d1985_34
                    value_54 = value_52 + value_53
                    value_55 = value_54
                    if math.isnan(value_55):
                        value_55 = 0
                    elif math.isinf(value_55):
                        value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                    else:
                        value_55 = int(value_55)
                    value_56 = int(value_55) & ((1 << 64) - 1)
                    if value_56 < 0 or value_56 >= len(value_51.cells):
                        raise PortableFault(1, None)
                    value_57 = value_51.cells[value_56]
                    value_57 = value_57._value if not value_57._state else value_57.get()
                    if value_40 is not None:
                        raise value_40
                    if value_49 < 0 or value_49 >= len(value_41.cells):
                        raise PortableFault(1, None)
                    value_41.cells[value_49].value = value_57
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_58 = local_t2p_l1973_2f094d1985_34
                    value_59 = value_58 + 1.0
                    local_t2p_l1973_2f094d1985_34 = value_59
                except _Continue:
                    continue
                except _Break:
                    break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3 = False
def fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3(state, local_t2p_l1986_f10bbc911d_0, local_t2p_l1987_b6d538e9cc_1, local_t2p_l1988_484bf9175f_2, local_t2p_l1989_b097d7e915_3, local_t2p_l1990_3d7817d003_4, local_t2p_l1991_c8a5228dd7_5, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3"
    if not _by_value:
        local_t2p_l1986_f10bbc911d_0 = local_t2p_l1986_f10bbc911d_0._value if not local_t2p_l1986_f10bbc911d_0._state else local_t2p_l1986_f10bbc911d_0.get()
        local_t2p_l1987_b6d538e9cc_1 = local_t2p_l1987_b6d538e9cc_1._value if not local_t2p_l1987_b6d538e9cc_1._state else local_t2p_l1987_b6d538e9cc_1.get()
        local_t2p_l1988_484bf9175f_2 = local_t2p_l1988_484bf9175f_2._value if not local_t2p_l1988_484bf9175f_2._state else local_t2p_l1988_484bf9175f_2.get()
        local_t2p_l1989_b097d7e915_3 = local_t2p_l1989_b097d7e915_3._value if not local_t2p_l1989_b097d7e915_3._state else local_t2p_l1989_b097d7e915_3.get()
        local_t2p_l1990_3d7817d003_4 = local_t2p_l1990_3d7817d003_4._value if not local_t2p_l1990_3d7817d003_4._state else local_t2p_l1990_3d7817d003_4.get()
        local_t2p_l1991_c8a5228dd7_5 = local_t2p_l1991_c8a5228dd7_5._value if not local_t2p_l1991_c8a5228dd7_5._state else local_t2p_l1991_c8a5228dd7_5.get()
    global _linked_fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3 = True
    try:
        local_t2p_l1992_067d0656f1_6 = 0.0
        local_t2p_l1993_5c4acc44af_7 = 1.0
        value_9 = local_t2p_l1986_f10bbc911d_0
        value_10 = local_t2p_l1988_484bf9175f_2
        value_11 = local_t2p_l1987_b6d538e9cc_1
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = local_t2p_l1989_b097d7e915_3
        value_14 = local_t2p_l1991_c8a5228dd7_5
        value_15 = value_13 + value_14
        value_16 = value_15
        if math.isnan(value_16):
            value_16 = 0
        elif math.isinf(value_16):
            value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
        else:
            value_16 = int(value_16)
        value_17 = int(value_16) & ((1 << 64) - 1)
        if value_17 < 0 or value_17 >= len(value_12.cells):
            raise PortableFault(1, None)
        value_18 = value_12.cells[value_17]
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_9, value_10, value_18, True)
        value_20 = value_19 < 0.0
        if value_20:
            value_21 = local_t2p_l1991_c8a5228dd7_5
            value_22 = value_21 + 1.0
            local_t2p_l1994_71b75ba5a0_22 = value_22
            while True:
                value_24 = local_t2p_l1993_5c4acc44af_7
                value_25 = local_t2p_l1994_71b75ba5a0_22
                value_26 = value_24 < value_25
                value_27 = value_26
                if not value_27:
                    break
                try:
                    value_28 = local_t2p_l1986_f10bbc911d_0
                    value_29 = local_t2p_l1988_484bf9175f_2
                    value_30 = local_t2p_l1987_b6d538e9cc_1
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = local_t2p_l1989_b097d7e915_3
                    value_33 = local_t2p_l1991_c8a5228dd7_5
                    value_34 = value_32 + value_33
                    value_35 = local_t2p_l1993_5c4acc44af_7
                    value_36 = value_34 - value_35
                    value_37 = value_36
                    if math.isnan(value_37):
                        value_37 = 0
                    elif math.isinf(value_37):
                        value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                    else:
                        value_37 = int(value_37)
                    value_38 = int(value_37) & ((1 << 64) - 1)
                    if value_38 < 0 or value_38 >= len(value_31.cells):
                        raise PortableFault(1, None)
                    value_39 = value_31.cells[value_38]
                    value_39 = value_39._value if not value_39._state else value_39.get()
                    value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_28, value_29, value_39, True)
                    value_41 = value_40 >= 0.0
                    if value_41:
                        raise _Break()
                    else:
                        pass
                    value_42 = local_t2p_l1993_5c4acc44af_7
                    local_t2p_l1992_067d0656f1_6 = value_42
                    value_43 = local_t2p_l1993_5c4acc44af_7
                    value_44 = value_43 * 2.0
                    value_45 = value_44 + 1.0
                    local_t2p_l1993_5c4acc44af_7 = value_45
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
            value_46 = local_t2p_l1993_5c4acc44af_7
            value_47 = local_t2p_l1994_71b75ba5a0_22
            value_48 = value_46 > value_47
            if value_48:
                value_49 = local_t2p_l1994_71b75ba5a0_22
                local_t2p_l1993_5c4acc44af_7 = value_49
            else:
                pass
            value_50 = local_t2p_l1992_067d0656f1_6
            local_t2p_l1995_68253e7ea1_50 = value_50
            value_52 = local_t2p_l1991_c8a5228dd7_5
            value_53 = local_t2p_l1993_5c4acc44af_7
            value_54 = value_52 - value_53
            local_t2p_l1992_067d0656f1_6 = value_54
            value_55 = local_t2p_l1991_c8a5228dd7_5
            value_56 = local_t2p_l1995_68253e7ea1_50
            value_57 = value_55 - value_56
            local_t2p_l1993_5c4acc44af_7 = value_57
        else:
            value_58 = local_t2p_l1990_3d7817d003_4
            value_59 = local_t2p_l1991_c8a5228dd7_5
            value_60 = value_58 - value_59
            local_t2p_l1996_356c446084_60 = value_60
            while True:
                value_62 = local_t2p_l1993_5c4acc44af_7
                value_63 = local_t2p_l1996_356c446084_60
                value_64 = value_62 < value_63
                value_65 = value_64
                if not value_65:
                    break
                try:
                    value_66 = local_t2p_l1986_f10bbc911d_0
                    value_67 = local_t2p_l1988_484bf9175f_2
                    value_68 = local_t2p_l1987_b6d538e9cc_1
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68._value if not value_68._state else value_68.get()
                    value_70 = local_t2p_l1989_b097d7e915_3
                    value_71 = local_t2p_l1991_c8a5228dd7_5
                    value_72 = value_70 + value_71
                    value_73 = local_t2p_l1993_5c4acc44af_7
                    value_74 = value_72 + value_73
                    value_75 = value_74
                    if math.isnan(value_75):
                        value_75 = 0
                    elif math.isinf(value_75):
                        value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                    else:
                        value_75 = int(value_75)
                    value_76 = int(value_75) & ((1 << 64) - 1)
                    if value_76 < 0 or value_76 >= len(value_69.cells):
                        raise PortableFault(1, None)
                    value_77 = value_69.cells[value_76]
                    value_77 = value_77._value if not value_77._state else value_77.get()
                    value_78 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_66, value_67, value_77, True)
                    value_79 = value_78 < 0.0
                    if value_79:
                        raise _Break()
                    else:
                        pass
                    value_80 = local_t2p_l1993_5c4acc44af_7
                    local_t2p_l1992_067d0656f1_6 = value_80
                    value_81 = local_t2p_l1993_5c4acc44af_7
                    value_82 = value_81 * 2.0
                    value_83 = value_82 + 1.0
                    local_t2p_l1993_5c4acc44af_7 = value_83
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
            value_84 = local_t2p_l1993_5c4acc44af_7
            value_85 = local_t2p_l1996_356c446084_60
            value_86 = value_84 > value_85
            if value_86:
                value_87 = local_t2p_l1996_356c446084_60
                local_t2p_l1993_5c4acc44af_7 = value_87
            else:
                pass
            value_88 = local_t2p_l1992_067d0656f1_6
            value_89 = local_t2p_l1991_c8a5228dd7_5
            value_90 = value_88 + value_89
            local_t2p_l1992_067d0656f1_6 = value_90
            value_91 = local_t2p_l1993_5c4acc44af_7
            value_92 = local_t2p_l1991_c8a5228dd7_5
            value_93 = value_91 + value_92
            local_t2p_l1993_5c4acc44af_7 = value_93
        value_94 = local_t2p_l1992_067d0656f1_6
        value_95 = value_94 + 1.0
        local_t2p_l1992_067d0656f1_6 = value_95
        while True:
            value_96 = local_t2p_l1992_067d0656f1_6
            value_97 = local_t2p_l1993_5c4acc44af_7
            value_98 = value_96 < value_97
            value_99 = value_98
            if not value_99:
                break
            try:
                value_100 = local_t2p_l1992_067d0656f1_6
                value_101 = local_t2p_l1993_5c4acc44af_7
                value_102 = local_t2p_l1992_067d0656f1_6
                value_103 = value_101 - value_102
                value_104 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248(state, value_103, True)
                value_105 = value_100 + value_104
                local_t2p_l1997_acde40acd6_105 = value_105
                value_107 = local_t2p_l1986_f10bbc911d_0
                value_108 = local_t2p_l1988_484bf9175f_2
                value_109 = local_t2p_l1987_b6d538e9cc_1
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109._value if not value_109._state else value_109.get()
                value_111 = local_t2p_l1989_b097d7e915_3
                value_112 = local_t2p_l1997_acde40acd6_105
                value_113 = value_111 + value_112
                value_114 = value_113
                if math.isnan(value_114):
                    value_114 = 0
                elif math.isinf(value_114):
                    value_114 = ((1 << 64) - 1) if value_114 > 0 else 0
                else:
                    value_114 = int(value_114)
                value_115 = int(value_114) & ((1 << 64) - 1)
                if value_115 < 0 or value_115 >= len(value_110.cells):
                    raise PortableFault(1, None)
                value_116 = value_110.cells[value_115]
                value_116 = value_116._value if not value_116._state else value_116.get()
                value_117 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_107, value_108, value_116, True)
                value_118 = value_117 < 0.0
                if value_118:
                    value_119 = local_t2p_l1997_acde40acd6_105
                    local_t2p_l1993_5c4acc44af_7 = value_119
                else:
                    value_120 = local_t2p_l1997_acde40acd6_105
                    value_121 = value_120 + 1.0
                    local_t2p_l1992_067d0656f1_6 = value_121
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
        value_122 = local_t2p_l1993_5c4acc44af_7
        return value_122
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5 = False
def fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5(state, local_t2p_l2224_9f4ab76236_0, local_t2p_l2225_53e40170c7_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5"
    if not _by_value:
        local_t2p_l2225_53e40170c7_1 = local_t2p_l2225_53e40170c7_1._value if not local_t2p_l2225_53e40170c7_1._state else local_t2p_l2225_53e40170c7_1.get()
    global _linked_fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5 = True
    try:
        value_3 = local_t2p_l2225_53e40170c7_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l2226_f180f521b0_4 = value_4
        value_6 = local_t2p_l2226_f180f521b0_4
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Reflect.defineProperty called on non-object", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l2225_53e40170c7_1
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_11, True)
        local_t2p_l2227_2bd3d90331_12 = value_12
        value_14 = local_t2p_l2226_f180f521b0_4
        value_15 = local_t2p_l2227_2bd3d90331_12
        value_16 = local_t2p_l2225_53e40170c7_1
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 2.0, True)
        value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a(state, value_17, True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911(state, value_14, value_15, value_18, True)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyGet_248479____52ba0b45c9 = False
def fn_t2p_rt_core_ts_proxyGet_248479____52ba0b45c9(state, local_t2p_l2248_74cce6a289_0, local_t2p_l2249_a7ee77522f_1, local_t2p_l2250_bc78649bad_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_proxyGet_248479____52ba0b45c9"
    if not _by_value:
        local_t2p_l2248_74cce6a289_0 = local_t2p_l2248_74cce6a289_0._value if not local_t2p_l2248_74cce6a289_0._state else local_t2p_l2248_74cce6a289_0.get()
        local_t2p_l2249_a7ee77522f_1 = local_t2p_l2249_a7ee77522f_1._value if not local_t2p_l2249_a7ee77522f_1._state else local_t2p_l2249_a7ee77522f_1.get()
        local_t2p_l2250_bc78649bad_2 = local_t2p_l2250_bc78649bad_2._value if not local_t2p_l2250_bc78649bad_2._state else local_t2p_l2250_bc78649bad_2.get()
    global _linked_fn_t2p_rt_core_ts_proxyGet_248479____52ba0b45c9, unit_4d89f1d7a209, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyGet_248479____52ba0b45c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyGet_248479____52ba0b45c9 = True
    try:
        value_4 = local_t2p_l2248_74cce6a289_0
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_4, "get", True)
        local_t2p_l2251_949fac3eb5_5 = value_5
        value_7 = local_t2p_l2251_949fac3eb5_5
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        local_t2p_l2252_a76c7c5586_9 = value_9
        value_11 = local_t2p_l2251_949fac3eb5_5
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
        local_t2p_l2253_3096a5c0b8_13 = value_13
        value_15 = local_t2p_l2253_3096a5c0b8_13
        value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_15, "get", True)
        local_t2p_l2254_daef655804_16 = value_16
        value_18 = local_t2p_l2254_daef655804_16
        value_19 = value_18.tag
        value_20 = value_19 == 0
        if value_20:
            value_21 = local_t2p_l2252_a76c7c5586_9
            value_22 = local_t2p_l2249_a7ee77522f_1
            value_23 = local_t2p_l2250_bc78649bad_2
            value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_21, value_22, value_23, True)
            return value_24
        else:
            pass
        value_25 = local_t2p_l2254_daef655804_16
        value_26 = local_t2p_l2253_3096a5c0b8_13
        value_27 = local_t2p_l2252_a76c7c5586_9
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l2249_a7ee77522f_1
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l2250_bc78649bad_2
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_28, value_30, value_32], 3)
        local_t2p_l2255_f5ea7e0899_33 = _Cell(value_33)
        value_35 = local_t2p_l2255_f5ea7e0899_33
        value_36 = value_35
        value_37 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_25, value_26, value_36, True)
        local_t2p_l2256_ff1c995bc5_37 = value_37
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l2252_a76c7c5586_9
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l2249_a7ee77522f_1
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_42, value_44], 2)
        local_t2p_l2257_6d9a03741a_45 = _Cell(value_45)
        value_47 = local_t2p_l2257_6d9a03741a_45
        value_48 = value_47
        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_40, value_48, True)
        local_t2p_l2258_4d645b49bd_49 = value_49
        value_51 = local_t2p_l2258_4d645b49bd_49
        value_52 = value_51.tag
        value_53 = value_52 != 0
        value_54 = value_53
        if value_53:
            value_55 = local_t2p_l2258_4d645b49bd_49
            value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, "configurable", True)
            value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_56, True)
            value_58 = not (value_57)
            value_54 = value_58
        if value_54:
            value_59 = local_t2p_l2258_4d645b49bd_49
            value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_59, "value", True)
            value_61 = value_60
            if value_60:
                value_62 = local_t2p_l2258_4d645b49bd_49
                value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "writable", True)
                value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
                value_65 = not (value_64)
                value_61 = value_65
            value_66 = value_61
            if value_61:
                value_67 = local_t2p_l2256_ff1c995bc5_37
                value_68 = local_t2p_l2258_4d645b49bd_49
                value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "value", True)
                value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_67, value_69, True)
                value_71 = not (value_70)
                value_66 = value_71
            if value_66:
                value_72 = local_t2p_l2249_a7ee77522f_1
                value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_72, True)
                value_74 = "'get' on proxy: property '" + value_73
                value_75 = value_74 + "' is a read-only and non-configurable data property on the proxy target but the proxy did not return its actual value (expected '"
                value_76 = local_t2p_l2258_4d645b49bd_49
                value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_76, "value", True)
                value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_77, True)
                value_79 = value_75 + value_78
                value_80 = value_79 + "' but got '"
                value_81 = local_t2p_l2256_ff1c995bc5_37
                value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_81, True)
                value_83 = value_80 + value_82
                value_84 = value_83 + "')"
                value_85 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_84, True)
                return value_85
            else:
                pass
            value_86 = local_t2p_l2258_4d645b49bd_49
            value_87 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_86, "get", True)
            value_88 = value_87
            if value_87:
                value_89 = local_t2p_l2258_4d645b49bd_49
                value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_89, "get", True)
                value_91 = value_90.tag
                value_92 = value_91 == 0
                value_88 = value_92
            value_93 = value_88
            if value_88:
                value_94 = local_t2p_l2256_ff1c995bc5_37
                value_95 = value_94.tag
                value_96 = value_95 != 0
                value_93 = value_96
            if value_93:
                value_97 = local_t2p_l2249_a7ee77522f_1
                value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_97, True)
                value_99 = "'get' on proxy: property '" + value_98
                value_100 = value_99 + "' is a non-configurable accessor property on the proxy target and does not have a getter function, but the trap did not return 'undefined' (got '"
                value_101 = local_t2p_l2256_ff1c995bc5_37
                value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_101, True)
                value_103 = value_100 + value_102
                value_104 = value_103 + "')"
                value_105 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_104, True)
                return value_105
            else:
                pass
        else:
            pass
        value_106 = local_t2p_l2256_ff1c995bc5_37
        return value_106
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272077____7b73390503 = False
def fn_t2p_rt_core_ts_t2p_top_272077____7b73390503(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272077____7b73390503"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272077____7b73390503, unit_232313f05355, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272077____7b73390503:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272077____7b73390503 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_4d89f1d7a209.fn_t2p_rt_core_ts_functionBind_234003____8a6c097c6e(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_functionBind_234003____8a6c097c6e, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_functionBind_234003____8a6c097c6e), (state, ))
        value_3 = value_2()
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "bind", 1.0, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "bind", value_4, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273250____abdc915915 = False
def fn_t2p_rt_core_ts_t2p_top_273250____abdc915915(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273250____abdc915915"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273250____abdc915915, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273250____abdc915915:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273250____abdc915915 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "findIndex", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273354____cf478b8787 = False
def fn_t2p_rt_core_ts_t2p_top_273354____cf478b8787(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273354____cf478b8787"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273354____cf478b8787, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273354____cf478b8787:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_273354____cf478b8787 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "findLastIndex", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273664____87acbffde0 = False
def fn_t2p_rt_core_ts_t2p_top_273664____87acbffde0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273664____87acbffde0"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273664____87acbffde0, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273664____87acbffde0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273664____87acbffde0 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "concat", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273970____17b0621600 = False
def fn_t2p_rt_core_ts_t2p_top_273970____17b0621600(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273970____17b0621600"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273970____17b0621600, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273970____17b0621600:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_273970____17b0621600 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3), (state, ))
        value_3 = value_2()
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "toSorted", 1.0, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "toSorted", value_4, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274128____f462977071 = False
def fn_t2p_rt_core_ts_t2p_top_274128____f462977071(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274128____f462977071"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274128____f462977071, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274128____f462977071:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274128____f462977071 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "charCodeAt", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274185____b1cdf75717 = False
def fn_t2p_rt_core_ts_t2p_top_274185____b1cdf75717(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274185____b1cdf75717"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274185____b1cdf75717, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274185____b1cdf75717:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_274185____b1cdf75717 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "codePointAt", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275589____ea63834306 = False
def fn_t2p_rt_core_ts_t2p_top_275589____ea63834306(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275589____ea63834306"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275589____ea63834306, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275589____ea63834306:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275589____ea63834306 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794, invoke, clone, state._function_code(fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "isWellFormed", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275711____a53ecd5d66 = False
def fn_t2p_rt_core_ts_t2p_top_275711____a53ecd5d66(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275711____a53ecd5d66"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275711____a53ecd5d66, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275711____a53ecd5d66:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275711____a53ecd5d66 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_232313f05355.fn_t2p_rt_core_ts_stringToUpperCase_191776__374d3d2831(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_232313f05355.fn_t2p_rt_core_ts_stringToUpperCase_191776__374d3d2831, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_stringToUpperCase_191776__374d3d2831), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "toUpperCase", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275971____da609a603c = False
def fn_t2p_rt_core_ts_t2p_top_275971____da609a603c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275971____da609a603c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275971____da609a603c, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275971____da609a603c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_275971____da609a603c = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_de618a50001c.fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "toString", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_276494____e6bb61227c = False
def fn_t2p_rt_core_ts_t2p_top_276494____e6bb61227c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276494____e6bb61227c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276494____e6bb61227c, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276494____e6bb61227c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_276494____e6bb61227c = True
    try:
        value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee(state)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayIteratorNext_281801__81db41d9ee = False
def fn_t2p_rt_core_ts_arrayIteratorNext_281801__81db41d9ee(state, local_t2p_l2482_0eba94ae0f_0, local_t2p_l2483_0218ec63cd_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayIteratorNext_281801__81db41d9ee"
    if not _by_value:
        local_t2p_l2482_0eba94ae0f_0 = local_t2p_l2482_0eba94ae0f_0._value if not local_t2p_l2482_0eba94ae0f_0._state else local_t2p_l2482_0eba94ae0f_0.get()
    global _linked_fn_t2p_rt_core_ts_arrayIteratorNext_281801__81db41d9ee, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_arrayIteratorNext_281801__81db41d9ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_arrayIteratorNext_281801__81db41d9ee = True
    try:
        value_3 = local_t2p_l2482_0eba94ae0f_0
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6(state, value_3, "Array", True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa = False
def fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa(state, local_t2p_l2554_6908a723ec_0, local_t2p_l2555_01ba3e12d7_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa"
    if not _by_value:
        local_t2p_l2554_6908a723ec_0 = local_t2p_l2554_6908a723ec_0._value if not local_t2p_l2554_6908a723ec_0._state else local_t2p_l2554_6908a723ec_0.get()
        local_t2p_l2555_01ba3e12d7_1 = local_t2p_l2555_01ba3e12d7_1._value if not local_t2p_l2555_01ba3e12d7_1._state else local_t2p_l2555_01ba3e12d7_1.get()
    global _linked_fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa, unit_51fda80c043a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa = True
    try:
        value_3 = local_t2p_l2555_01ba3e12d7_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l2556_2afbeb431a_4 = value_4
        value_6 = local_t2p_l2556_2afbeb431a_4
        value_7 = value_6.tag
        value_8 = value_7 == 7
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l2556_2afbeb431a_4
            value_11 = value_10.tag
            value_12 = value_11 == 6
            value_13 = value_12
            if value_12:
                value_14 = local_t2p_l2556_2afbeb431a_4
                if value_14.tag != 6:
                    raise PortableFault(1, None)
                value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_weakSymbolEligible_291379_9df32b210c(state, value_15, True)
                value_13 = value_16
            value_9 = value_13
        local_t2p_l2557_445ce459ce_16 = value_9
        value_18 = local_t2p_l2557_445ce459ce_16
        value_19 = not (value_18)
        if value_19:
            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "WeakRef: invalid target", True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l2554_6908a723ec_0
        value_22 = value_21.tag
        value_23 = value_22 == 7
        if value_23:
            value_24 = state.global_t2p_rt_core_ts_weakRefTargets_294036____7059116e4b
            value_24 = value_24._value if not value_24._state else value_24.get()
            value_25 = local_t2p_l2554_6908a723ec_0
            if value_25.tag != 7:
                raise PortableFault(1, None)
            value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
            value_27 = local_t2p_l2556_2afbeb431a_4
            if not isinstance(value_24, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_24.check(state._heap, value_26, 1, "t2p: invalid weak-table handle")
            value_24.set_entry(value_26, value_27)
        else:
            pass
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45 = False
def fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45(state, local_t2p_l2634_62fc095f2f_0, local_t2p_l2635_bd99457d47_1):
    "Generated function: fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45"
    global _linked_fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Constructor WeakSet requires 'new'", True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_entryHash_304121____4b06298fb6 = False
def fn_t2p_rt_core_ts_entryHash_304121____4b06298fb6(state, local_t2p_l2644_0ead6f4b59_0, local_t2p_l2645_da16324bab_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_entryHash_304121____4b06298fb6"
    if not _by_value:
        local_t2p_l2644_0ead6f4b59_0 = local_t2p_l2644_0ead6f4b59_0._value if not local_t2p_l2644_0ead6f4b59_0._state else local_t2p_l2644_0ead6f4b59_0.get()
        local_t2p_l2645_da16324bab_1 = local_t2p_l2645_da16324bab_1._value if not local_t2p_l2645_da16324bab_1._state else local_t2p_l2645_da16324bab_1.get()
    global _linked_fn_t2p_rt_core_ts_entryHash_304121____4b06298fb6, unit_4d89f1d7a209, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_entryHash_304121____4b06298fb6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_entryHash_304121____4b06298fb6 = True
    try:
        value_3 = local_t2p_l2644_0ead6f4b59_0
        value_4 = value_3.tag
        value_5 = value_4 == 7
        if value_5:
            value_6 = local_t2p_l2644_0ead6f4b59_0
            if value_6.tag != 7:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
            value_10 = value_9 == 0.0
            if value_10:
                value_11 = state.global_t2p_rt_core_ts_nextCollectionHash_303859_499d2aee53
                value_11 = value_11._value if not value_11._state else value_11.get()
                if 4294967295.0 == 0.0:
                    value_12 = float('nan')
                else:
                    try:
                        value_12 = math.fmod(value_11, 4294967295.0)
                    except ValueError:
                        value_12 = float('nan')
                value_13 = value_12 + 1.0
                state.global_t2p_rt_core_ts_nextCollectionHash_303859_499d2aee53.value = value_13
                value_14 = None
                try:
                    value_16 = local_t2p_l2644_0ead6f4b59_0
                    if value_16.tag != 7:
                        raise PortableFault(1, None)
                    value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17._value if not value_17._state else value_17.get()
                    value_15 = value_18
                except PortableFault as value_19:
                    value_14 = value_19
                    value_15 = None
                value_20 = state.global_t2p_rt_core_ts_nextCollectionHash_303859_499d2aee53
                value_20 = value_20._value if not value_20._state else value_20.get()
                if value_14 is not None:
                    raise value_14
                value_15._cell(5).value = value_20
            else:
                pass
            value_21 = local_t2p_l2644_0ead6f4b59_0
            if value_21.tag != 7:
                raise PortableFault(1, None)
            value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[5].get() if value_23._addressed & (1 << 5) else value_23._fields[5])
            return value_24
        else:
            pass
        value_25 = local_t2p_l2644_0ead6f4b59_0
        value_26 = value_25.tag
        value_27 = value_26 == 3
        if value_27:
            value_28 = local_t2p_l2644_0ead6f4b59_0
            if value_28.tag != 3:
                raise PortableFault(1, None)
            value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
            local_t2p_l2646_8ecc23b773_29 = value_29
            value_31 = local_t2p_l2646_8ecc23b773_29
            value_32 = -(9007199254740992.0)
            value_33 = value_31 > value_32
            value_34 = value_33
            if value_33:
                value_35 = local_t2p_l2646_8ecc23b773_29
                value_36 = value_35 < 9007199254740992.0
                value_34 = value_36
            value_37 = value_34
            if value_34:
                value_38 = local_t2p_l2646_8ecc23b773_29
                if 1.0 == 0.0:
                    value_39 = float('nan')
                else:
                    try:
                        value_39 = math.fmod(value_38, 1.0)
                    except ValueError:
                        value_39 = float('nan')
                value_40 = value_39 == 0.0
                value_37 = value_40
            if value_37:
                value_41 = local_t2p_l2646_8ecc23b773_29
                value_42 = value_41 < 0.0
                if value_42:
                    value_44 = local_t2p_l2646_8ecc23b773_29
                    value_45 = -(value_44)
                    value_43 = value_45
                else:
                    value_46 = local_t2p_l2646_8ecc23b773_29
                    value_43 = value_46
                return value_43
            else:
                pass
            return 1.0
        else:
            pass
        value_47 = local_t2p_l2644_0ead6f4b59_0
        value_48 = value_47.tag
        value_49 = value_48 == 8
        if value_49:
            value_50 = local_t2p_l2644_0ead6f4b59_0
            if value_50.tag != 8:
                raise PortableFault(1, None)
            value_51 = (value_50._payload[0] if type(value_50._payload) is tuple else value_50._payload[0].get())
            value_52 = len(value_51)
            value_53 = int(value_52) & ((1 << 64) - 1)
            value_54 = float(value_53)
            return value_54
        else:
            pass
        value_55 = local_t2p_l2644_0ead6f4b59_0
        value_56 = value_55.tag
        value_57 = value_56 == 5
        if value_57:
            value_58 = local_t2p_l2644_0ead6f4b59_0
            if value_58.tag != 5:
                raise PortableFault(1, None)
            value_59 = (value_58._payload[0] if type(value_58._payload) is tuple else value_58._payload[0].get())
            value_60 = len(value_59)
            value_61 = int(value_60) & ((1 << 64) - 1)
            value_62 = float(value_61)
            return value_62
        else:
            pass
        value_63 = local_t2p_l2644_0ead6f4b59_0
        value_64 = local_t2p_l2645_da16324bab_1
        value_65 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_propertyHash_25250____14d26154f3(state, value_63, value_64, True)
        return value_65
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898 = False
def fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898(state, local_t2p_l2647_a934dd05c8_0, local_t2p_l2648_5156f2e91c_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898"
    if not _by_value:
        local_t2p_l2647_a934dd05c8_0 = local_t2p_l2647_a934dd05c8_0._value if not local_t2p_l2647_a934dd05c8_0._state else local_t2p_l2647_a934dd05c8_0.get()
        local_t2p_l2648_5156f2e91c_1 = local_t2p_l2648_5156f2e91c_1._value if not local_t2p_l2648_5156f2e91c_1._state else local_t2p_l2648_5156f2e91c_1.get()
    global _linked_fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898 = True
    try:
        value_3 = local_t2p_l2647_a934dd05c8_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = len(value_6.cells)
        value_8 = int(value_7) & ((1 << 64) - 1)
        value_9 = float(value_8)
        local_t2p_l2649_3240fbff18_9 = value_9
        value_11 = local_t2p_l2649_3240fbff18_9
        value_12 = value_11 < 8.0
        if value_12:
            local_t2p_l2650_281953fed8_12 = 0.0
            while True:
                value_14 = local_t2p_l2650_281953fed8_12
                value_15 = local_t2p_l2649_3240fbff18_9
                value_16 = value_14 < value_15
                value_17 = value_16
                if not value_17:
                    break
                try:
                    value_18 = local_t2p_l2647_a934dd05c8_0
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18._value if not value_18._state else value_18.get()
                    value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20._value if not value_20._state else value_20.get()
                    value_22 = local_t2p_l2650_281953fed8_12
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
                    value_25 = value_21.cells[value_24]
                    value_25 = value_25._value if not value_25._state else value_25.get()
                    value_26 = value_25
                    if value_25:
                        value_27 = local_t2p_l2647_a934dd05c8_0
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27._value if not value_27._state else value_27.get()
                        value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29._value if not value_29._state else value_29.get()
                        value_31 = local_t2p_l2650_281953fed8_12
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
                        value_35 = local_t2p_l2648_5156f2e91c_1
                        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178(state, value_34, value_35, True)
                        value_26 = value_36
                    if value_26:
                        value_37 = local_t2p_l2650_281953fed8_12
                        return value_37
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_38 = local_t2p_l2650_281953fed8_12
                    value_39 = value_38 + 1.0
                    local_t2p_l2650_281953fed8_12 = value_39
                except _Continue:
                    continue
                except _Break:
                    break
            value_40 = -(1.0)
            return value_40
        else:
            pass
        value_41 = local_t2p_l2647_a934dd05c8_0
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = (value_42._fields[4].get() if value_42._addressed & (1 << 4) else value_42._fields[4])
        local_t2p_l2651_f2b469e316_43 = _Cell(value_43)
        value_45 = local_t2p_l2651_f2b469e316_43._value if not local_t2p_l2651_f2b469e316_43._state else local_t2p_l2651_f2b469e316_43.get()
        value_46 = value_45.tag
        value_47 = value_46 == 0
        value_48 = value_47
        if not value_47:
            value_49 = local_t2p_l2649_3240fbff18_9
            value_50 = local_t2p_l2651_f2b469e316_43._value if not local_t2p_l2651_f2b469e316_43._state else local_t2p_l2651_f2b469e316_43.get()
            if value_50.tag != 1:
                raise PortableFault(1, None)
            value_51 = (value_50._payload[0] if type(value_50._payload) is tuple else value_50._payload[0].get())
            if value_51 is None:
                raise PortableFault(1, None)
            value_52 = value_51._value if not value_51._state else value_51.get()
            value_53 = len(value_52.cells)
            value_54 = int(value_53) & ((1 << 64) - 1)
            value_55 = float(value_54)
            value_56 = value_55 * 2.0
            value_57 = value_49 > value_56
            value_48 = value_57
        if value_48:
            local_t2p_l2652_4b7793be90_57 = 16.0
            while True:
                value_59 = local_t2p_l2652_4b7793be90_57
                value_60 = local_t2p_l2649_3240fbff18_9
                value_61 = value_59 < value_60
                value_62 = value_61
                if not value_62:
                    break
                try:
                    value_63 = local_t2p_l2652_4b7793be90_57
                    value_64 = value_63 * 2.0
                    local_t2p_l2652_4b7793be90_57 = value_64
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
            value_65 = _Vector([], 0)
            local_t2p_l2653_ba879553c1_65 = _Cell(value_65)
            value_67 = local_t2p_l2653_ba879553c1_65
            value_68 = value_67
            local_t2p_l2654_20bcddf4ad_68 = value_68
            local_t2p_l2655_b827e3bef0_69 = 0.0
            while True:
                value_71 = local_t2p_l2655_b827e3bef0_69
                value_72 = local_t2p_l2652_4b7793be90_57
                value_73 = value_71 < value_72
                value_74 = value_73
                if not value_74:
                    break
                try:
                    value_75 = local_t2p_l2654_20bcddf4ad_68
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75._value if not value_75._state else value_75.get()
                    value_77 = -(1.0)
                    value_78 = value_76.capacity
                    try:
                        value_76.cells.append(_Cell(value_77))
                        value_79 = len(value_76.cells)
                        value_76.capacity = value_78 if value_79 <= value_78 else max(value_79, max(1, value_78 * 2))
                        if value_76.capacity != value_78:
                            value_76.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_80 = local_t2p_l2655_b827e3bef0_69
                    value_81 = value_80 + 1.0
                    local_t2p_l2655_b827e3bef0_69 = value_81
                except _Continue:
                    continue
                except _Break:
                    break
            value_82 = local_t2p_l2654_20bcddf4ad_68
            value_83 = value_82
            value_84 = _Vector([], 0)
            local_t2p_l2656_ad7650555a_84 = _Cell(value_84)
            value_86 = local_t2p_l2656_ad7650555a_84
            value_87 = value_86
            value_88 = value_87
            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd(1, (value_83, value_88,))
            local_t2p_l2651_f2b469e316_43._value = value_89
            local_t2p_l2651_f2b469e316_43._state = 0
            value_90 = None
            try:
                value_92 = local_t2p_l2647_a934dd05c8_0
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92._value if not value_92._state else value_92.get()
                value_91 = value_93
            except PortableFault as value_94:
                value_90 = value_94
                value_91 = None
            value_95 = local_t2p_l2651_f2b469e316_43._value if not local_t2p_l2651_f2b469e316_43._state else local_t2p_l2651_f2b469e316_43.get()
            if value_90 is not None:
                raise value_90
            value_91._cell(4).value = value_95
        else:
            pass
        value_96 = local_t2p_l2651_f2b469e316_43._value if not local_t2p_l2651_f2b469e316_43._state else local_t2p_l2651_f2b469e316_43.get()
        if value_96.tag != 1:
            raise PortableFault(1, None)
        value_97 = (value_96._payload[0] if type(value_96._payload) is tuple else value_96._payload[0].get())
        local_t2p_l2657_81f0b54e1b_97 = value_97
        value_99 = local_t2p_l2651_f2b469e316_43._value if not local_t2p_l2651_f2b469e316_43._state else local_t2p_l2651_f2b469e316_43.get()
        if value_99.tag != 1:
            raise PortableFault(1, None)
        value_100 = (value_99._payload[1] if type(value_99._payload) is tuple else value_99._payload[1].get())
        local_t2p_l2658_93bafbe743_100 = value_100
        value_102 = local_t2p_l2657_81f0b54e1b_97
        if value_102 is None:
            raise PortableFault(1, None)
        value_103 = value_102._value if not value_102._state else value_102.get()
        value_104 = len(value_103.cells)
        value_105 = int(value_104) & ((1 << 64) - 1)
        value_106 = float(value_105)
        local_t2p_l2659_61be9619bc_106 = value_106
        value_108 = local_t2p_l2658_93bafbe743_100
        if value_108 is None:
            raise PortableFault(1, None)
        value_109 = value_108._value if not value_108._state else value_108.get()
        value_110 = len(value_109.cells)
        value_111 = int(value_110) & ((1 << 64) - 1)
        value_112 = float(value_111)
        local_t2p_l2660_ddefda8e71_112 = value_112
        while True:
            value_114 = local_t2p_l2660_ddefda8e71_112
            value_115 = local_t2p_l2649_3240fbff18_9
            value_116 = value_114 < value_115
            value_117 = value_116
            if not value_117:
                break
            try:
                value_118 = local_t2p_l2647_a934dd05c8_0
                if value_118 is None:
                    raise PortableFault(1, None)
                value_119 = value_118._value if not value_118._state else value_118.get()
                value_120 = (value_119._fields[2].get() if value_119._addressed & (1 << 2) else value_119._fields[2])
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120._value if not value_120._state else value_120.get()
                value_122 = local_t2p_l2660_ddefda8e71_112
                value_123 = value_122
                if math.isnan(value_123):
                    value_123 = 0
                elif math.isinf(value_123):
                    value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                else:
                    value_123 = int(value_123)
                value_124 = int(value_123) & ((1 << 64) - 1)
                if value_124 < 0 or value_124 >= len(value_121.cells):
                    raise PortableFault(1, None)
                value_125 = value_121.cells[value_124]
                value_125 = value_125._value if not value_125._state else value_125.get()
                if value_125:
                    value_126 = local_t2p_l2647_a934dd05c8_0
                    if value_126 is None:
                        raise PortableFault(1, None)
                    value_127 = value_126._value if not value_126._state else value_126.get()
                    value_128 = (value_127._fields[0].get() if value_127._addressed & (1 << 0) else value_127._fields[0])
                    if value_128 is None:
                        raise PortableFault(1, None)
                    value_129 = value_128._value if not value_128._state else value_128.get()
                    value_130 = local_t2p_l2660_ddefda8e71_112
                    value_131 = value_130
                    if math.isnan(value_131):
                        value_131 = 0
                    elif math.isinf(value_131):
                        value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                    else:
                        value_131 = int(value_131)
                    value_132 = int(value_131) & ((1 << 64) - 1)
                    if value_132 < 0 or value_132 >= len(value_129.cells):
                        raise PortableFault(1, None)
                    value_133 = value_129.cells[value_132]
                    value_133 = value_133._value if not value_133._state else value_133.get()
                    value_134 = local_t2p_l2659_61be9619bc_106
                    value_135 = fn_t2p_rt_core_ts_entryHash_304121____4b06298fb6(state, value_133, value_134, True)
                    value_136 = local_t2p_l2659_61be9619bc_106
                    if value_136 == 0.0:
                        value_137 = float('nan')
                    else:
                        try:
                            value_137 = math.fmod(value_135, value_136)
                        except ValueError:
                            value_137 = float('nan')
                    local_t2p_l2661_654e6cf3ca_137 = value_137
                    value_139 = local_t2p_l2658_93bafbe743_100
                    if value_139 is None:
                        raise PortableFault(1, None)
                    value_140 = value_139._value if not value_139._state else value_139.get()
                    value_141 = local_t2p_l2657_81f0b54e1b_97
                    if value_141 is None:
                        raise PortableFault(1, None)
                    value_142 = value_141._value if not value_141._state else value_141.get()
                    value_143 = local_t2p_l2661_654e6cf3ca_137
                    value_144 = value_143
                    if math.isnan(value_144):
                        value_144 = 0
                    elif math.isinf(value_144):
                        value_144 = ((1 << 64) - 1) if value_144 > 0 else 0
                    else:
                        value_144 = int(value_144)
                    value_145 = int(value_144) & ((1 << 64) - 1)
                    if value_145 < 0 or value_145 >= len(value_142.cells):
                        raise PortableFault(1, None)
                    value_146 = value_142.cells[value_145]
                    value_146 = value_146._value if not value_146._state else value_146.get()
                    value_147 = value_140.capacity
                    try:
                        value_140.cells.append(_Cell(value_146))
                        value_148 = len(value_140.cells)
                        value_140.capacity = value_147 if value_148 <= value_147 else max(value_148, max(1, value_147 * 2))
                        if value_140.capacity != value_147:
                            value_140.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_149 = None
                    try:
                        value_151 = local_t2p_l2657_81f0b54e1b_97
                        if value_151 is None:
                            raise PortableFault(1, None)
                        value_152 = value_151._value if not value_151._state else value_151.get()
                        value_150 = value_152
                    except PortableFault as value_153:
                        value_149 = value_153
                        value_150 = None
                    value_154 = local_t2p_l2661_654e6cf3ca_137
                    value_155 = value_154
                    if math.isnan(value_155):
                        value_155 = 0
                    elif math.isinf(value_155):
                        value_155 = ((1 << 64) - 1) if value_155 > 0 else 0
                    else:
                        value_155 = int(value_155)
                    value_156 = int(value_155) & ((1 << 64) - 1)
                    value_157 = local_t2p_l2660_ddefda8e71_112
                    if value_149 is not None:
                        raise value_149
                    if value_156 < 0 or value_156 >= len(value_150.cells):
                        raise PortableFault(1, None)
                    value_150.cells[value_156].value = value_157
                else:
                    value_158 = local_t2p_l2658_93bafbe743_100
                    if value_158 is None:
                        raise PortableFault(1, None)
                    value_159 = value_158._value if not value_158._state else value_158.get()
                    value_160 = -(1.0)
                    value_161 = value_159.capacity
                    try:
                        value_159.cells.append(_Cell(value_160))
                        value_162 = len(value_159.cells)
                        value_159.capacity = value_161 if value_162 <= value_161 else max(value_162, max(1, value_161 * 2))
                        if value_159.capacity != value_161:
                            value_159.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_163 = local_t2p_l2660_ddefda8e71_112
                value_164 = value_163 + 1.0
                local_t2p_l2660_ddefda8e71_112 = value_164
            except _Continue:
                continue
            except _Break:
                break
        value_165 = local_t2p_l2648_5156f2e91c_1
        value_166 = local_t2p_l2659_61be9619bc_106
        value_167 = fn_t2p_rt_core_ts_entryHash_304121____4b06298fb6(state, value_165, value_166, True)
        value_168 = local_t2p_l2659_61be9619bc_106
        if value_168 == 0.0:
            value_169 = float('nan')
        else:
            try:
                value_169 = math.fmod(value_167, value_168)
            except ValueError:
                value_169 = float('nan')
        local_t2p_l2662_8ee177aea1_169 = value_169
        value_171 = local_t2p_l2657_81f0b54e1b_97
        if value_171 is None:
            raise PortableFault(1, None)
        value_172 = value_171._value if not value_171._state else value_171.get()
        value_173 = local_t2p_l2662_8ee177aea1_169
        value_174 = value_173
        if math.isnan(value_174):
            value_174 = 0
        elif math.isinf(value_174):
            value_174 = ((1 << 64) - 1) if value_174 > 0 else 0
        else:
            value_174 = int(value_174)
        value_175 = int(value_174) & ((1 << 64) - 1)
        if value_175 < 0 or value_175 >= len(value_172.cells):
            raise PortableFault(1, None)
        value_176 = value_172.cells[value_175]
        value_176 = value_176._value if not value_176._state else value_176.get()
        local_t2p_l2663_5073f6205c_176 = value_176
        while True:
            value_178 = local_t2p_l2663_5073f6205c_176
            value_179 = value_178 >= 0.0
            value_180 = value_179
            if value_179:
                value_181 = local_t2p_l2647_a934dd05c8_0
                if value_181 is None:
                    raise PortableFault(1, None)
                value_182 = value_181._value if not value_181._state else value_181.get()
                value_183 = (value_182._fields[2].get() if value_182._addressed & (1 << 2) else value_182._fields[2])
                if value_183 is None:
                    raise PortableFault(1, None)
                value_184 = value_183._value if not value_183._state else value_183.get()
                value_185 = local_t2p_l2663_5073f6205c_176
                value_186 = value_185
                if math.isnan(value_186):
                    value_186 = 0
                elif math.isinf(value_186):
                    value_186 = ((1 << 64) - 1) if value_186 > 0 else 0
                else:
                    value_186 = int(value_186)
                value_187 = int(value_186) & ((1 << 64) - 1)
                if value_187 < 0 or value_187 >= len(value_184.cells):
                    raise PortableFault(1, None)
                value_188 = value_184.cells[value_187]
                value_188 = value_188._value if not value_188._state else value_188.get()
                value_189 = not (value_188)
                value_180 = value_189
            value_190 = value_180
            if not value_190:
                break
            try:
                value_191 = local_t2p_l2658_93bafbe743_100
                if value_191 is None:
                    raise PortableFault(1, None)
                value_192 = value_191._value if not value_191._state else value_191.get()
                value_193 = local_t2p_l2663_5073f6205c_176
                value_194 = value_193
                if math.isnan(value_194):
                    value_194 = 0
                elif math.isinf(value_194):
                    value_194 = ((1 << 64) - 1) if value_194 > 0 else 0
                else:
                    value_194 = int(value_194)
                value_195 = int(value_194) & ((1 << 64) - 1)
                if value_195 < 0 or value_195 >= len(value_192.cells):
                    raise PortableFault(1, None)
                value_196 = value_192.cells[value_195]
                value_196 = value_196._value if not value_196._state else value_196.get()
                local_t2p_l2663_5073f6205c_176 = value_196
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
        value_197 = None
        try:
            value_199 = local_t2p_l2657_81f0b54e1b_97
            if value_199 is None:
                raise PortableFault(1, None)
            value_200 = value_199._value if not value_199._state else value_199.get()
            value_198 = value_200
        except PortableFault as value_201:
            value_197 = value_201
            value_198 = None
        value_202 = local_t2p_l2662_8ee177aea1_169
        value_203 = value_202
        if math.isnan(value_203):
            value_203 = 0
        elif math.isinf(value_203):
            value_203 = ((1 << 64) - 1) if value_203 > 0 else 0
        else:
            value_203 = int(value_203)
        value_204 = int(value_203) & ((1 << 64) - 1)
        value_205 = local_t2p_l2663_5073f6205c_176
        if value_197 is not None:
            raise value_197
        if value_204 < 0 or value_204 >= len(value_198.cells):
            raise PortableFault(1, None)
        value_198.cells[value_204].value = value_205
        while True:
            value_206 = local_t2p_l2663_5073f6205c_176
            value_207 = value_206 >= 0.0
            value_208 = value_207
            if not value_208:
                break
            try:
                value_209 = local_t2p_l2647_a934dd05c8_0
                if value_209 is None:
                    raise PortableFault(1, None)
                value_210 = value_209._value if not value_209._state else value_209.get()
                value_211 = (value_210._fields[2].get() if value_210._addressed & (1 << 2) else value_210._fields[2])
                if value_211 is None:
                    raise PortableFault(1, None)
                value_212 = value_211._value if not value_211._state else value_211.get()
                value_213 = local_t2p_l2663_5073f6205c_176
                value_214 = value_213
                if math.isnan(value_214):
                    value_214 = 0
                elif math.isinf(value_214):
                    value_214 = ((1 << 64) - 1) if value_214 > 0 else 0
                else:
                    value_214 = int(value_214)
                value_215 = int(value_214) & ((1 << 64) - 1)
                if value_215 < 0 or value_215 >= len(value_212.cells):
                    raise PortableFault(1, None)
                value_216 = value_212.cells[value_215]
                value_216 = value_216._value if not value_216._state else value_216.get()
                value_217 = value_216
                if value_216:
                    value_218 = local_t2p_l2647_a934dd05c8_0
                    if value_218 is None:
                        raise PortableFault(1, None)
                    value_219 = value_218._value if not value_218._state else value_218.get()
                    value_220 = (value_219._fields[0].get() if value_219._addressed & (1 << 0) else value_219._fields[0])
                    if value_220 is None:
                        raise PortableFault(1, None)
                    value_221 = value_220._value if not value_220._state else value_220.get()
                    value_222 = local_t2p_l2663_5073f6205c_176
                    value_223 = value_222
                    if math.isnan(value_223):
                        value_223 = 0
                    elif math.isinf(value_223):
                        value_223 = ((1 << 64) - 1) if value_223 > 0 else 0
                    else:
                        value_223 = int(value_223)
                    value_224 = int(value_223) & ((1 << 64) - 1)
                    if value_224 < 0 or value_224 >= len(value_221.cells):
                        raise PortableFault(1, None)
                    value_225 = value_221.cells[value_224]
                    value_225 = value_225._value if not value_225._state else value_225.get()
                    value_226 = local_t2p_l2648_5156f2e91c_1
                    value_227 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178(state, value_225, value_226, True)
                    value_217 = value_227
                if value_217:
                    value_228 = local_t2p_l2663_5073f6205c_176
                    return value_228
                else:
                    pass
                value_229 = local_t2p_l2658_93bafbe743_100
                if value_229 is None:
                    raise PortableFault(1, None)
                value_230 = value_229._value if not value_229._state else value_229.get()
                value_231 = local_t2p_l2663_5073f6205c_176
                value_232 = value_231
                if math.isnan(value_232):
                    value_232 = 0
                elif math.isinf(value_232):
                    value_232 = ((1 << 64) - 1) if value_232 > 0 else 0
                else:
                    value_232 = int(value_232)
                value_233 = int(value_232) & ((1 << 64) - 1)
                if value_233 < 0 or value_233 >= len(value_230.cells):
                    raise PortableFault(1, None)
                value_234 = value_230.cells[value_233]
                value_234 = value_234._value if not value_234._state else value_234.get()
                local_t2p_l2663_5073f6205c_176 = value_234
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
        value_235 = -(1.0)
        return value_235
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca = False
def fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca(state, local_t2p_l2671_a152dd866f_0, local_t2p_l2672_71cba14d80_1, local_t2p_l2673_d95e56851b_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca"
    if not _by_value:
        local_t2p_l2671_a152dd866f_0 = local_t2p_l2671_a152dd866f_0._value if not local_t2p_l2671_a152dd866f_0._state else local_t2p_l2671_a152dd866f_0.get()
        local_t2p_l2672_71cba14d80_1 = local_t2p_l2672_71cba14d80_1._value if not local_t2p_l2672_71cba14d80_1._state else local_t2p_l2672_71cba14d80_1.get()
        local_t2p_l2673_d95e56851b_2 = local_t2p_l2673_d95e56851b_2._value if not local_t2p_l2673_d95e56851b_2._state else local_t2p_l2673_d95e56851b_2.get()
    global _linked_fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca = True
    try:
        value_4 = local_t2p_l2671_a152dd866f_0
        value_5 = local_t2p_l2672_71cba14d80_1
        value_6 = fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898(state, value_4, value_5, True)
        local_t2p_l2674_2ea4419074_6 = value_6
        value_8 = local_t2p_l2674_2ea4419074_6
        value_9 = value_8 >= 0.0
        if value_9:
            value_10 = None
            try:
                value_12 = local_t2p_l2671_a152dd866f_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_11 = value_15
            except PortableFault as value_16:
                value_10 = value_16
                value_11 = None
            value_17 = local_t2p_l2674_2ea4419074_6
            value_18 = value_17
            if math.isnan(value_18):
                value_18 = 0
            elif math.isinf(value_18):
                value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
            else:
                value_18 = int(value_18)
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = local_t2p_l2673_d95e56851b_2
            if value_10 is not None:
                raise value_10
            if value_19 < 0 or value_19 >= len(value_11.cells):
                raise PortableFault(1, None)
            value_11.cells[value_19].value = value_20
            return None
        else:
            pass
        value_21 = local_t2p_l2671_a152dd866f_0
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = local_t2p_l2672_71cba14d80_1
        value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_normalizeKey_306188____684369ade5(state, value_25, True)
        value_27 = value_24.capacity
        try:
            value_24.cells.append(_Cell(value_26))
            value_28 = len(value_24.cells)
            value_24.capacity = value_27 if value_28 <= value_27 else max(value_28, max(1, value_27 * 2))
            if value_24.capacity != value_27:
                value_24.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_29 = local_t2p_l2671_a152dd866f_0
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = local_t2p_l2673_d95e56851b_2
        value_34 = value_32.capacity
        try:
            value_32.cells.append(_Cell(value_33))
            value_35 = len(value_32.cells)
            value_32.capacity = value_34 if value_35 <= value_34 else max(value_35, max(1, value_34 * 2))
            if value_32.capacity != value_34:
                value_32.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_36 = local_t2p_l2671_a152dd866f_0
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36._value if not value_36._state else value_36.get()
        value_38 = (value_37._fields[2].get() if value_37._addressed & (1 << 2) else value_37._fields[2])
        if value_38 is None:
            raise PortableFault(1, None)
        value_39 = value_38._value if not value_38._state else value_38.get()
        value_40 = value_39.capacity
        try:
            value_39.cells.append(_Cell(True))
            value_41 = len(value_39.cells)
            value_39.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
            if value_39.capacity != value_40:
                value_39.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_42 = None
        try:
            value_44 = local_t2p_l2671_a152dd866f_0
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_43 = value_45
        except PortableFault as value_46:
            value_42 = value_46
            value_43 = None
        value_47 = local_t2p_l2671_a152dd866f_0
        if value_47 is None:
            raise PortableFault(1, None)
        value_48 = value_47._value if not value_47._state else value_47.get()
        value_49 = (value_48._fields[3].get() if value_48._addressed & (1 << 3) else value_48._fields[3])
        value_50 = value_49 + 1.0
        if value_42 is not None:
            raise value_42
        value_43._cell(3).value = value_50
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsContinuationFrameDelete_2f9448dd74 = False
def fn_t2p_rt_core_ts_jsContinuationFrameDelete_2f9448dd74(state, local_t2p_l2693_d067ca8720_0, local_t2p_l2694_94d6806fe5_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsContinuationFrameDelete_2f9448dd74"
    if not _by_value:
        local_t2p_l2693_d067ca8720_0 = local_t2p_l2693_d067ca8720_0._value if not local_t2p_l2693_d067ca8720_0._state else local_t2p_l2693_d067ca8720_0.get()
        local_t2p_l2694_94d6806fe5_1 = local_t2p_l2694_94d6806fe5_1._value if not local_t2p_l2694_94d6806fe5_1._state else local_t2p_l2694_94d6806fe5_1.get()
    global _linked_fn_t2p_rt_core_ts_jsContinuationFrameDelete_2f9448dd74, unit_73e301235121, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsContinuationFrameDelete_2f9448dd74:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsContinuationFrameDelete_2f9448dd74 = True
    try:
        value_3 = local_t2p_l2693_d067ca8720_0
        value_4 = value_3.tag
        value_5 = value_4 != 0
        if value_5:
            value_6 = local_t2p_l2693_d067ca8720_0
            value_7 = unit_73e301235121.fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5(state, value_6, True)
            value_8 = local_t2p_l2694_94d6806fe5_1
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6(state, value_7, value_8, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mapSet_310069____49b31b456c = False
def fn_t2p_rt_core_ts_mapSet_310069____49b31b456c(state, local_t2p_l2705_9b2d67f8e4_0, local_t2p_l2706_55f5b296e8_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mapSet_310069____49b31b456c"
    if not _by_value:
        local_t2p_l2705_9b2d67f8e4_0 = local_t2p_l2705_9b2d67f8e4_0._value if not local_t2p_l2705_9b2d67f8e4_0._state else local_t2p_l2705_9b2d67f8e4_0.get()
        local_t2p_l2706_55f5b296e8_1 = local_t2p_l2706_55f5b296e8_1._value if not local_t2p_l2706_55f5b296e8_1._state else local_t2p_l2706_55f5b296e8_1.get()
    global _linked_fn_t2p_rt_core_ts_mapSet_310069____49b31b456c, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_mapSet_310069____49b31b456c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_mapSet_310069____49b31b456c = True
    try:
        value_3 = local_t2p_l2705_9b2d67f8e4_0
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_3, "set", True)
        value_5 = local_t2p_l2706_55f5b296e8_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = local_t2p_l2706_55f5b296e8_1
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 1.0, True)
        value_9 = fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca(state, value_4, value_6, value_8, True)
        value_10 = local_t2p_l2705_9b2d67f8e4_0
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mapValues_311468____a350ade676 = False
def fn_t2p_rt_core_ts_mapValues_311468____a350ade676(state, local_t2p_l2724_7a41f7a24a_0, local_t2p_l2725_184d5c3999_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mapValues_311468____a350ade676"
    if not _by_value:
        local_t2p_l2724_7a41f7a24a_0 = local_t2p_l2724_7a41f7a24a_0._value if not local_t2p_l2724_7a41f7a24a_0._state else local_t2p_l2724_7a41f7a24a_0.get()
    global _linked_fn_t2p_rt_core_ts_mapValues_311468____a350ade676, unit_4d89f1d7a209, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_mapValues_311468____a350ade676:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_mapValues_311468____a350ade676 = True
    try:
        value_3 = local_t2p_l2724_7a41f7a24a_0
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_3, "values", True)
        value_5 = local_t2p_l2724_7a41f7a24a_0
        value_6 = state.global_t2p_rt_core_ts_mapIteratorPrototype_2768_5dbad4a4b1
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_5, "map-values", value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsMapClass_313033____60d4aea09c = False
def fn_t2p_rt_core_ts_jsMapClass_313033____60d4aea09c(state):
    "Generated function: fn_t2p_rt_core_ts_jsMapClass_313033____60d4aea09c"
    global _linked_fn_t2p_rt_core_ts_jsMapClass_313033____60d4aea09c, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsMapClass_313033____60d4aea09c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsMapClass_313033____60d4aea09c = True
    try:
        value_1 = state.global_t2p_rt_core_ts_mapClassCache_14906____ac5f533b23
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424), (state, ))
            value_5 = value_4()
            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5(state, "Map", value_5, value_6, True)
            local_t2p_l2748_e8f13c4662_7 = value_7
            value_9 = local_t2p_l2748_e8f13c4662_7
            value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "prototype", True)
            local_t2p_l2749_60afa86d19_10 = value_10
            value_12 = local_t2p_l2749_60afa86d19_10
            value_13 = value_12.tag
            value_14 = value_13 == 7
            if value_14:
                value_15 = None
                try:
                    value_17 = local_t2p_l2749_60afa86d19_10
                    if value_17.tag != 7:
                        raise PortableFault(1, None)
                    value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18._value if not value_18._state else value_18.get()
                    value_16 = value_19
                except PortableFault as value_20:
                    value_15 = value_20
                    value_16 = None
                if value_15 is not None:
                    raise value_15
                value_16._cell(8).value = "Map"
                value_21 = local_t2p_l2749_60afa86d19_10
                if value_21.tag != 7:
                    raise PortableFault(1, None)
                value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
                def value_23():
                    def invoke(argument0, argument1):
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_mapGet_309866____156d056575(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_23()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_mapGet_309866____156d056575, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_mapGet_309866____156d056575), (state, ))
                value_24 = value_23()
                value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_22, "get", value_24, True)
                value_26 = local_t2p_l2749_60afa86d19_10
                if value_26.tag != 7:
                    raise PortableFault(1, None)
                value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
                def value_28():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_mapSet_310069____49b31b456c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_28()
                    return _Function(fn_t2p_rt_core_ts_mapSet_310069____49b31b456c, invoke, clone, state._function_code(fn_t2p_rt_core_ts_mapSet_310069____49b31b456c), (state, ))
                value_29 = value_28()
                value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_27, "set", value_29, True)
                value_31 = local_t2p_l2749_60afa86d19_10
                if value_31.tag != 7:
                    raise PortableFault(1, None)
                value_32 = (value_31._payload[0] if type(value_31._payload) is tuple else value_31._payload[0].get())
                def value_33():
                    def invoke(argument0, argument1):
                        return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_33()
                    return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091), (state, ))
                value_34 = value_33()
                value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_32, "has", value_34, True)
                value_36 = local_t2p_l2749_60afa86d19_10
                if value_36.tag != 7:
                    raise PortableFault(1, None)
                value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
                def value_38():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_mapDelete_310365____6f30f956b9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_38()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_mapDelete_310365____6f30f956b9, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_mapDelete_310365____6f30f956b9), (state, ))
                value_39 = value_38()
                value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_37, "delete", value_39, True)
                value_41 = local_t2p_l2749_60afa86d19_10
                if value_41.tag != 7:
                    raise PortableFault(1, None)
                value_42 = (value_41._payload[0] if type(value_41._payload) is tuple else value_41._payload[0].get())
                def value_43():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_mapClear_310522____291681afe0(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_43()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_mapClear_310522____291681afe0, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_mapClear_310522____291681afe0), (state, ))
                value_44 = value_43()
                value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_42, "clear", value_44, True)
                value_46 = local_t2p_l2749_60afa86d19_10
                if value_46.tag != 7:
                    raise PortableFault(1, None)
                value_47 = (value_46._payload[0] if type(value_46._payload) is tuple else value_46._payload[0].get())
                def value_48():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_mapForEach_310782____a131563907(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_48()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_mapForEach_310782____a131563907, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_mapForEach_310782____a131563907), (state, ))
                value_49 = value_48()
                value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_47, "forEach", value_49, True)
                value_51 = local_t2p_l2749_60afa86d19_10
                if value_51.tag != 7:
                    raise PortableFault(1, None)
                value_52 = (value_51._payload[0] if type(value_51._payload) is tuple else value_51._payload[0].get())
                def value_53():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_53()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f), (state, ))
                value_54 = value_53()
                value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_52, "keys", value_54, True)
                value_56 = local_t2p_l2749_60afa86d19_10
                if value_56.tag != 7:
                    raise PortableFault(1, None)
                value_57 = (value_56._payload[0] if type(value_56._payload) is tuple else value_56._payload[0].get())
                def value_58():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_mapValues_311468____a350ade676(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_58()
                    return _Function(fn_t2p_rt_core_ts_mapValues_311468____a350ade676, invoke, clone, state._function_code(fn_t2p_rt_core_ts_mapValues_311468____a350ade676), (state, ))
                value_59 = value_58()
                value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_57, "values", value_59, True)
                value_61 = local_t2p_l2749_60afa86d19_10
                if value_61.tag != 7:
                    raise PortableFault(1, None)
                value_62 = (value_61._payload[0] if type(value_61._payload) is tuple else value_61._payload[0].get())
                def value_63():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_mapEntries_311626____858903f545(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_63()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_mapEntries_311626____858903f545, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_mapEntries_311626____858903f545), (state, ))
                value_64 = value_63()
                value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_62, "entries", value_64, True)
                value_66 = local_t2p_l2749_60afa86d19_10
                if value_66.tag != 7:
                    raise PortableFault(1, None)
                value_67 = (value_66._payload[0] if type(value_66._payload) is tuple else value_66._payload[0].get())
                def value_68():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_68()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3), (state, ))
                value_69 = value_68()
                value_70 = fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "get size", value_69, True)
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_72 = fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_67, "size", value_70, value_71, False, True)
                value_73 = local_t2p_l2749_60afa86d19_10
                if value_73.tag != 7:
                    raise PortableFault(1, None)
                value_74 = (value_73._payload[0] if type(value_73._payload) is tuple else value_73._payload[0].get())
                value_75 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
                value_76 = local_t2p_l2749_60afa86d19_10
                value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_76, "entries", True)
                value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_74, value_75, value_77, False, True, True, True)
                value_79 = local_t2p_l2749_60afa86d19_10
                if value_79.tag != 7:
                    raise PortableFault(1, None)
                value_80 = (value_79._payload[0] if type(value_79._payload) is tuple else value_79._payload[0].get())
                value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_80, "Map.prototype", True)
            else:
                pass
            value_82 = local_t2p_l2748_e8f13c4662_7
            value_83 = value_82.tag
            value_84 = value_83 == 7
            if value_84:
                value_85 = local_t2p_l2748_e8f13c4662_7
                if value_85.tag != 7:
                    raise PortableFault(1, None)
                value_86 = (value_85._payload[0] if type(value_85._payload) is tuple else value_85._payload[0].get())
                value_87 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_86, "Map", True)
                value_88 = local_t2p_l2748_e8f13c4662_7
                value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717(state, value_88, True)
            else:
                pass
            value_90 = local_t2p_l2748_e8f13c4662_7
            state.global_t2p_rt_core_ts_mapClassCache_14906____ac5f533b23.value = value_90
        else:
            pass
        value_91 = state.global_t2p_rt_core_ts_mapClassCache_14906____ac5f533b23
        value_91 = value_91._value if not value_91._state else value_91.get()
        return value_91
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac = False
def fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, local_t2p_l2793_29f223a44c_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac"
    if not _by_value:
        local_t2p_l2793_29f223a44c_0 = local_t2p_l2793_29f223a44c_0._value if not local_t2p_l2793_29f223a44c_0._state else local_t2p_l2793_29f223a44c_0.get()
    global _linked_fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac = True
    try:
        value_2 = local_t2p_l2793_29f223a44c_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        if value_4:
            value_5 = local_t2p_l2793_29f223a44c_0
            if value_5.tag != 7:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
            value_9 = _storage._copy_f170232bf178d6(value_8, False)
            local_t2p_l2794_0ab71f0033_9 = value_9
            value_11 = local_t2p_l2794_0ab71f0033_9
            value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
            value_13 = value_12 == 28
            if value_13:
                value_14 = local_t2p_l2794_0ab71f0033_9
                if value_14.tag != 28:
                    raise PortableFault(1, None)
                value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
                local_t2p_l2795_9ff50ed9f5_15 = value_15
                while True:
                    value_17 = local_t2p_l2795_9ff50ed9f5_15
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17._value if not value_17._state else value_17.get()
                    value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
                    value_20 = local_t2p_l2795_9ff50ed9f5_15
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20._value if not value_20._state else value_20.get()
                    value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22._value if not value_22._state else value_22.get()
                    value_24 = len(value_23.cells)
                    value_25 = int(value_24) & ((1 << 64) - 1)
                    value_26 = float(value_25)
                    value_27 = value_19 < value_26
                    value_28 = value_27
                    if not value_28:
                        break
                    try:
                        value_29 = local_t2p_l2795_9ff50ed9f5_15
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29._value if not value_29._state else value_29.get()
                        value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31._value if not value_31._state else value_31.get()
                        value_33 = local_t2p_l2795_9ff50ed9f5_15
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33._value if not value_33._state else value_33.get()
                        value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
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
                        value_38 = value_32.cells[value_37]
                        value_38 = value_38._value if not value_38._state else value_38.get()
                        local_t2p_l2796_53cb465322_38 = value_38
                        value_40 = None
                        try:
                            value_42 = local_t2p_l2795_9ff50ed9f5_15
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42._value if not value_42._state else value_42.get()
                            value_41 = value_43
                        except PortableFault as value_44:
                            value_40 = value_44
                            value_41 = None
                        value_45 = local_t2p_l2795_9ff50ed9f5_15
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45._value if not value_45._state else value_45.get()
                        value_47 = (value_46._fields[2].get() if value_46._addressed & (1 << 2) else value_46._fields[2])
                        value_48 = value_47 + 1.0
                        if value_40 is not None:
                            raise value_40
                        value_41._cell(2).value = value_48
                        value_49 = local_t2p_l2795_9ff50ed9f5_15
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49._value if not value_49._state else value_49.get()
                        value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                        value_52 = local_t2p_l2796_53cb465322_38
                        value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_enumerationPresent_319166_dab7364ea7(state, value_51, value_52, True)
                        if value_53:
                            value_54 = None
                            try:
                                value_56 = local_t2p_l2795_9ff50ed9f5_15
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56._value if not value_56._state else value_56.get()
                                value_55 = value_57
                            except PortableFault as value_58:
                                value_54 = value_58
                                value_55 = None
                            value_59 = local_t2p_l2796_53cb465322_38
                            value_60 = value_59
                            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                            if value_54 is not None:
                                raise value_54
                            value_55._cell(3).value = value_61
                            return True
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
                value_62 = None
                try:
                    value_64 = local_t2p_l2795_9ff50ed9f5_15
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64._value if not value_64._state else value_64.get()
                    value_63 = value_65
                except PortableFault as value_66:
                    value_62 = value_66
                    value_63 = None
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                if value_62 is not None:
                    raise value_62
                value_63._cell(3).value = value_67
                return False
            else:
                pass
        else:
            pass
        value_68 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid private for-in state", True)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b = False
def fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b(state, local_t2p_l2967_7e3f89cce7_0, local_t2p_l2968_14d9bf9c0d_1, local_t2p_l2969_b7268b6272_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b"
    if not _by_value:
        local_t2p_l2967_7e3f89cce7_0 = local_t2p_l2967_7e3f89cce7_0._value if not local_t2p_l2967_7e3f89cce7_0._state else local_t2p_l2967_7e3f89cce7_0.get()
        local_t2p_l2968_14d9bf9c0d_1 = local_t2p_l2968_14d9bf9c0d_1._value if not local_t2p_l2968_14d9bf9c0d_1._state else local_t2p_l2968_14d9bf9c0d_1.get()
        local_t2p_l2969_b7268b6272_2 = local_t2p_l2969_b7268b6272_2._value if not local_t2p_l2969_b7268b6272_2._state else local_t2p_l2969_b7268b6272_2.get()
    global _linked_fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b = True
    try:
        value_4 = local_t2p_l2967_7e3f89cce7_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l2969_b7268b6272_2
            value_9 = value_8.tag
            value_10 = value_9 != 7
            value_7 = value_10
        if value_7:
            value_11 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing normalized property definition", True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l2969_b7268b6272_2
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_12, "enumerable", True)
        local_t2p_l2970_da61af7284_13 = value_13
        value_15 = local_t2p_l2970_da61af7284_13
        if value_15:
            value_17 = local_t2p_l2969_b7268b6272_2
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "enumerable", True)
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
            value_16 = value_19
        else:
            value_16 = False
        local_t2p_l2971_c8a9e9d2c3_19 = value_16
        value_21 = local_t2p_l2969_b7268b6272_2
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_21, "configurable", True)
        local_t2p_l2972_0f3ca9c1b4_22 = value_22
        value_24 = local_t2p_l2972_0f3ca9c1b4_22
        if value_24:
            value_26 = local_t2p_l2969_b7268b6272_2
            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "configurable", True)
            value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
            value_25 = value_28
        else:
            value_25 = False
        local_t2p_l2973_800e7dcfd4_28 = value_25
        value_30 = local_t2p_l2969_b7268b6272_2
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_30, "value", True)
        local_t2p_l2974_b2c5e57c59_31 = value_31
        value_33 = local_t2p_l2974_b2c5e57c59_31
        if value_33:
            value_35 = local_t2p_l2969_b7268b6272_2
            value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "value", True)
            value_34 = value_36
        else:
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_34 = value_37
        local_t2p_l2975_9375acc5e4_37 = value_34
        value_39 = local_t2p_l2969_b7268b6272_2
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_39, "writable", True)
        local_t2p_l2976_bea3835ac1_40 = value_40
        value_42 = local_t2p_l2976_bea3835ac1_40
        if value_42:
            value_44 = local_t2p_l2969_b7268b6272_2
            value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "writable", True)
            value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45, True)
            value_43 = value_46
        else:
            value_43 = False
        local_t2p_l2977_4caf908b11_46 = value_43
        value_48 = local_t2p_l2969_b7268b6272_2
        value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_48, "get", True)
        local_t2p_l2978_0c2ec2ebfe_49 = value_49
        value_51 = local_t2p_l2978_0c2ec2ebfe_49
        if value_51:
            value_53 = local_t2p_l2969_b7268b6272_2
            value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "get", True)
            value_52 = value_54
        else:
            value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_52 = value_55
        local_t2p_l2979_e598ed5474_55 = value_52
        value_57 = local_t2p_l2978_0c2ec2ebfe_49
        value_58 = value_57
        if value_57:
            value_59 = local_t2p_l2979_e598ed5474_55
            value_60 = value_59.tag
            value_61 = value_60 != 0
            value_58 = value_61
        value_62 = value_58
        if value_58:
            value_63 = local_t2p_l2979_e598ed5474_55
            value_64 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_63, True)
            value_65 = not (value_64)
            value_62 = value_65
        if value_62:
            value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Getter must be a function", True)
            return value_66
        else:
            pass
        value_67 = local_t2p_l2969_b7268b6272_2
        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_67, "set", True)
        local_t2p_l2980_0caf4e797e_68 = value_68
        value_70 = local_t2p_l2980_0caf4e797e_68
        if value_70:
            value_72 = local_t2p_l2969_b7268b6272_2
            value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, "set", True)
            value_71 = value_73
        else:
            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_71 = value_74
        local_t2p_l2981_b24843ea65_74 = value_71
        value_76 = local_t2p_l2980_0caf4e797e_68
        value_77 = value_76
        if value_76:
            value_78 = local_t2p_l2981_b24843ea65_74
            value_79 = value_78.tag
            value_80 = value_79 != 0
            value_77 = value_80
        value_81 = value_77
        if value_77:
            value_82 = local_t2p_l2981_b24843ea65_74
            value_83 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_82, True)
            value_84 = not (value_83)
            value_81 = value_84
        if value_81:
            value_85 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Setter must be a function", True)
            return value_85
        else:
            pass
        value_86 = local_t2p_l2978_0c2ec2ebfe_49
        value_87 = value_86
        if not value_86:
            value_88 = local_t2p_l2980_0caf4e797e_68
            value_87 = value_88
        local_t2p_l2982_bd5ce9c8b0_88 = value_87
        value_90 = local_t2p_l2974_b2c5e57c59_31
        value_91 = value_90
        if not value_90:
            value_92 = local_t2p_l2976_bea3835ac1_40
            value_91 = value_92
        local_t2p_l2983_3faeab1e86_92 = value_91
        value_94 = local_t2p_l2982_bd5ce9c8b0_88
        value_95 = value_94
        if value_94:
            value_96 = local_t2p_l2983_3faeab1e86_92
            value_95 = value_96
        if value_95:
            value_97 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Invalid property descriptor. Cannot both specify accessors and a value or writable attribute, #<Object>", True)
            return value_97
        else:
            pass
        value_98 = local_t2p_l2967_7e3f89cce7_0
        if value_98.tag != 7:
            raise PortableFault(1, None)
        value_99 = (value_98._payload[0] if type(value_98._payload) is tuple else value_98._payload[0].get())
        if value_99 is None:
            raise PortableFault(1, None)
        value_100 = value_99._value if not value_99._state else value_99.get()
        value_101 = (value_100._fields[6].get() if value_100._addressed & (1 << 6) else value_100._fields[6])
        value_102 = _storage._copy_f170232bf178d6(value_101, False)
        local_t2p_l2984_cbe4bb373e_102 = value_102
        value_104 = local_t2p_l2984_cbe4bb373e_102
        value_105 = _storage._read_tag_f170232bf178d6(value_104, None)
        value_106 = value_105 == 1
        if value_106:
            value_107 = local_t2p_l2967_7e3f89cce7_0
            value_108 = local_t2p_l2968_14d9bf9c0d_1
            value_109 = local_t2p_l2969_b7268b6272_2
            value_110 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9(state, value_107, value_108, value_109, True, True)
            value_111 = local_t2p_l2967_7e3f89cce7_0
            return value_111
        else:
            pass
        value_112 = local_t2p_l2984_cbe4bb373e_102
        value_113 = _storage._read_tag_f170232bf178d6(value_112, None)
        value_114 = value_113 == 36
        value_115 = value_114
        if value_114:
            value_116 = local_t2p_l2968_14d9bf9c0d_1
            value_117 = value_116.tag
            value_118 = value_117 == 4
            value_115 = value_118
        if value_115:
            value_119 = local_t2p_l2982_bd5ce9c8b0_88
            value_120 = value_119
            if not value_119:
                value_121 = local_t2p_l2974_b2c5e57c59_31
                value_122 = not (value_121)
                value_120 = value_122
            if value_120:
                value_123 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Window named-property descriptor needs its document protocol", True)
                return value_123
            else:
                pass
            value_124 = local_t2p_l2968_14d9bf9c0d_1
            if value_124.tag != 4:
                raise PortableFault(1, None)
            value_125 = (value_124._payload[0] if type(value_124._payload) is tuple else value_124._payload[0].get())
            value_126 = "Failed to set a named property '" + value_125
            value_127 = value_126 + "' on 'WindowProperties': Named property setter is not supported."
            value_128 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_127, True)
            return value_128
        else:
            pass
        value_129 = local_t2p_l2984_cbe4bb373e_102
        value_130 = _storage._read_tag_f170232bf178d6(value_129, None)
        value_131 = value_130 == 16
        if value_131:
            value_132 = local_t2p_l2984_cbe4bb373e_102
            if value_132.tag != 16:
                raise PortableFault(1, None)
            value_133 = (value_132._payload[4] if type(value_132._payload) is tuple else value_132._payload[4].get())
            value_134 = local_t2p_l2968_14d9bf9c0d_1
            value_135 = local_t2p_l2975_9375acc5e4_37
            value_136 = local_t2p_l2974_b2c5e57c59_31
            value_137 = value_136
            if value_136:
                value_138 = local_t2p_l2977_4caf908b11_46
                value_137 = value_138
            value_139 = value_137
            if value_137:
                value_140 = local_t2p_l2971_c8a9e9d2c3_19
                value_139 = value_140
            value_141 = value_139
            if value_139:
                value_142 = local_t2p_l2973_800e7dcfd4_28
                value_141 = value_142
            value_143 = local_t2p_l2982_bd5ce9c8b0_88
            if value_133 is None:
                raise PortableFault(1, None)
            value_144 = value_133.invoke(value_134, value_135, value_141, value_143)
            value_145 = local_t2p_l2967_7e3f89cce7_0
            return value_145
        else:
            pass
        value_146 = local_t2p_l2984_cbe4bb373e_102
        value_147 = _storage._read_tag_f170232bf178d6(value_146, None)
        value_148 = value_147 == 33
        value_149 = value_148
        if value_148:
            value_150 = local_t2p_l2984_cbe4bb373e_102
            if value_150.tag != 33:
                raise PortableFault(1, None)
            value_151 = (value_150._payload[0] if type(value_150._payload) is tuple else value_150._payload[0].get())
            value_152 = local_t2p_l2968_14d9bf9c0d_1
            value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_151, value_152, True)
            value_154 = -(2.0)
            value_155 = value_153 != value_154
            value_149 = value_155
        if value_149:
            value_156 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: defining a byte view element is not translated yet", True)
            return value_156
        else:
            pass
        value_157 = local_t2p_l2984_cbe4bb373e_102
        value_158 = _storage._read_tag_f170232bf178d6(value_157, None)
        value_159 = value_158 == 30
        value_160 = value_159
        if value_159:
            value_161 = local_t2p_l2968_14d9bf9c0d_1
            value_162 = value_161.tag
            value_163 = value_162 == 4
            value_160 = value_163
        if value_160:
            value_164 = local_t2p_l2984_cbe4bb373e_102
            if value_164.tag != 30:
                raise PortableFault(1, None)
            value_165 = (value_164._payload[1] if type(value_164._payload) is tuple else value_164._payload[1].get())
            value_166 = local_t2p_l2968_14d9bf9c0d_1
            if value_166.tag != 4:
                raise PortableFault(1, None)
            value_167 = (value_166._payload[0] if type(value_166._payload) is tuple else value_166._payload[0].get())
            value_168 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_165, value_167, True)
            local_t2p_l2985_684f23c99a_168 = value_168
            value_170 = local_t2p_l2985_684f23c99a_168
            value_171 = value_170 < 0.0
            if value_171:
                value_172 = local_t2p_l2968_14d9bf9c0d_1
                value_173 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_172, True)
                value_174 = value_173 + ""
                value_175 = "Cannot redefine property: " + value_174
                value_176 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_175, True)
                return value_176
            else:
                pass
            value_177 = local_t2p_l2984_cbe4bb373e_102
            if value_177.tag != 30:
                raise PortableFault(1, None)
            value_178 = (value_177._payload[0] if type(value_177._payload) is tuple else value_177._payload[0].get())
            if value_178 is None:
                raise PortableFault(1, None)
            value_179 = value_178._value if not value_178._state else value_178.get()
            value_180 = local_t2p_l2985_684f23c99a_168
            value_181 = value_180
            if math.isnan(value_181):
                value_181 = 0
            elif math.isinf(value_181):
                value_181 = ((1 << 64) - 1) if value_181 > 0 else 0
            else:
                value_181 = int(value_181)
            value_182 = int(value_181) & ((1 << 64) - 1)
            if value_182 < 0 or value_182 >= len(value_179.cells):
                raise PortableFault(1, None)
            value_183 = value_179.cells[value_182]
            value_183 = value_183._value if not value_183._state else value_183.get()
            value_184 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_183, True, True)
            local_t2p_l2986_928f54bfa2_184 = value_184
            value_186 = local_t2p_l2972_0f3ca9c1b4_22
            value_187 = value_186
            if value_186:
                value_188 = local_t2p_l2973_800e7dcfd4_28
                value_187 = value_188
            value_189 = value_187
            if not value_187:
                value_190 = local_t2p_l2970_da61af7284_13
                value_191 = value_190
                if value_190:
                    value_192 = local_t2p_l2971_c8a9e9d2c3_19
                    value_193 = not (value_192)
                    value_191 = value_193
                value_189 = value_191
            value_194 = value_189
            if not value_189:
                value_195 = local_t2p_l2982_bd5ce9c8b0_88
                value_194 = value_195
            value_196 = value_194
            if not value_194:
                value_197 = local_t2p_l2976_bea3835ac1_40
                value_198 = value_197
                if value_197:
                    value_199 = local_t2p_l2977_4caf908b11_46
                    value_200 = not (value_199)
                    value_198 = value_200
                value_196 = value_198
            value_201 = value_196
            if not value_196:
                value_202 = local_t2p_l2974_b2c5e57c59_31
                value_203 = value_202
                if value_202:
                    value_204 = local_t2p_l2986_928f54bfa2_184
                    value_205 = local_t2p_l2975_9375acc5e4_37
                    value_206 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_204, value_205, True)
                    value_207 = not (value_206)
                    value_203 = value_207
                value_201 = value_203
            if value_201:
                value_208 = local_t2p_l2968_14d9bf9c0d_1
                value_209 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_208, True)
                value_210 = value_209 + ""
                value_211 = "Cannot redefine property: " + value_210
                value_212 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_211, True)
                return value_212
            else:
                pass
            value_213 = local_t2p_l2967_7e3f89cce7_0
            return value_213
        else:
            pass
        value_214 = local_t2p_l2984_cbe4bb373e_102
        value_215 = _storage._read_tag_f170232bf178d6(value_214, None)
        value_216 = value_215 == 3
        value_217 = value_216
        if value_216:
            value_218 = local_t2p_l2968_14d9bf9c0d_1
            value_219 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_218, "length", True)
            value_217 = value_219
        if value_217:
            value_220 = local_t2p_l2967_7e3f89cce7_0
            value_221 = local_t2p_l2974_b2c5e57c59_31
            value_222 = local_t2p_l2975_9375acc5e4_37
            value_223 = local_t2p_l2976_bea3835ac1_40
            value_224 = local_t2p_l2977_4caf908b11_46
            value_225 = local_t2p_l2971_c8a9e9d2c3_19
            value_226 = local_t2p_l2973_800e7dcfd4_28
            value_227 = local_t2p_l2982_bd5ce9c8b0_88
            value_228 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arrayDefineLength_60487___0047baf4be(state, value_220, value_221, value_222, value_223, value_224, value_225, value_226, value_227, True)
            return value_228
        else:
            pass
        value_229 = local_t2p_l2984_cbe4bb373e_102
        value_230 = _storage._read_tag_f170232bf178d6(value_229, None)
        value_231 = value_230 == 3
        value_232 = value_231
        if value_231:
            value_233 = local_t2p_l2968_14d9bf9c0d_1
            value_234 = value_233.tag
            value_235 = value_234 == 4
            value_232 = value_235
        if value_232:
            value_237 = local_t2p_l2968_14d9bf9c0d_1
            if value_237.tag != 4:
                raise PortableFault(1, None)
            value_238 = (value_237._payload[0] if type(value_237._payload) is tuple else value_237._payload[0].get())
            value_239 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_238, True)
            value_236 = value_239
        else:
            value_240 = -(1.0)
            value_236 = value_240
        local_t2p_l2987_500d4e8520_240 = value_236
        value_242 = local_t2p_l2984_cbe4bb373e_102
        value_243 = _storage._read_tag_f170232bf178d6(value_242, None)
        value_244 = value_243 == 3
        value_245 = value_244
        if value_244:
            value_246 = local_t2p_l2987_500d4e8520_240
            value_247 = local_t2p_l2984_cbe4bb373e_102
            if value_247.tag != 3:
                raise PortableFault(1, None)
            value_248 = (value_247._payload[2] if type(value_247._payload) is tuple else value_247._payload[2].get())
            if value_248 is None:
                raise PortableFault(1, None)
            value_249 = value_248._value if not value_248._state else value_248.get()
            value_250 = (value_249._fields[0].get() if value_249._addressed & (1 << 0) else value_249._fields[0])
            value_251 = value_246 >= value_250
            value_245 = value_251
        value_252 = value_245
        if value_245:
            value_253 = local_t2p_l2984_cbe4bb373e_102
            if value_253.tag != 3:
                raise PortableFault(1, None)
            value_254 = (value_253._payload[2] if type(value_253._payload) is tuple else value_253._payload[2].get())
            if value_254 is None:
                raise PortableFault(1, None)
            value_255 = value_254._value if not value_254._state else value_254.get()
            value_256 = (value_255._fields[4].get() if value_255._addressed & (1 << 4) else value_255._fields[4])
            value_257 = not (value_256)
            value_252 = value_257
        if value_252:
            value_258 = local_t2p_l2968_14d9bf9c0d_1
            value_259 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_258, True)
            value_260 = value_259 + ", object is not extensible"
            value_261 = "Cannot define property " + value_260
            value_262 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_261, True)
            return value_262
        else:
            pass
        value_263 = local_t2p_l2984_cbe4bb373e_102
        value_264 = _storage._read_tag_f170232bf178d6(value_263, None)
        value_265 = value_264 == 3
        value_266 = value_265
        if value_265:
            value_267 = local_t2p_l2987_500d4e8520_240
            value_268 = value_267 >= 0.0
            value_266 = value_268
        value_269 = value_266
        if value_266:
            value_270 = local_t2p_l2987_500d4e8520_240
            value_271 = local_t2p_l2984_cbe4bb373e_102
            if value_271.tag != 3:
                raise PortableFault(1, None)
            value_272 = (value_271._payload[0] if type(value_271._payload) is tuple else value_271._payload[0].get())
            if value_272 is None:
                raise PortableFault(1, None)
            value_273 = value_272._value if not value_272._state else value_272.get()
            value_274 = len(value_273.cells)
            value_275 = int(value_274) & ((1 << 64) - 1)
            value_276 = float(value_275)
            value_277 = value_270 < value_276
            value_269 = value_277
        value_278 = value_269
        if value_269:
            value_279 = local_t2p_l2984_cbe4bb373e_102
            if value_279.tag != 3:
                raise PortableFault(1, None)
            value_280 = (value_279._payload[1] if type(value_279._payload) is tuple else value_279._payload[1].get())
            if value_280 is None:
                raise PortableFault(1, None)
            value_281 = value_280._value if not value_280._state else value_280.get()
            value_282 = local_t2p_l2987_500d4e8520_240
            value_283 = value_282
            if math.isnan(value_283):
                value_283 = 0
            elif math.isinf(value_283):
                value_283 = ((1 << 64) - 1) if value_283 > 0 else 0
            else:
                value_283 = int(value_283)
            value_284 = int(value_283) & ((1 << 64) - 1)
            if value_284 < 0 or value_284 >= len(value_281.cells):
                raise PortableFault(1, None)
            value_285 = value_281.cells[value_284]
            value_285 = value_285._value if not value_285._state else value_285.get()
            value_278 = value_285
        local_t2p_l2988_e06f566516_285 = value_278
        value_287 = local_t2p_l2967_7e3f89cce7_0
        if value_287.tag != 7:
            raise PortableFault(1, None)
        value_288 = (value_287._payload[0] if type(value_287._payload) is tuple else value_287._payload[0].get())
        value_289 = local_t2p_l2968_14d9bf9c0d_1
        value_290 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_288, value_289, True)
        local_t2p_l2989_ac45644fe9_290 = value_290
        value_292 = local_t2p_l2988_e06f566516_285
        value_293 = not (value_292)
        value_294 = value_293
        if value_293:
            value_295 = local_t2p_l2989_ac45644fe9_290
            value_296 = value_295 < 0.0
            value_294 = value_296
        value_297 = value_294
        if value_294:
            value_298 = local_t2p_l2967_7e3f89cce7_0
            if value_298.tag != 7:
                raise PortableFault(1, None)
            value_299 = (value_298._payload[0] if type(value_298._payload) is tuple else value_298._payload[0].get())
            if value_299 is None:
                raise PortableFault(1, None)
            value_300 = value_299._value if not value_299._state else value_299.get()
            value_301 = (value_300._fields[9].get() if value_300._addressed & (1 << 9) else value_300._fields[9])
            value_302 = not (value_301)
            value_297 = value_302
        if value_297:
            value_303 = local_t2p_l2968_14d9bf9c0d_1
            value_304 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_303, True)
            value_305 = value_304 + ", object is not extensible"
            value_306 = "Cannot define property " + value_305
            value_307 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_306, True)
            return value_307
        else:
            pass
        value_308 = local_t2p_l2984_cbe4bb373e_102
        value_309 = _storage._read_tag_f170232bf178d6(value_308, None)
        value_310 = value_309 == 3
        value_311 = value_310
        if value_310:
            value_312 = local_t2p_l2988_e06f566516_285
            value_311 = value_312
        if value_311:
            value_314 = local_t2p_l2968_14d9bf9c0d_1
            value_315 = local_t2p_l2984_cbe4bb373e_102
            if value_315.tag != 3:
                raise PortableFault(1, None)
            value_316 = (value_315._payload[0] if type(value_315._payload) is tuple else value_315._payload[0].get())
            if value_316 is None:
                raise PortableFault(1, None)
            value_317 = value_316._value if not value_316._state else value_316.get()
            value_318 = local_t2p_l2987_500d4e8520_240
            value_319 = value_318
            if math.isnan(value_319):
                value_319 = 0
            elif math.isinf(value_319):
                value_319 = ((1 << 64) - 1) if value_319 > 0 else 0
            else:
                value_319 = int(value_319)
            value_320 = int(value_319) & ((1 << 64) - 1)
            if value_320 < 0 or value_320 >= len(value_317.cells):
                raise PortableFault(1, None)
            value_321 = value_317.cells[value_320]
            value_321 = value_321._value if not value_321._state else value_321.get()
            value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_324 = local_t2p_l2984_cbe4bb373e_102
            if value_324.tag != 3:
                raise PortableFault(1, None)
            value_325 = (value_324._payload[2] if type(value_324._payload) is tuple else value_324._payload[2].get())
            if value_325 is None:
                raise PortableFault(1, None)
            value_326 = value_325._value if not value_325._state else value_325.get()
            value_327 = (value_326._fields[2].get() if value_326._addressed & (1 << 2) else value_326._fields[2])
            value_328 = not (value_327)
            value_329 = local_t2p_l2984_cbe4bb373e_102
            if value_329.tag != 3:
                raise PortableFault(1, None)
            value_330 = (value_329._payload[2] if type(value_329._payload) is tuple else value_329._payload[2].get())
            if value_330 is None:
                raise PortableFault(1, None)
            value_331 = value_330._value if not value_330._state else value_330.get()
            value_332 = (value_331._fields[3].get() if value_331._addressed & (1 << 3) else value_331._fields[3])
            value_333 = not (value_332)
            value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_314, value_321, value_322, value_323, False, True, value_328, value_333, "")
            local_t2p_l2990_f665050296_334 = _Cell(value_334)
            value_336 = local_t2p_l2990_f665050296_334
            value_337 = value_336
            value_313 = value_337
        else:
            value_338 = local_t2p_l2989_ac45644fe9_290
            value_339 = value_338 >= 0.0
            if value_339:
                value_341 = local_t2p_l2967_7e3f89cce7_0
                if value_341.tag != 7:
                    raise PortableFault(1, None)
                value_342 = (value_341._payload[0] if type(value_341._payload) is tuple else value_341._payload[0].get())
                if value_342 is None:
                    raise PortableFault(1, None)
                value_343 = value_342._value if not value_342._state else value_342.get()
                value_344 = (value_343._fields[3].get() if value_343._addressed & (1 << 3) else value_343._fields[3])
                if value_344 is None:
                    raise PortableFault(1, None)
                value_345 = value_344._value if not value_344._state else value_344.get()
                value_346 = local_t2p_l2989_ac45644fe9_290
                value_347 = value_346
                if math.isnan(value_347):
                    value_347 = 0
                elif math.isinf(value_347):
                    value_347 = ((1 << 64) - 1) if value_347 > 0 else 0
                else:
                    value_347 = int(value_347)
                value_348 = int(value_347) & ((1 << 64) - 1)
                if value_348 < 0 or value_348 >= len(value_345.cells):
                    raise PortableFault(1, None)
                value_349 = value_345.cells[value_348]
                value_349 = value_349._value if not value_349._state else value_349.get()
                value_340 = value_349
            else:
                value_350 = local_t2p_l2968_14d9bf9c0d_1
                value_351 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_350, value_351, value_352, value_353, False, False, False, False, "")
                local_t2p_l2991_8388de3926_354 = _Cell(value_354)
                value_356 = local_t2p_l2991_8388de3926_354
                value_357 = value_356
                value_340 = value_357
            value_313 = value_340
        local_t2p_l2992_3109e5909f_357 = value_313
        value_359 = local_t2p_l2992_3109e5909f_357
        if value_359 is None:
            raise PortableFault(1, None)
        value_360 = value_359._value if not value_359._state else value_359.get()
        value_361 = (value_360._fields[4].get() if value_360._addressed & (1 << 4) else value_360._fields[4])
        value_362 = value_361
        if not value_361:
            value_363 = local_t2p_l2992_3109e5909f_357
            if value_363 is None:
                raise PortableFault(1, None)
            value_364 = value_363._value if not value_363._state else value_363.get()
            value_365 = (value_364._fields[8].get() if value_364._addressed & (1 << 8) else value_364._fields[8])
            value_366 = value_365 != ""
            value_362 = value_366
        if value_362:
            value_368 = local_t2p_l2992_3109e5909f_357
            if value_368 is None:
                raise PortableFault(1, None)
            value_369 = value_368._value if not value_368._state else value_368.get()
            value_370 = (value_369._fields[1].get() if value_369._addressed & (1 << 1) else value_369._fields[1])
            value_367 = value_370
        else:
            value_371 = local_t2p_l2967_7e3f89cce7_0
            if value_371.tag != 7:
                raise PortableFault(1, None)
            value_372 = (value_371._payload[0] if type(value_371._payload) is tuple else value_371._payload[0].get())
            value_373 = local_t2p_l2992_3109e5909f_357
            value_374 = unit_de618a50001c.fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931(state, value_372, value_373, True)
            value_367 = value_374
        local_t2p_l2993_e5cea47005_374 = value_367
        value_376 = local_t2p_l2982_bd5ce9c8b0_88
        value_377 = value_376
        if not value_376:
            value_378 = local_t2p_l2983_3faeab1e86_92
            value_379 = not (value_378)
            value_380 = value_379
            if value_379:
                value_381 = local_t2p_l2992_3109e5909f_357
                if value_381 is None:
                    raise PortableFault(1, None)
                value_382 = value_381._value if not value_381._state else value_381.get()
                value_383 = (value_382._fields[4].get() if value_382._addressed & (1 << 4) else value_382._fields[4])
                value_380 = value_383
            value_377 = value_380
        local_t2p_l2994_cd3209d387_383 = value_377
        local_t2p_l2995_862335a8ef_384 = True
        value_386 = local_t2p_l2988_e06f566516_285
        value_387 = value_386
        if not value_386:
            value_388 = local_t2p_l2989_ac45644fe9_290
            value_389 = value_388 >= 0.0
            value_387 = value_389
        value_390 = value_387
        if value_387:
            value_391 = local_t2p_l2992_3109e5909f_357
            if value_391 is None:
                raise PortableFault(1, None)
            value_392 = value_391._value if not value_391._state else value_391.get()
            value_393 = (value_392._fields[7].get() if value_392._addressed & (1 << 7) else value_392._fields[7])
            value_394 = not (value_393)
            value_390 = value_394
        if value_390:
            value_395 = local_t2p_l2992_3109e5909f_357
            if value_395 is None:
                raise PortableFault(1, None)
            value_396 = value_395._value if not value_395._state else value_395.get()
            value_397 = (value_396._fields[8].get() if value_396._addressed & (1 << 8) else value_396._fields[8])
            value_398 = value_397 != ""
            value_399 = value_398
            if value_398:
                value_400 = local_t2p_l2992_3109e5909f_357
                if value_400 is None:
                    raise PortableFault(1, None)
                value_401 = value_400._value if not value_400._state else value_400.get()
                value_402 = (value_401._fields[4].get() if value_401._addressed & (1 << 4) else value_401._fields[4])
                value_403 = value_402
                if value_402:
                    value_404 = local_t2p_l2978_0c2ec2ebfe_49
                    value_405 = value_404
                    if not value_404:
                        value_406 = local_t2p_l2980_0caf4e797e_68
                        value_405 = value_406
                    value_403 = value_405
                value_407 = value_403
                if not value_403:
                    value_408 = local_t2p_l2992_3109e5909f_357
                    if value_408 is None:
                        raise PortableFault(1, None)
                    value_409 = value_408._value if not value_408._state else value_408.get()
                    value_410 = (value_409._fields[4].get() if value_409._addressed & (1 << 4) else value_409._fields[4])
                    value_411 = not (value_410)
                    value_412 = value_411
                    if value_411:
                        value_413 = local_t2p_l2992_3109e5909f_357
                        if value_413 is None:
                            raise PortableFault(1, None)
                        value_414 = value_413._value if not value_413._state else value_413.get()
                        value_415 = (value_414._fields[6].get() if value_414._addressed & (1 << 6) else value_414._fields[6])
                        value_416 = not (value_415)
                        value_412 = value_416
                    value_417 = value_412
                    if value_412:
                        value_418 = local_t2p_l2974_b2c5e57c59_31
                        value_417 = value_418
                    value_407 = value_417
                value_399 = value_407
            if value_399:
                value_419 = local_t2p_l2992_3109e5909f_357
                if value_419 is None:
                    raise PortableFault(1, None)
                value_420 = value_419._value if not value_419._state else value_419.get()
                value_421 = (value_420._fields[8].get() if value_420._addressed & (1 << 8) else value_420._fields[8])
                value_422 = value_421 + " needs its original readonly descriptor value"
                value_423 = "t2p: " + value_422
                value_424 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_423, True)
                return value_424
            else:
                pass
            value_425 = local_t2p_l2972_0f3ca9c1b4_22
            value_426 = value_425
            if value_425:
                value_427 = local_t2p_l2973_800e7dcfd4_28
                value_426 = value_427
            value_428 = value_426
            if not value_426:
                value_429 = local_t2p_l2970_da61af7284_13
                value_430 = value_429
                if value_429:
                    value_431 = local_t2p_l2971_c8a9e9d2c3_19
                    value_432 = local_t2p_l2992_3109e5909f_357
                    if value_432 is None:
                        raise PortableFault(1, None)
                    value_433 = value_432._value if not value_432._state else value_432.get()
                    value_434 = (value_433._fields[5].get() if value_433._addressed & (1 << 5) else value_433._fields[5])
                    value_435 = value_431 != value_434
                    value_430 = value_435
                value_428 = value_430
            value_436 = value_428
            if not value_428:
                value_437 = local_t2p_l2994_cd3209d387_383
                value_438 = local_t2p_l2992_3109e5909f_357
                if value_438 is None:
                    raise PortableFault(1, None)
                value_439 = value_438._value if not value_438._state else value_438.get()
                value_440 = (value_439._fields[4].get() if value_439._addressed & (1 << 4) else value_439._fields[4])
                value_441 = value_437 != value_440
                value_436 = value_441
            if value_436:
                local_t2p_l2995_862335a8ef_384 = False
            else:
                pass
            value_442 = local_t2p_l2992_3109e5909f_357
            if value_442 is None:
                raise PortableFault(1, None)
            value_443 = value_442._value if not value_442._state else value_442.get()
            value_444 = (value_443._fields[4].get() if value_443._addressed & (1 << 4) else value_443._fields[4])
            if value_444:
                value_445 = local_t2p_l2978_0c2ec2ebfe_49
                value_446 = value_445
                if value_445:
                    value_447 = local_t2p_l2979_e598ed5474_55
                    value_448 = local_t2p_l2992_3109e5909f_357
                    if value_448 is None:
                        raise PortableFault(1, None)
                    value_449 = value_448._value if not value_448._state else value_448.get()
                    value_450 = (value_449._fields[2].get() if value_449._addressed & (1 << 2) else value_449._fields[2])
                    value_451 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_447, value_450, True)
                    value_452 = not (value_451)
                    value_446 = value_452
                value_453 = value_446
                if not value_446:
                    value_454 = local_t2p_l2980_0caf4e797e_68
                    value_455 = value_454
                    if value_454:
                        value_456 = local_t2p_l2981_b24843ea65_74
                        value_457 = local_t2p_l2992_3109e5909f_357
                        if value_457 is None:
                            raise PortableFault(1, None)
                        value_458 = value_457._value if not value_457._state else value_457.get()
                        value_459 = (value_458._fields[3].get() if value_458._addressed & (1 << 3) else value_458._fields[3])
                        value_460 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_456, value_459, True)
                        value_461 = not (value_460)
                        value_455 = value_461
                    value_453 = value_455
                if value_453:
                    local_t2p_l2995_862335a8ef_384 = False
                else:
                    pass
            else:
                value_462 = local_t2p_l2992_3109e5909f_357
                if value_462 is None:
                    raise PortableFault(1, None)
                value_463 = value_462._value if not value_462._state else value_462.get()
                value_464 = (value_463._fields[6].get() if value_463._addressed & (1 << 6) else value_463._fields[6])
                value_465 = not (value_464)
                if value_465:
                    value_466 = local_t2p_l2976_bea3835ac1_40
                    value_467 = value_466
                    if value_466:
                        value_468 = local_t2p_l2977_4caf908b11_46
                        value_467 = value_468
                    value_469 = value_467
                    if not value_467:
                        value_470 = local_t2p_l2974_b2c5e57c59_31
                        value_471 = value_470
                        if value_470:
                            value_472 = local_t2p_l2975_9375acc5e4_37
                            value_473 = local_t2p_l2993_e5cea47005_374
                            value_474 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_472, value_473, True)
                            value_475 = not (value_474)
                            value_471 = value_475
                        value_469 = value_471
                    if value_469:
                        local_t2p_l2995_862335a8ef_384 = False
                    else:
                        pass
                else:
                    pass
        else:
            pass
        value_476 = local_t2p_l2995_862335a8ef_384
        value_477 = not (value_476)
        if value_477:
            value_478 = local_t2p_l2968_14d9bf9c0d_1
            value_479 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_478, True)
            value_480 = value_479 + ""
            value_481 = "Cannot redefine property: " + value_480
            value_482 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_481, True)
            return value_482
        else:
            pass
        value_483 = local_t2p_l2994_cd3209d387_383
        value_484 = local_t2p_l2992_3109e5909f_357
        if value_484 is None:
            raise PortableFault(1, None)
        value_485 = value_484._value if not value_484._state else value_484.get()
        value_486 = (value_485._fields[4].get() if value_485._addressed & (1 << 4) else value_485._fields[4])
        value_487 = value_483 == value_486
        local_t2p_l2996_476de69057_487 = value_487
        value_489 = local_t2p_l2968_14d9bf9c0d_1
        value_490 = local_t2p_l2994_cd3209d387_383
        value_491 = local_t2p_l2996_476de69057_487
        value_492 = not (value_491)
        value_493 = value_492
        if not value_492:
            value_494 = local_t2p_l2994_cd3209d387_383
            value_495 = not (value_494)
            value_496 = value_495
            if value_495:
                value_497 = local_t2p_l2974_b2c5e57c59_31
                value_496 = value_497
            value_493 = value_496
        value_498 = value_493
        if not value_493:
            value_499 = local_t2p_l2994_cd3209d387_383
            value_500 = value_499
            if value_499:
                value_501 = local_t2p_l2978_0c2ec2ebfe_49
                value_500 = value_501
            value_502 = value_500
            if value_500:
                value_503 = local_t2p_l2980_0caf4e797e_68
                value_502 = value_503
            value_498 = value_502
        if value_498:
            value_504 = ""
        else:
            value_505 = local_t2p_l2992_3109e5909f_357
            if value_505 is None:
                raise PortableFault(1, None)
            value_506 = value_505._value if not value_505._state else value_505.get()
            value_507 = (value_506._fields[8].get() if value_506._addressed & (1 << 8) else value_506._fields[8])
            value_504 = value_507
        value_508 = local_t2p_l2974_b2c5e57c59_31
        if value_508:
            value_510 = local_t2p_l2975_9375acc5e4_37
            value_509 = value_510
        else:
            value_511 = local_t2p_l2996_476de69057_487
            if value_511:
                value_513 = local_t2p_l2993_e5cea47005_374
                value_512 = value_513
            else:
                value_514 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_512 = value_514
            value_509 = value_512
        value_515 = local_t2p_l2978_0c2ec2ebfe_49
        if value_515:
            value_517 = local_t2p_l2979_e598ed5474_55
            value_516 = value_517
        else:
            value_518 = local_t2p_l2996_476de69057_487
            if value_518:
                value_520 = local_t2p_l2992_3109e5909f_357
                if value_520 is None:
                    raise PortableFault(1, None)
                value_521 = value_520._value if not value_520._state else value_520.get()
                value_522 = (value_521._fields[2].get() if value_521._addressed & (1 << 2) else value_521._fields[2])
                value_519 = value_522
            else:
                value_523 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_519 = value_523
            value_516 = value_519
        value_524 = local_t2p_l2980_0caf4e797e_68
        if value_524:
            value_526 = local_t2p_l2981_b24843ea65_74
            value_525 = value_526
        else:
            value_527 = local_t2p_l2996_476de69057_487
            if value_527:
                value_529 = local_t2p_l2992_3109e5909f_357
                if value_529 is None:
                    raise PortableFault(1, None)
                value_530 = value_529._value if not value_529._state else value_529.get()
                value_531 = (value_530._fields[3].get() if value_530._addressed & (1 << 3) else value_530._fields[3])
                value_528 = value_531
            else:
                value_532 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_528 = value_532
            value_525 = value_528
        value_533 = local_t2p_l2976_bea3835ac1_40
        if value_533:
            value_535 = local_t2p_l2977_4caf908b11_46
            value_534 = value_535
        else:
            value_536 = local_t2p_l2996_476de69057_487
            if value_536:
                value_538 = local_t2p_l2992_3109e5909f_357
                if value_538 is None:
                    raise PortableFault(1, None)
                value_539 = value_538._value if not value_538._state else value_538.get()
                value_540 = (value_539._fields[6].get() if value_539._addressed & (1 << 6) else value_539._fields[6])
                value_537 = value_540
            else:
                value_537 = False
            value_534 = value_537
        value_541 = local_t2p_l2970_da61af7284_13
        if value_541:
            value_543 = local_t2p_l2971_c8a9e9d2c3_19
            value_542 = value_543
        else:
            value_544 = local_t2p_l2992_3109e5909f_357
            if value_544 is None:
                raise PortableFault(1, None)
            value_545 = value_544._value if not value_544._state else value_544.get()
            value_546 = (value_545._fields[5].get() if value_545._addressed & (1 << 5) else value_545._fields[5])
            value_542 = value_546
        value_547 = local_t2p_l2972_0f3ca9c1b4_22
        if value_547:
            value_549 = local_t2p_l2973_800e7dcfd4_28
            value_548 = value_549
        else:
            value_550 = local_t2p_l2992_3109e5909f_357
            if value_550 is None:
                raise PortableFault(1, None)
            value_551 = value_550._value if not value_550._state else value_550.get()
            value_552 = (value_551._fields[7].get() if value_551._addressed & (1 << 7) else value_551._fields[7])
            value_548 = value_552
        value_553 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_489, value_509, value_516, value_525, value_490, value_542, value_534, value_548, value_504)
        local_t2p_l2997_9edd02748a_553 = _Cell(value_553)
        value_555 = local_t2p_l2997_9edd02748a_553
        value_556 = value_555
        local_t2p_l2998_84fcc5a97f_556 = value_556
        value_558 = local_t2p_l2984_cbe4bb373e_102
        value_559 = _storage._read_tag_f170232bf178d6(value_558, None)
        value_560 = value_559 == 3
        value_561 = value_560
        if value_560:
            value_562 = local_t2p_l2987_500d4e8520_240
            value_563 = value_562 >= 0.0
            value_561 = value_563
        if value_561:
            value_564 = local_t2p_l2967_7e3f89cce7_0
            if value_564.tag != 7:
                raise PortableFault(1, None)
            value_565 = (value_564._payload[0] if type(value_564._payload) is tuple else value_564._payload[0].get())
            value_566 = local_t2p_l2987_500d4e8520_240
            value_567 = local_t2p_l2998_84fcc5a97f_556
            value_568 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayStoreDescriptor_6152_f333db5d5c(state, value_565, value_566, value_567, True)
        else:
            value_569 = local_t2p_l2989_ac45644fe9_290
            value_570 = value_569 >= 0.0
            if value_570:
                value_571 = None
                try:
                    value_573 = local_t2p_l2967_7e3f89cce7_0
                    if value_573.tag != 7:
                        raise PortableFault(1, None)
                    value_574 = (value_573._payload[0] if type(value_573._payload) is tuple else value_573._payload[0].get())
                    if value_574 is None:
                        raise PortableFault(1, None)
                    value_575 = value_574._value if not value_574._state else value_574.get()
                    value_576 = (value_575._fields[3].get() if value_575._addressed & (1 << 3) else value_575._fields[3])
                    if value_576 is None:
                        raise PortableFault(1, None)
                    value_577 = value_576._value if not value_576._state else value_576.get()
                    value_572 = value_577
                except PortableFault as value_578:
                    value_571 = value_578
                    value_572 = None
                value_579 = local_t2p_l2989_ac45644fe9_290
                value_580 = value_579
                if math.isnan(value_580):
                    value_580 = 0
                elif math.isinf(value_580):
                    value_580 = ((1 << 64) - 1) if value_580 > 0 else 0
                else:
                    value_580 = int(value_580)
                value_581 = int(value_580) & ((1 << 64) - 1)
                value_582 = local_t2p_l2998_84fcc5a97f_556
                if value_571 is not None:
                    raise value_571
                if value_581 < 0 or value_581 >= len(value_572.cells):
                    raise PortableFault(1, None)
                value_572.cells[value_581].value = value_582
            else:
                value_583 = local_t2p_l2967_7e3f89cce7_0
                if value_583.tag != 7:
                    raise PortableFault(1, None)
                value_584 = (value_583._payload[0] if type(value_583._payload) is tuple else value_583._payload[0].get())
                if value_584 is None:
                    raise PortableFault(1, None)
                value_585 = value_584._value if not value_584._state else value_584.get()
                value_586 = (value_585._fields[3].get() if value_585._addressed & (1 << 3) else value_585._fields[3])
                if value_586 is None:
                    raise PortableFault(1, None)
                value_587 = value_586._value if not value_586._state else value_586.get()
                value_588 = local_t2p_l2998_84fcc5a97f_556
                value_589 = value_587.capacity
                try:
                    value_587.cells.append(_Cell(value_588))
                    value_590 = len(value_587.cells)
                    value_587.capacity = value_589 if value_590 <= value_589 else max(value_590, max(1, value_589 * 2))
                    if value_587.capacity != value_589:
                        value_587.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
        value_591 = local_t2p_l2982_bd5ce9c8b0_88
        if value_591:
            value_592 = local_t2p_l2968_14d9bf9c0d_1
            value_593 = value_592.tag
            value_594 = value_593 == 4
            if value_594:
                value_595 = local_t2p_l2967_7e3f89cce7_0
                if value_595.tag != 7:
                    raise PortableFault(1, None)
                value_596 = (value_595._payload[0] if type(value_595._payload) is tuple else value_595._payload[0].get())
                value_597 = local_t2p_l2968_14d9bf9c0d_1
                if value_597.tag != 4:
                    raise PortableFault(1, None)
                value_598 = (value_597._payload[0] if type(value_597._payload) is tuple else value_597._payload[0].get())
                value_599 = unit_73e301235121.fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14(state, value_596, value_598, True)
            else:
                pass
        else:
            value_600 = local_t2p_l2974_b2c5e57c59_31
            value_601 = value_600
            if value_600:
                value_602 = local_t2p_l2968_14d9bf9c0d_1
                value_603 = value_602.tag
                value_604 = value_603 == 4
                value_601 = value_604
            if value_601:
                value_605 = local_t2p_l2967_7e3f89cce7_0
                if value_605.tag != 7:
                    raise PortableFault(1, None)
                value_606 = (value_605._payload[0] if type(value_605._payload) is tuple else value_605._payload[0].get())
                value_607 = local_t2p_l2968_14d9bf9c0d_1
                if value_607.tag != 4:
                    raise PortableFault(1, None)
                value_608 = (value_607._payload[0] if type(value_607._payload) is tuple else value_607._payload[0].get())
                value_609 = local_t2p_l2975_9375acc5e4_37
                value_610 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_writeArgumentAlias_31640__e82919f517(state, value_606, value_608, value_609, True)
            else:
                pass
            value_611 = local_t2p_l2976_bea3835ac1_40
            value_612 = value_611
            if value_611:
                value_613 = local_t2p_l2977_4caf908b11_46
                value_614 = not (value_613)
                value_612 = value_614
            value_615 = value_612
            if value_612:
                value_616 = local_t2p_l2968_14d9bf9c0d_1
                value_617 = value_616.tag
                value_618 = value_617 == 4
                value_615 = value_618
            if value_615:
                value_619 = local_t2p_l2967_7e3f89cce7_0
                if value_619.tag != 7:
                    raise PortableFault(1, None)
                value_620 = (value_619._payload[0] if type(value_619._payload) is tuple else value_619._payload[0].get())
                value_621 = local_t2p_l2968_14d9bf9c0d_1
                if value_621.tag != 4:
                    raise PortableFault(1, None)
                value_622 = (value_621._payload[0] if type(value_621._payload) is tuple else value_621._payload[0].get())
                value_623 = unit_73e301235121.fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14(state, value_620, value_622, True)
            else:
                pass
        value_624 = local_t2p_l2967_7e3f89cce7_0
        return value_624
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1 = False
def fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1(state, local_t2p_l3090_17efc0000e_0, local_t2p_l3091_0ba2c82943_1, local_t2p_l3092_494ca6ec88_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1"
    if not _by_value:
        local_t2p_l3090_17efc0000e_0 = local_t2p_l3090_17efc0000e_0._value if not local_t2p_l3090_17efc0000e_0._state else local_t2p_l3090_17efc0000e_0.get()
        local_t2p_l3091_0ba2c82943_1 = local_t2p_l3091_0ba2c82943_1._value if not local_t2p_l3091_0ba2c82943_1._state else local_t2p_l3091_0ba2c82943_1.get()
        local_t2p_l3092_494ca6ec88_2 = local_t2p_l3092_494ca6ec88_2._value if not local_t2p_l3092_494ca6ec88_2._state else local_t2p_l3092_494ca6ec88_2.get()
    global _linked_fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1 = True
    try:
        value_4 = local_t2p_l3090_17efc0000e_0
        value_5 = local_t2p_l3091_0ba2c82943_1
        value_6 = local_t2p_l3092_494ca6ec88_2
        value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_4, value_5, value_6, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755 = False
def fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, local_t2p_l3203_dc7cdf746b_0, local_t2p_l3204_6d3c2657b4_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755"
    if not _by_value:
        local_t2p_l3203_dc7cdf746b_0 = local_t2p_l3203_dc7cdf746b_0._value if not local_t2p_l3203_dc7cdf746b_0._state else local_t2p_l3203_dc7cdf746b_0.get()
        local_t2p_l3204_6d3c2657b4_1 = local_t2p_l3204_6d3c2657b4_1._value if not local_t2p_l3204_6d3c2657b4_1._state else local_t2p_l3204_6d3c2657b4_1.get()
    global _linked_fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755 = True
    try:
        value_3 = local_t2p_l3203_dc7cdf746b_0
        value_4 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_3, "default", True)
        local_t2p_l3205_57510d8be1_4 = value_4
        value_6 = local_t2p_l3204_6d3c2657b4_1
        value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_6, "default", True)
        local_t2p_l3206_86e2320245_7 = value_7
        value_9 = local_t2p_l3205_57510d8be1_4
        value_10 = value_9.tag
        value_11 = value_10 == 5
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l3206_86e2320245_7
            value_14 = value_13.tag
            value_15 = value_14 == 5
            value_12 = value_15
        if value_12:
            value_16 = local_t2p_l3205_57510d8be1_4
            value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_16, True)
            local_t2p_l3207_a50bf9ca46_17 = value_17
            value_19 = local_t2p_l3206_86e2320245_7
            value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_19, True)
            local_t2p_l3208_8c1ef64650_20 = value_20
            local_t2p_l3209_b4a043f9b4_21 = 0.0
            while True:
                value_23 = local_t2p_l3209_b4a043f9b4_21
                value_24 = local_t2p_l3208_8c1ef64650_20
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
                    value_31 = local_t2p_l3207_a50bf9ca46_17
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = local_t2p_l3208_8c1ef64650_20
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = local_t2p_l3209_b4a043f9b4_21
                    value_36 = value_35
                    if math.isnan(value_36):
                        value_36 = 0
                    elif math.isinf(value_36):
                        value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                    else:
                        value_36 = int(value_36)
                    value_37 = int(value_36) & ((1 << 64) - 1)
                    if value_37 < 0 or value_37 >= len(value_34.cells):
                        raise PortableFault(1, None)
                    value_38 = value_34.cells[value_37]
                    value_38 = value_38._value if not value_38._state else value_38.get()
                    value_39 = value_32.capacity
                    try:
                        value_32.cells.append(_Cell(value_38))
                        value_40 = len(value_32.cells)
                        value_32.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                        if value_32.capacity != value_39:
                            value_32.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_41 = local_t2p_l3209_b4a043f9b4_21
                    value_42 = value_41 + 1.0
                    local_t2p_l3209_b4a043f9b4_21 = value_42
                except _Continue:
                    continue
                except _Break:
                    break
            value_43 = local_t2p_l3207_a50bf9ca46_17
            value_44 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStringOfUnits_161357____bcfe45a629(state, value_43, True)
            return value_44
        else:
            pass
        value_45 = local_t2p_l3205_57510d8be1_4
        value_46 = value_45.tag
        value_47 = value_46 == 4
        value_48 = value_47
        if not value_47:
            value_49 = local_t2p_l3206_86e2320245_7
            value_50 = value_49.tag
            value_51 = value_50 == 4
            value_48 = value_51
        if value_48:
            value_52 = local_t2p_l3205_57510d8be1_4
            value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_52, True)
            value_54 = local_t2p_l3206_86e2320245_7
            value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_54, True)
            value_56 = value_53 + value_55
            value_57 = value_56
            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
            return value_58
        else:
            pass
        value_59 = local_t2p_l3205_57510d8be1_4
        value_60 = value_59.tag
        value_61 = value_60 == 8
        value_62 = value_61
        if not value_61:
            value_63 = local_t2p_l3206_86e2320245_7
            value_64 = value_63.tag
            value_65 = value_64 == 8
            value_62 = value_65
        if value_62:
            value_66 = local_t2p_l3205_57510d8be1_4
            value_67 = local_t2p_l3206_86e2320245_7
            value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e(state, "Add", value_66, value_67, True)
            return value_68
        else:
            pass
        value_69 = local_t2p_l3205_57510d8be1_4
        value_70 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_69, True)
        value_71 = local_t2p_l3206_86e2320245_7
        value_72 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_71, True)
        value_73 = value_70 + value_72
        value_74 = value_73
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_74,))
        return value_75
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9 = False
def fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, local_t2p_l3218_b80922c4e0_0, local_t2p_l3219_aebbd56fb5_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9"
    if not _by_value:
        local_t2p_l3218_b80922c4e0_0 = local_t2p_l3218_b80922c4e0_0._value if not local_t2p_l3218_b80922c4e0_0._state else local_t2p_l3218_b80922c4e0_0.get()
        local_t2p_l3219_aebbd56fb5_1 = local_t2p_l3219_aebbd56fb5_1._value if not local_t2p_l3219_aebbd56fb5_1._state else local_t2p_l3219_aebbd56fb5_1.get()
    global _linked_fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9 = True
    try:
        value_3 = local_t2p_l3218_b80922c4e0_0
        value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, value_3, True)
        value_5 = not (value_4)
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l3219_aebbd56fb5_1
            value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, value_7, True)
            value_9 = not (value_8)
            value_6 = value_9
        if value_6:
            value_10 = local_t2p_l3218_b80922c4e0_0
            value_11 = local_t2p_l3219_aebbd56fb5_1
            value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698(state, "Sub", value_10, value_11, True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l3218_b80922c4e0_0
        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_13, True)
        value_15 = local_t2p_l3219_aebbd56fb5_1
        value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_15, True)
        value_17 = value_14 - value_16
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mathRound_379397____d048948f22 = False
def fn_t2p_rt_core_ts_mathRound_379397____d048948f22(state, local_t2p_l3310_6abd56cffb_0, local_t2p_l3311_1e7ef4ad66_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mathRound_379397____d048948f22"
    if not _by_value:
        local_t2p_l3311_1e7ef4ad66_1 = local_t2p_l3311_1e7ef4ad66_1._value if not local_t2p_l3311_1e7ef4ad66_1._state else local_t2p_l3311_1e7ef4ad66_1.get()
    global _linked_fn_t2p_rt_core_ts_mathRound_379397____d048948f22, unit_4d89f1d7a209, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathRound_379397____d048948f22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathRound_379397____d048948f22 = True
    try:
        value_3 = local_t2p_l3311_1e7ef4ad66_1
        value_4 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberArg_379037____9d289b7155(state, value_3, 0.0, True)
        value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_roundNumber_378849____cc1a4aa1f8(state, value_4, True)
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_6,))
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mathLog_386792____1b409e751c = False
def fn_t2p_rt_core_ts_mathLog_386792____1b409e751c(state, local_t2p_l3413_019533262e_0, local_t2p_l3414_fd6500aaad_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mathLog_386792____1b409e751c"
    if not _by_value:
        local_t2p_l3414_fd6500aaad_1 = local_t2p_l3414_fd6500aaad_1._value if not local_t2p_l3414_fd6500aaad_1._state else local_t2p_l3414_fd6500aaad_1.get()
    global _linked_fn_t2p_rt_core_ts_mathLog_386792____1b409e751c, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mathLog_386792____1b409e751c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mathLog_386792____1b409e751c = True
    try:
        value_3 = local_t2p_l3414_fd6500aaad_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_4, True)
        local_t2p_l3415_db84b79d22_5 = value_5
        value_7 = local_t2p_l3415_db84b79d22_5
        value_8 = value_7 == 0.0
        if value_8:
            value_9 = -(1.0)
            if 0.0 == 0.0:
                value_10 = float('nan') if value_9 == 0.0 or math.isnan(value_9) else math.copysign(float('inf'), value_9 * math.copysign(1.0, 0.0))
            else:
                value_10 = value_9 / 0.0
            value_11 = value_10
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
            return value_12
        else:
            pass
        value_13 = local_t2p_l3415_db84b79d22_5
        value_14 = value_13 < 0.0
        if value_14:
            if 0.0 == 0.0:
                value_15 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_15 = 0.0 / 0.0
            value_16 = value_15
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
            return value_17
        else:
            pass
        value_18 = local_t2p_l3415_db84b79d22_5
        value_19 = local_t2p_l3415_db84b79d22_5
        value_20 = value_18 != value_19
        value_21 = value_20
        if not value_20:
            value_22 = local_t2p_l3415_db84b79d22_5
            if 0.0 == 0.0:
                value_23 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
            else:
                value_23 = 1.0 / 0.0
            value_24 = value_22 == value_23
            value_21 = value_24
        if value_21:
            value_25 = local_t2p_l3415_db84b79d22_5
            value_26 = value_25
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
            return value_27
        else:
            pass
        value_28 = local_t2p_l3415_db84b79d22_5
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_positiveLog_383178____c086122ddf(state, value_28, True)
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
        value_32 = value_31
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_32,))
        return value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7 = False
def fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7(state, local_t2p_l3427_fa9da9f98b_0, local_t2p_l3428_2a1a751935_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7"
    if not _by_value:
        local_t2p_l3427_fa9da9f98b_0 = local_t2p_l3427_fa9da9f98b_0._value if not local_t2p_l3427_fa9da9f98b_0._state else local_t2p_l3427_fa9da9f98b_0.get()
        local_t2p_l3428_2a1a751935_1 = local_t2p_l3428_2a1a751935_1._value if not local_t2p_l3428_2a1a751935_1._state else local_t2p_l3428_2a1a751935_1.get()
    global _linked_fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7, unit_4f29d38dbbfe, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7:
        from pcc_js.runtime.units.runtime_source import number_radix_df7785892e as unit_4f29d38dbbfe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7 = True
    try:
        value_3 = local_t2p_l3427_fa9da9f98b_0
        value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3(state, value_3, "toString", True)
        local_t2p_l3429_63710d4066_4 = value_4
        value_6 = local_t2p_l3428_2a1a751935_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l3430_8832e9f036_7 = value_7
        value_9 = local_t2p_l3430_8832e9f036_7
        value_10 = value_9.tag
        value_11 = value_10 == 0
        if value_11:
            value_12 = 10.0
        else:
            value_13 = local_t2p_l3430_8832e9f036_7
            value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_13, True)
            value_12 = value_14
        local_t2p_l3431_7efa26e397_14 = value_12
        value_16 = local_t2p_l3431_7efa26e397_14
        value_17 = value_16 < 2.0
        value_18 = value_17
        if not value_17:
            value_19 = local_t2p_l3431_7efa26e397_14
            value_20 = value_19 > 36.0
            value_18 = value_20
        if value_18:
            value_21 = fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_21, "toString() radix argument must be between 2 and 36", True)
            value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_22, True)
            return value_23
        else:
            pass
        value_24 = local_t2p_l3431_7efa26e397_14
        value_25 = value_24 == 10.0
        value_26 = value_25
        if not value_25:
            value_27 = local_t2p_l3429_63710d4066_4
            value_28 = local_t2p_l3429_63710d4066_4
            value_29 = value_27 != value_28
            value_26 = value_29
        value_30 = value_26
        if not value_26:
            value_31 = local_t2p_l3429_63710d4066_4
            if 0.0 == 0.0:
                value_32 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
            else:
                value_32 = 1.0 / 0.0
            value_33 = value_31 == value_32
            value_30 = value_33
        value_34 = value_30
        if not value_30:
            value_35 = local_t2p_l3429_63710d4066_4
            value_36 = -(1.0)
            if 0.0 == 0.0:
                value_37 = float('nan') if value_36 == 0.0 or math.isnan(value_36) else math.copysign(float('inf'), value_36 * math.copysign(1.0, 0.0))
            else:
                value_37 = value_36 / 0.0
            value_38 = value_35 == value_37
            value_34 = value_38
        value_39 = value_34
        if not value_34:
            value_40 = local_t2p_l3429_63710d4066_4
            value_41 = value_40 == 0.0
            value_39 = value_41
        if value_39:
            value_42 = local_t2p_l3429_63710d4066_4
            value_43 = value_42
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_43,))
            value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_44, True)
            value_46 = value_45
            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
            return value_47
        else:
            pass
        value_48 = local_t2p_l3429_63710d4066_4
        value_49 = local_t2p_l3431_7efa26e397_14
        value_50 = unit_4f29d38dbbfe.fn_t2p_rt_number_radix_ts_numberRadixText_8_c8308ce0d3(state, value_48, value_49, True)
        value_51 = value_50
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        return value_52
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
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
    try:
        def value_1():
            def invoke(argument0):
                return unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_static_fn_2340____194680a216(state, _Cell(argument0))
            def clone():
                return value_1()
            return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_static_fn_2340____194680a216, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_static_fn_2340____194680a216), (state, ))
        value_2 = value_1()
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(value_2)
        local_t2p_l0_f2d30b3280_3 = _Cell(value_3)
        value_5 = local_t2p_l0_f2d30b3280_3
        value_6 = value_5
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setClassCache_14957___ini_7fa22b53cc = False
def fn_t2p_rt_core_ts_setClassCache_14957___ini_7fa22b53cc(state):
    "Generated function: fn_t2p_rt_core_ts_setClassCache_14957___ini_7fa22b53cc"
    global _linked_fn_t2p_rt_core_ts_setClassCache_14957___ini_7fa22b53cc, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setClassCache_14957___ini_7fa22b53cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setClassCache_14957___ini_7fa22b53cc = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_scopeCompiler_76515___ini_d6a0864348 = False
def fn_t2p_rt_core_ts_scopeCompiler_76515___ini_d6a0864348(state):
    "Generated function: fn_t2p_rt_core_ts_scopeCompiler_76515___ini_d6a0864348"
    global _linked_fn_t2p_rt_core_ts_scopeCompiler_76515___ini_d6a0864348, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_scopeCompiler_76515___ini_d6a0864348:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_scopeCompiler_76515___ini_d6a0864348 = True
    try:
        def value_1():
            def invoke(argument0, argument1):
                return unit_eb829ee37b31.fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_1()
            return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5), (state, ))
        value_2 = value_1()
        return value_2
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_regExpHooks_164387___init_949ce23616 = False
def fn_t2p_rt_core_ts_regExpHooks_164387___init_949ce23616(state):
    "Generated function: fn_t2p_rt_core_ts_regExpHooks_164387___init_949ce23616"
    global _linked_fn_t2p_rt_core_ts_regExpHooks_164387___init_949ce23616, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_regExpHooks_164387___init_949ce23616:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_regExpHooks_164387___init_949ce23616 = True
    try:
        def value_1():
            def invoke(argument0, argument1):
                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_1()
            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef), (state, ))
        value_2 = value_1()
        def value_3():
            def invoke(argument0, argument1):
                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_3()
            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef), (state, ))
        value_4 = value_3()
        def value_5():
            def invoke(argument0, argument1):
                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_5()
            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef), (state, ))
        value_6 = value_5()
        def value_7():
            def invoke(argument0, argument1):
                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_7()
            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef), (state, ))
        value_8 = value_7()
        def value_9():
            def invoke(argument0, argument1):
                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_9()
            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef), (state, ))
        value_10 = value_9()
        def value_11():
            def invoke(argument0, argument1):
                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_11()
            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef), (state, ))
        value_12 = value_11()
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpHooks_164122____20a64bd140(value_2, value_4, value_6, value_8, value_10, value_12)
        local_t2p_l17_abcbcd630c_13 = _Cell(value_13)
        value_15 = local_t2p_l17_abcbcd630c_13
        value_16 = value_15
        return value_16
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_ignorableRanges_189416____646f77f041(state):
    "Generated function: fn_t2p_rt_core_ts_ignorableRanges_189416____646f77f041"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l22_ac72df1520_1 = _Cell(value_1)
        value_3 = local_t2p_l22_ac72df1520_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272839_done___ini_e4092a25e2 = False
def fn_t2p_rt_core_ts_t2p_top_272839_done___ini_e4092a25e2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272839_done___ini_e4092a25e2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272839_done___ini_e4092a25e2, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272839_done___ini_e4092a25e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_272839_done___ini_e4092a25e2 = True
    try:
        value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_272839____1098666691(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274809_done___ini_6c71560618 = False
def fn_t2p_rt_core_ts_t2p_top_274809_done___ini_6c71560618(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274809_done___ini_6c71560618"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274809_done___ini_6c71560618, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274809_done___ini_6c71560618:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_274809_done___ini_6c71560618 = True
    try:
        value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_274809____6bb29511c6(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275471_done___ini_731bcf3b2b = False
def fn_t2p_rt_core_ts_t2p_top_275471_done___ini_731bcf3b2b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275471_done___ini_731bcf3b2b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275471_done___ini_731bcf3b2b, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275471_done___ini_731bcf3b2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_275471_done___ini_731bcf3b2b = True
    try:
        value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_275471____352626e267(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_276416_done___ini_86d5f58129 = False
def fn_t2p_rt_core_ts_t2p_top_276416_done___ini_86d5f58129(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276416_done___ini_86d5f58129"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276416_done___ini_86d5f58129, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276416_done___ini_86d5f58129:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_276416_done___ini_86d5f58129 = True
    try:
        value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_276416____a65b513386(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakRefClassCache_294107__4089a83481 = False
def fn_t2p_rt_core_ts_weakRefClassCache_294107__4089a83481(state):
    "Generated function: fn_t2p_rt_core_ts_weakRefClassCache_294107__4089a83481"
    global _linked_fn_t2p_rt_core_ts_weakRefClassCache_294107__4089a83481, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakRefClassCache_294107__4089a83481:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakRefClassCache_294107__4089a83481 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

def fn_t2p_rt_core_ts_realmExitInstalled_404786_6b46562c4e(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_realmExitInstalled_404786_6b46562c4e"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result

_linked_fn_t2p_rt_core_ts_t2p_top_408485_done___ini_0be1643ba4 = False
def fn_t2p_rt_core_ts_t2p_top_408485_done___ini_0be1643ba4(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408485_done___ini_0be1643ba4"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408485_done___ini_0be1643ba4, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408485_done___ini_0be1643ba4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_408485_done___ini_0be1643ba4 = True
    try:
        value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_408485____01c9b30e15(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408669_done___ini_d3c79f4839 = False
def fn_t2p_rt_core_ts_t2p_top_408669_done___ini_d3c79f4839(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408669_done___ini_d3c79f4839"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408669_done___ini_d3c79f4839, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408669_done___ini_d3c79f4839:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_408669_done___ini_d3c79f4839 = True
    try:
        value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_408669____91ea17ad9b(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
