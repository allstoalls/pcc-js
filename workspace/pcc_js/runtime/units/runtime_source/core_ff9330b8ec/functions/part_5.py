# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c = False
def fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c"
    if not _by_value:
        local_t2p_l114_c1b047f1d0_0 = local_t2p_l114_c1b047f1d0_0._value if not local_t2p_l114_c1b047f1d0_0._state else local_t2p_l114_c1b047f1d0_0.get()
        local_t2p_l115_7d3eede67d_1 = local_t2p_l115_7d3eede67d_1._value if not local_t2p_l115_7d3eede67d_1._state else local_t2p_l115_7d3eede67d_1.get()
    global _linked_fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c = True
    try:
        value_3 = local_t2p_l114_c1b047f1d0_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5.invoke()
        value_7 = not (value_6)
        if value_7:
            value_8 = local_t2p_l115_7d3eede67d_1
            if value_8:
                value_10 = local_t2p_l114_c1b047f1d0_0
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10._value if not value_10._state else value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                value_13 = value_12 + " is not defined"
                value_14 = "" + value_13
                value_9 = value_14
            else:
                value_15 = local_t2p_l114_c1b047f1d0_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                value_18 = value_17 + "' before initialization"
                value_19 = "Cannot access '" + value_18
                value_9 = value_19
            value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8(state, value_9, True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l114_c1b047f1d0_0
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23.invoke()
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414 = False
def fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414(state, local_t2p_l248_babe08786a_0, local_t2p_l249_fdaedc4341_1, local_t2p_l250_56655f14ae_2, local_t2p_l251_ee109d0e5e_3, local_t2p_l252_8ef0626be3_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414"
    if not _by_value:
        local_t2p_l248_babe08786a_0 = local_t2p_l248_babe08786a_0._value if not local_t2p_l248_babe08786a_0._state else local_t2p_l248_babe08786a_0.get()
        local_t2p_l249_fdaedc4341_1 = local_t2p_l249_fdaedc4341_1._value if not local_t2p_l249_fdaedc4341_1._state else local_t2p_l249_fdaedc4341_1.get()
        local_t2p_l250_56655f14ae_2 = local_t2p_l250_56655f14ae_2._value if not local_t2p_l250_56655f14ae_2._state else local_t2p_l250_56655f14ae_2.get()
        local_t2p_l251_ee109d0e5e_3 = local_t2p_l251_ee109d0e5e_3._value if not local_t2p_l251_ee109d0e5e_3._state else local_t2p_l251_ee109d0e5e_3.get()
        local_t2p_l252_8ef0626be3_4 = local_t2p_l252_8ef0626be3_4._value if not local_t2p_l252_8ef0626be3_4._state else local_t2p_l252_8ef0626be3_4.get()
    global _linked_fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414 = True
    try:
        value_6 = local_t2p_l248_babe08786a_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
        value_9 = _storage._copy_f170232bf178d6(value_8, False)
        local_t2p_l253_976a7ba71d_9 = value_9
        value_11 = local_t2p_l253_976a7ba71d_9
        value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
        value_13 = value_12 == 36
        value_14 = value_13
        if value_13:
            value_15 = local_t2p_l249_fdaedc4341_1
            value_16 = value_15.tag
            value_17 = value_16 == 4
            value_14 = value_17
        if value_14:
            value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Window named-property accessor definition needs its document protocol", True)
            return None
        else:
            pass
        value_19 = local_t2p_l253_976a7ba71d_9
        value_20 = _storage._read_tag_f170232bf178d6(value_19, None)
        value_21 = value_20 == 16
        if value_21:
            value_22 = local_t2p_l253_976a7ba71d_9
            if value_22.tag != 16:
                raise PortableFault(1, None)
            value_23 = (value_22._payload[4] if type(value_22._payload) is tuple else value_22._payload[4].get())
            value_24 = local_t2p_l249_fdaedc4341_1
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            if value_23 is None:
                raise PortableFault(1, None)
            value_26 = value_23.invoke(value_24, value_25, False, True)
            return None
        else:
            pass
        value_27 = local_t2p_l253_976a7ba71d_9
        value_28 = _storage._read_tag_f170232bf178d6(value_27, None)
        value_29 = value_28 == 30
        value_30 = value_29
        if value_29:
            value_31 = local_t2p_l249_fdaedc4341_1
            value_32 = value_31.tag
            value_33 = value_32 == 4
            value_30 = value_33
        if value_30:
            value_34 = local_t2p_l253_976a7ba71d_9
            if value_34.tag != 30:
                raise PortableFault(1, None)
            value_35 = (value_34._payload[1] if type(value_34._payload) is tuple else value_34._payload[1].get())
            value_36 = local_t2p_l249_fdaedc4341_1
            if value_36.tag != 4:
                raise PortableFault(1, None)
            value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
            value_38 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_35, value_37, True)
            local_t2p_l254_9eb1c5a67d_38 = value_38
            value_40 = local_t2p_l254_9eb1c5a67d_38
            value_41 = value_40 >= 0.0
            if value_41:
                value_42 = local_t2p_l253_976a7ba71d_9
                if value_42.tag != 30:
                    raise PortableFault(1, None)
                value_43 = (value_42._payload[0] if type(value_42._payload) is tuple else value_42._payload[0].get())
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43._value if not value_43._state else value_43.get()
                value_45 = local_t2p_l254_9eb1c5a67d_38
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
                value_49 = fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_48, True, True)
            else:
                pass
            value_50 = local_t2p_l249_fdaedc4341_1
            value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_50, True)
            value_52 = value_51 + ""
            value_53 = "Cannot redefine property: " + value_52
            value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_53, True)
            return None
        else:
            pass
        value_55 = local_t2p_l248_babe08786a_0
        value_56 = local_t2p_l249_fdaedc4341_1
        value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_55, value_56, True)
        local_t2p_l255_f3b5395029_57 = value_57
        value_59 = local_t2p_l255_f3b5395029_57
        value_60 = value_59 < 0.0
        value_61 = value_60
        if value_60:
            value_62 = local_t2p_l248_babe08786a_0
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_64 = (value_63._fields[9].get() if value_63._addressed & (1 << 9) else value_63._fields[9])
            value_65 = not (value_64)
            value_61 = value_65
        if value_61:
            value_66 = local_t2p_l249_fdaedc4341_1
            value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_66, True)
            value_68 = value_67 + ", object is not extensible"
            value_69 = "Cannot add property " + value_68
            value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_69, True)
            return None
        else:
            pass
        value_71 = local_t2p_l255_f3b5395029_57
        value_72 = value_71 >= 0.0
        if value_72:
            value_73 = local_t2p_l248_babe08786a_0
            if value_73 is None:
                raise PortableFault(1, None)
            value_74 = value_73._value if not value_73._state else value_73.get()
            value_75 = (value_74._fields[3].get() if value_74._addressed & (1 << 3) else value_74._fields[3])
            if value_75 is None:
                raise PortableFault(1, None)
            value_76 = value_75._value if not value_75._state else value_75.get()
            value_77 = local_t2p_l255_f3b5395029_57
            value_78 = value_77
            if math.isnan(value_78):
                value_78 = 0
            elif math.isinf(value_78):
                value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
            else:
                value_78 = int(value_78)
            value_79 = int(value_78) & ((1 << 64) - 1)
            if value_79 < 0 or value_79 >= len(value_76.cells):
                raise PortableFault(1, None)
            value_80 = value_76.cells[value_79]
            value_80 = value_80._value if not value_80._state else value_80.get()
            local_t2p_l256_f6bd75e590_80 = value_80
            value_82 = local_t2p_l256_f6bd75e590_80
            if value_82 is None:
                raise PortableFault(1, None)
            value_83 = value_82._value if not value_82._state else value_82.get()
            value_84 = (value_83._fields[4].get() if value_83._addressed & (1 << 4) else value_83._fields[4])
            if value_84:
                value_85 = local_t2p_l250_56655f14ae_2
                value_86 = value_85.tag
                value_87 = value_86 == 0
                if value_87:
                    value_89 = local_t2p_l256_f6bd75e590_80
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89._value if not value_89._state else value_89.get()
                    value_91 = (value_90._fields[2].get() if value_90._addressed & (1 << 2) else value_90._fields[2])
                    value_88 = value_91
                else:
                    value_92 = local_t2p_l250_56655f14ae_2
                    value_88 = value_92
                local_t2p_l257_5f50f1db47_92 = value_88
                value_94 = local_t2p_l251_ee109d0e5e_3
                value_95 = value_94.tag
                value_96 = value_95 == 0
                if value_96:
                    value_98 = local_t2p_l256_f6bd75e590_80
                    if value_98 is None:
                        raise PortableFault(1, None)
                    value_99 = value_98._value if not value_98._state else value_98.get()
                    value_100 = (value_99._fields[3].get() if value_99._addressed & (1 << 3) else value_99._fields[3])
                    value_97 = value_100
                else:
                    value_101 = local_t2p_l251_ee109d0e5e_3
                    value_97 = value_101
                local_t2p_l258_e93f55970c_101 = value_97
                value_103 = None
                try:
                    value_105 = local_t2p_l248_babe08786a_0
                    if value_105 is None:
                        raise PortableFault(1, None)
                    value_106 = value_105._value if not value_105._state else value_105.get()
                    value_107 = (value_106._fields[3].get() if value_106._addressed & (1 << 3) else value_106._fields[3])
                    if value_107 is None:
                        raise PortableFault(1, None)
                    value_108 = value_107._value if not value_107._state else value_107.get()
                    value_104 = value_108
                except PortableFault as value_109:
                    value_103 = value_109
                    value_104 = None
                value_110 = local_t2p_l255_f3b5395029_57
                value_111 = value_110
                if math.isnan(value_111):
                    value_111 = 0
                elif math.isinf(value_111):
                    value_111 = ((1 << 64) - 1) if value_111 > 0 else 0
                else:
                    value_111 = int(value_111)
                value_112 = int(value_111) & ((1 << 64) - 1)
                value_113 = local_t2p_l249_fdaedc4341_1
                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_115 = local_t2p_l257_5f50f1db47_92
                value_116 = local_t2p_l258_e93f55970c_101
                value_117 = local_t2p_l252_8ef0626be3_4
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_113, value_114, value_115, value_116, True, value_117, False, True, "")
                local_t2p_l259_a965fa378c_118 = _Cell(value_118)
                value_120 = local_t2p_l259_a965fa378c_118
                value_121 = value_120
                if value_103 is not None:
                    raise value_103
                if value_112 < 0 or value_112 >= len(value_104.cells):
                    raise PortableFault(1, None)
                value_104.cells[value_112].value = value_121
                return None
            else:
                pass
            value_122 = None
            try:
                value_124 = local_t2p_l248_babe08786a_0
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124._value if not value_124._state else value_124.get()
                value_126 = (value_125._fields[3].get() if value_125._addressed & (1 << 3) else value_125._fields[3])
                if value_126 is None:
                    raise PortableFault(1, None)
                value_127 = value_126._value if not value_126._state else value_126.get()
                value_123 = value_127
            except PortableFault as value_128:
                value_122 = value_128
                value_123 = None
            value_129 = local_t2p_l255_f3b5395029_57
            value_130 = value_129
            if math.isnan(value_130):
                value_130 = 0
            elif math.isinf(value_130):
                value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
            else:
                value_130 = int(value_130)
            value_131 = int(value_130) & ((1 << 64) - 1)
            value_132 = local_t2p_l249_fdaedc4341_1
            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_134 = local_t2p_l250_56655f14ae_2
            value_135 = local_t2p_l251_ee109d0e5e_3
            value_136 = local_t2p_l252_8ef0626be3_4
            value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_132, value_133, value_134, value_135, True, value_136, False, True, "")
            local_t2p_l260_14554628c3_137 = _Cell(value_137)
            value_139 = local_t2p_l260_14554628c3_137
            value_140 = value_139
            if value_122 is not None:
                raise value_122
            if value_131 < 0 or value_131 >= len(value_123.cells):
                raise PortableFault(1, None)
            value_123.cells[value_131].value = value_140
            return None
        else:
            pass
        value_141 = local_t2p_l248_babe08786a_0
        if value_141 is None:
            raise PortableFault(1, None)
        value_142 = value_141._value if not value_141._state else value_141.get()
        value_143 = (value_142._fields[3].get() if value_142._addressed & (1 << 3) else value_142._fields[3])
        if value_143 is None:
            raise PortableFault(1, None)
        value_144 = value_143._value if not value_143._state else value_143.get()
        value_145 = local_t2p_l249_fdaedc4341_1
        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_147 = local_t2p_l250_56655f14ae_2
        value_148 = local_t2p_l251_ee109d0e5e_3
        value_149 = local_t2p_l252_8ef0626be3_4
        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_145, value_146, value_147, value_148, True, value_149, False, True, "")
        local_t2p_l261_2cf8e99793_150 = _Cell(value_150)
        value_152 = local_t2p_l261_2cf8e99793_150
        value_153 = value_152
        value_154 = value_144.capacity
        try:
            value_144.cells.append(_Cell(value_153))
            value_155 = len(value_144.cells)
            value_144.capacity = value_154 if value_155 <= value_154 else max(value_155, max(1, value_154 * 2))
            if value_144.capacity != value_154:
                value_144.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_word_53395____2b587074f6(state, local_t2p_l363_609a962c3d_0, local_t2p_l364_986e6144f4_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_word_53395____2b587074f6"
    if not _by_value:
        local_t2p_l363_609a962c3d_0 = local_t2p_l363_609a962c3d_0._value if not local_t2p_l363_609a962c3d_0._state else local_t2p_l363_609a962c3d_0.get()
        local_t2p_l364_986e6144f4_1 = local_t2p_l364_986e6144f4_1._value if not local_t2p_l364_986e6144f4_1._state else local_t2p_l364_986e6144f4_1.get()
    _leaf_result = None
    value_3 = local_t2p_l363_609a962c3d_0
    if value_3 is None:
        raise PortableFault(1, None)
    value_4 = value_3._value if not value_3._state else value_3.get()
    value_5 = local_t2p_l364_986e6144f4_1
    value_6 = value_5
    if math.isnan(value_6):
        value_6 = 0
    elif math.isinf(value_6):
        value_6 = ((1 << 64) - 1) if value_6 > 0 else 0
    else:
        value_6 = int(value_6)
    value_7 = int(value_6) & ((1 << 64) - 1)
    if value_7 < 0 or value_7 >= len(value_4.cells):
        raise PortableFault(1, None)
    value_8 = value_4.cells[value_7]
    value_8 = value_8._value if not value_8._state else value_8.get()
    value_9 = local_t2p_l363_609a962c3d_0
    if value_9 is None:
        raise PortableFault(1, None)
    value_10 = value_9._value if not value_9._state else value_9.get()
    value_11 = local_t2p_l364_986e6144f4_1
    value_12 = value_11 + 1.0
    value_13 = value_12
    if math.isnan(value_13):
        value_13 = 0
    elif math.isinf(value_13):
        value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
    else:
        value_13 = int(value_13)
    value_14 = int(value_13) & ((1 << 64) - 1)
    if value_14 < 0 or value_14 >= len(value_10.cells):
        raise PortableFault(1, None)
    value_15 = value_10.cells[value_14]
    value_15 = value_15._value if not value_15._state else value_15.get()
    value_16 = value_15 * 256.0
    value_17 = value_8 + value_16
    value_18 = local_t2p_l363_609a962c3d_0
    if value_18 is None:
        raise PortableFault(1, None)
    value_19 = value_18._value if not value_18._state else value_18.get()
    value_20 = local_t2p_l364_986e6144f4_1
    value_21 = value_20 + 2.0
    value_22 = value_21
    if math.isnan(value_22):
        value_22 = 0
    elif math.isinf(value_22):
        value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
    else:
        value_22 = int(value_22)
    value_23 = int(value_22) & ((1 << 64) - 1)
    if value_23 < 0 or value_23 >= len(value_19.cells):
        raise PortableFault(1, None)
    value_24 = value_19.cells[value_23]
    value_24 = value_24._value if not value_24._state else value_24.get()
    value_25 = value_24 * 65536.0
    value_26 = value_17 + value_25
    value_27 = local_t2p_l363_609a962c3d_0
    if value_27 is None:
        raise PortableFault(1, None)
    value_28 = value_27._value if not value_27._state else value_27.get()
    value_29 = local_t2p_l364_986e6144f4_1
    value_30 = value_29 + 3.0
    value_31 = value_30
    if math.isnan(value_31):
        value_31 = 0
    elif math.isinf(value_31):
        value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
    else:
        value_31 = int(value_31)
    value_32 = int(value_31) & ((1 << 64) - 1)
    if value_32 < 0 or value_32 >= len(value_28.cells):
        raise PortableFault(1, None)
    value_33 = value_28.cells[value_32]
    value_33 = value_33._value if not value_33._state else value_33.get()
    value_34 = value_33 * 16777216.0
    value_35 = value_26 + value_34
    _leaf_result = value_35
    return _leaf_result

_linked_fn_t2p_rt_core_ts_wideRead_53920____dd6911182b = False
def fn_t2p_rt_core_ts_wideRead_53920____dd6911182b(state, local_t2p_l375_d66d67585e_0, local_t2p_l376_fb16f85676_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_wideRead_53920____dd6911182b"
    if not _by_value:
        local_t2p_l375_d66d67585e_0 = local_t2p_l375_d66d67585e_0._value if not local_t2p_l375_d66d67585e_0._state else local_t2p_l375_d66d67585e_0.get()
        local_t2p_l376_fb16f85676_1 = local_t2p_l376_fb16f85676_1._value if not local_t2p_l376_fb16f85676_1._state else local_t2p_l376_fb16f85676_1.get()
    global _linked_fn_t2p_rt_core_ts_wideRead_53920____dd6911182b, unit_73e301235121, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_wideRead_53920____dd6911182b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_wideRead_53920____dd6911182b = True
    try:
        value_3 = local_t2p_l375_d66d67585e_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        local_t2p_l377_3c3776ac74_7 = value_7
        value_9 = local_t2p_l375_d66d67585e_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
        value_12 = local_t2p_l376_fb16f85676_1
        value_13 = local_t2p_l375_d66d67585e_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
        value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypedElementSize_53290__0194a8fb65(state, value_15, True)
        value_17 = value_12 * value_16
        value_18 = value_11 + value_17
        local_t2p_l378_4cbf8bf8ea_18 = value_18
        value_20 = local_t2p_l377_3c3776ac74_7
        value_21 = local_t2p_l378_4cbf8bf8ea_18
        value_22 = fn_t2p_rt_core_ts_word_53395____2b587074f6(state, value_20, value_21, True)
        local_t2p_l379_bc5cb47596_22 = value_22
        value_24 = local_t2p_l375_d66d67585e_0
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[3].get() if value_25._addressed & (1 << 3) else value_25._fields[3])
        value_27 = value_26 == 1.0
        if value_27:
            value_28 = local_t2p_l379_bc5cb47596_22
            value_29 = value_28 >= 2147483648.0
            if value_29:
                value_31 = local_t2p_l379_bc5cb47596_22
                value_32 = value_31 - 4294967296.0
                value_30 = value_32
            else:
                value_33 = local_t2p_l379_bc5cb47596_22
                value_30 = value_33
            return value_30
        else:
            pass
        value_34 = local_t2p_l375_d66d67585e_0
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
        value_37 = value_36 == 2.0
        if value_37:
            value_38 = local_t2p_l379_bc5cb47596_22
            return value_38
        else:
            pass
        value_39 = local_t2p_l377_3c3776ac74_7
        value_40 = local_t2p_l378_4cbf8bf8ea_18
        value_41 = value_40 + 4.0
        value_42 = fn_t2p_rt_core_ts_word_53395____2b587074f6(state, value_39, value_41, True)
        local_t2p_l380_2a14d53fa9_42 = value_42
        value_44 = local_t2p_l380_2a14d53fa9_42
        value_45 = value_44 >= 2147483648.0
        if value_45:
            value_47 = -(1.0)
            value_46 = value_47
        else:
            value_46 = 1.0
        local_t2p_l381_1f63369ed3_47 = value_46
        value_49 = local_t2p_l381_1f63369ed3_47
        value_50 = value_49 < 0.0
        if value_50:
            value_52 = local_t2p_l380_2a14d53fa9_42
            value_53 = value_52 - 2147483648.0
            value_51 = value_53
        else:
            value_54 = local_t2p_l380_2a14d53fa9_42
            value_51 = value_54
        local_t2p_l382_eec980ca0d_54 = value_51
        value_56 = local_t2p_l382_eec980ca0d_54
        if 1048576.0 == 0.0:
            value_57 = float('nan')
        else:
            try:
                value_57 = math.fmod(value_56, 1048576.0)
            except ValueError:
                value_57 = float('nan')
        local_t2p_l383_c3ad26a57c_57 = value_57
        value_59 = local_t2p_l382_eec980ca0d_54
        value_60 = local_t2p_l383_c3ad26a57c_57
        value_61 = value_59 - value_60
        if 1048576.0 == 0.0:
            value_62 = float('nan') if value_61 == 0.0 or math.isnan(value_61) else math.copysign(float('inf'), value_61 * math.copysign(1.0, 1048576.0))
        else:
            value_62 = value_61 / 1048576.0
        local_t2p_l384_0b8bfe78f7_62 = value_62
        value_64 = local_t2p_l383_c3ad26a57c_57
        value_65 = value_64 * 4294967296.0
        value_66 = local_t2p_l379_bc5cb47596_22
        value_67 = value_65 + value_66
        if 4503599627370496.0 == 0.0:
            value_68 = float('nan') if value_67 == 0.0 or math.isnan(value_67) else math.copysign(float('inf'), value_67 * math.copysign(1.0, 4503599627370496.0))
        else:
            value_68 = value_67 / 4503599627370496.0
        local_t2p_l385_56d5c46ce1_68 = value_68
        value_70 = local_t2p_l384_0b8bfe78f7_62
        value_71 = value_70 == 2047.0
        if value_71:
            value_72 = local_t2p_l385_56d5c46ce1_68
            value_73 = value_72 == 0.0
            if value_73:
                value_75 = local_t2p_l381_1f63369ed3_47
                if 0.0 == 0.0:
                    value_76 = float('nan') if value_75 == 0.0 or math.isnan(value_75) else math.copysign(float('inf'), value_75 * math.copysign(1.0, 0.0))
                else:
                    value_76 = value_75 / 0.0
                value_74 = value_76
            else:
                if 0.0 == 0.0:
                    value_77 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                else:
                    value_77 = 0.0 / 0.0
                value_74 = value_77
            return value_74
        else:
            pass
        value_78 = local_t2p_l384_0b8bfe78f7_62
        value_79 = value_78 == 0.0
        if value_79:
            value_81 = local_t2p_l381_1f63369ed3_47
            value_82 = local_t2p_l385_56d5c46ce1_68
            value_83 = value_81 * value_82
            value_84 = -(1022.0)
            value_85 = unit_73e301235121.fn_t2p_rt_core_ts_powerOfTwo_53739____c1b398621d(state, value_84, True)
            value_86 = value_83 * value_85
            value_80 = value_86
        else:
            value_87 = local_t2p_l381_1f63369ed3_47
            value_88 = local_t2p_l385_56d5c46ce1_68
            value_89 = 1.0 + value_88
            value_90 = value_87 * value_89
            value_91 = local_t2p_l384_0b8bfe78f7_62
            value_92 = value_91 - 1023.0
            value_93 = unit_73e301235121.fn_t2p_rt_core_ts_powerOfTwo_53739____c1b398621d(state, value_92, True)
            value_94 = value_90 * value_93
            value_80 = value_94
        return value_80
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e = False
def fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e(state, local_t2p_l403_6b35d8057f_0, local_t2p_l404_5f22ac6c13_1, local_t2p_l405_1e5446f27f_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e"
    if not _by_value:
        local_t2p_l403_6b35d8057f_0 = local_t2p_l403_6b35d8057f_0._value if not local_t2p_l403_6b35d8057f_0._state else local_t2p_l403_6b35d8057f_0.get()
        local_t2p_l404_5f22ac6c13_1 = local_t2p_l404_5f22ac6c13_1._value if not local_t2p_l404_5f22ac6c13_1._state else local_t2p_l404_5f22ac6c13_1.get()
        local_t2p_l405_1e5446f27f_2 = local_t2p_l405_1e5446f27f_2._value if not local_t2p_l405_1e5446f27f_2._state else local_t2p_l405_1e5446f27f_2.get()
    global _linked_fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e, unit_73e301235121, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e = True
    try:
        value_4 = local_t2p_l403_6b35d8057f_0
        value_5 = value_4.tag
        value_6 = value_5 == 7
        value_7 = value_6
        if value_6:
            value_8 = local_t2p_l403_6b35d8057f_0
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
            value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
            value_13 = value_12 == 33
            value_7 = value_13
        if value_7:
            value_14 = local_t2p_l403_6b35d8057f_0
            if value_14.tag != 7:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[6].get() if value_16._addressed & (1 << 6) else value_16._fields[6])
            if value_17.tag != 33:
                raise PortableFault(1, None)
            value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
            local_t2p_l406_d8306e591d_18 = value_18
            value_20 = local_t2p_l406_d8306e591d_18
            value_21 = local_t2p_l406_d8306e591d_18
            value_22 = local_t2p_l404_5f22ac6c13_1
            value_23 = unit_73e301235121.fn_t2p_rt_core_ts_viewNumber_52439____6771415307(state, value_21, value_22, True)
            value_24 = local_t2p_l405_1e5446f27f_2
            value_25 = unit_73e301235121.fn_t2p_rt_core_ts_viewWrite_52866____4ba3c49e40(state, value_20, value_23, value_24, True)
            return None
        else:
            pass
        value_26 = local_t2p_l403_6b35d8057f_0
        value_27 = local_t2p_l404_5f22ac6c13_1
        value_28 = unit_73e301235121.fn_t2p_rt_core_ts_numberKey_64285____d577227c50(state, value_27, True)
        value_29 = local_t2p_l405_1e5446f27f_2
        value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_26, value_28, value_29, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_speciesThis_67086____7b0c3b9e4a(state, local_t2p_l495_67f356c5ec_0, local_t2p_l496_5b2a6fdfe1_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_speciesThis_67086____7b0c3b9e4a"
    if not _by_value:
        local_t2p_l495_67f356c5ec_0 = local_t2p_l495_67f356c5ec_0._value if not local_t2p_l495_67f356c5ec_0._state else local_t2p_l495_67f356c5ec_0.get()
    _leaf_result = None
    value_3 = local_t2p_l495_67f356c5ec_0
    _leaf_result = value_3
    return _leaf_result

_linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_7caa0dab22 = False
def fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_7caa0dab22(state, local_t2p_l622_45ac3b43a3_0, local_t2p_l623_9ee99d117b_1, local_t2p_l624_a8286437f2_2, local_t2p_l625_0c37b66775_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_7caa0dab22"
    if not _by_value:
        local_t2p_l622_45ac3b43a3_0 = local_t2p_l622_45ac3b43a3_0._value if not local_t2p_l622_45ac3b43a3_0._state else local_t2p_l622_45ac3b43a3_0.get()
        local_t2p_l623_9ee99d117b_1 = local_t2p_l623_9ee99d117b_1._value if not local_t2p_l623_9ee99d117b_1._state else local_t2p_l623_9ee99d117b_1.get()
        local_t2p_l624_a8286437f2_2 = local_t2p_l624_a8286437f2_2._value if not local_t2p_l624_a8286437f2_2._state else local_t2p_l624_a8286437f2_2.get()
        local_t2p_l625_0c37b66775_3 = local_t2p_l625_0c37b66775_3._value if not local_t2p_l625_0c37b66775_3._state else local_t2p_l625_0c37b66775_3.get()
    global _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_7caa0dab22, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_7caa0dab22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_7caa0dab22 = True
    try:
        value_5 = local_t2p_l622_45ac3b43a3_0
        value_6 = local_t2p_l623_9ee99d117b_1
        value_7 = local_t2p_l624_a8286437f2_2
        value_8 = local_t2p_l625_0c37b66775_3
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_e1bf76baa8(state, value_5, 0.0, value_6, value_7, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_classWithPrototype_88449__1ced92f28a = False
def fn_t2p_rt_core_ts_classWithPrototype_88449__1ced92f28a(state, local_t2p_l678_6c87c6a3ff_0, local_t2p_l679_59386d15de_1, local_t2p_l680_60d4bff0cf_2, local_t2p_l681_68a5fc9c41_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_classWithPrototype_88449__1ced92f28a"
    if not _by_value:
        local_t2p_l678_6c87c6a3ff_0 = local_t2p_l678_6c87c6a3ff_0._value if not local_t2p_l678_6c87c6a3ff_0._state else local_t2p_l678_6c87c6a3ff_0.get()
        local_t2p_l679_59386d15de_1 = local_t2p_l679_59386d15de_1._value if not local_t2p_l679_59386d15de_1._state else local_t2p_l679_59386d15de_1.get()
        local_t2p_l680_60d4bff0cf_2 = local_t2p_l680_60d4bff0cf_2._value if not local_t2p_l680_60d4bff0cf_2._state else local_t2p_l680_60d4bff0cf_2.get()
        local_t2p_l681_68a5fc9c41_3 = local_t2p_l681_68a5fc9c41_3._value if not local_t2p_l681_68a5fc9c41_3._state else local_t2p_l681_68a5fc9c41_3.get()
    global _linked_fn_t2p_rt_core_ts_classWithPrototype_88449__1ced92f28a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_classWithPrototype_88449__1ced92f28a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_classWithPrototype_88449__1ced92f28a = True
    try:
        value_5 = local_t2p_l680_60d4bff0cf_2
        value_6 = value_5.tag
        value_7 = value_6 == 7
        if value_7:
            value_9 = local_t2p_l680_60d4bff0cf_2
            value_8 = value_9
        else:
            value_10 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
            value_10 = value_10._value if not value_10._state else value_10.get()
            value_11 = value_10
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_11,))
            value_8 = value_12
        local_t2p_l682_ba80ab6d2f_12 = value_8
        value_14 = local_t2p_l682_ba80ab6d2f_12
        value_15 = local_t2p_l678_6c87c6a3ff_0
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l679_59386d15de_1
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l680_60d4bff0cf_2
        value_20 = _Cell(value_19)
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(11, [value_16, value_18, value_20])
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_14, value_21, True)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_23,))
        local_t2p_l683_80b808841d_24 = value_24
        value_26 = local_t2p_l683_80b808841d_24
        if value_26.tag != 7:
            raise PortableFault(1, None)
        value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
        value_28 = local_t2p_l678_6c87c6a3ff_0
        value_29 = value_28
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_27, "name", value_30, False, False, True, True)
        value_32 = local_t2p_l683_80b808841d_24
        if value_32.tag != 7:
            raise PortableFault(1, None)
        value_33 = (value_32._payload[0] if type(value_32._payload) is tuple else value_32._payload[0].get())
        value_34 = local_t2p_l681_68a5fc9c41_3
        value_35 = value_34
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_35,))
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_33, "prototype", value_36, False, False, False, True)
        value_38 = local_t2p_l681_68a5fc9c41_3
        value_39 = local_t2p_l683_80b808841d_24
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_38, "constructor", value_39, False, True, True, True)
        value_41 = local_t2p_l683_80b808841d_24
        return value_41
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e = False
def fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e(state, local_t2p_l748_c69dc87999_0, local_t2p_l749_43b5bcfde9_1, local_t2p_l750_a99328a5cb_2, local_t2p_l751_0ff01b33b6_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e"
    if not _by_value:
        local_t2p_l748_c69dc87999_0 = local_t2p_l748_c69dc87999_0._value if not local_t2p_l748_c69dc87999_0._state else local_t2p_l748_c69dc87999_0.get()
        local_t2p_l749_43b5bcfde9_1 = local_t2p_l749_43b5bcfde9_1._value if not local_t2p_l749_43b5bcfde9_1._state else local_t2p_l749_43b5bcfde9_1.get()
        local_t2p_l750_a99328a5cb_2 = local_t2p_l750_a99328a5cb_2._value if not local_t2p_l750_a99328a5cb_2._state else local_t2p_l750_a99328a5cb_2.get()
        local_t2p_l751_0ff01b33b6_3 = local_t2p_l751_0ff01b33b6_3._value if not local_t2p_l751_0ff01b33b6_3._state else local_t2p_l751_0ff01b33b6_3.get()
    global _linked_fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e = True
    try:
        value_5 = local_t2p_l748_c69dc87999_0
        value_6 = unit_232313f05355.fn_t2p_rt_core_ts_requireConstructBody_9305_ce9b454a20(state, value_5, True)
        value_7 = local_t2p_l748_c69dc87999_0
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1(state, value_7, True)
        value_9 = local_t2p_l748_c69dc87999_0
        value_10 = value_9.tag
        value_11 = value_10 == 7
        if value_11:
            value_12 = local_t2p_l748_c69dc87999_0
            if value_12.tag != 7:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
            value_16 = _storage._copy_f170232bf178d6(value_15, False)
            local_t2p_l752_f592c34038_16 = value_16
            value_18 = local_t2p_l752_f592c34038_16
            value_19 = _storage._read_tag_f170232bf178d6(value_18, None)
            value_20 = value_19 == 6
            if value_20:
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: bound super construction needs its derived receiver/newTarget protocol", True)
                return None
            else:
                pass
            value_22 = local_t2p_l752_f592c34038_16
            value_23 = _storage._read_tag_f170232bf178d6(value_22, None)
            value_24 = value_23 == 5
            if value_24:
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: source function super construction needs its derived receiver/newTarget protocol", True)
                return None
            else:
                pass
            value_26 = local_t2p_l752_f592c34038_16
            value_27 = _storage._read_tag_f170232bf178d6(value_26, None)
            value_28 = value_27 == 10
            if value_28:
                value_29 = local_t2p_l752_f592c34038_16
                if value_29.tag != 10:
                    raise PortableFault(1, None)
                value_30 = (value_29._payload[2] if type(value_29._payload) is tuple else value_29._payload[2].get())
                value_31 = local_t2p_l749_43b5bcfde9_1
                value_32 = local_t2p_l750_a99328a5cb_2
                if value_30 is None:
                    raise PortableFault(1, None)
                value_33 = value_30.invoke(value_31, value_32)
                value_34 = local_t2p_l749_43b5bcfde9_1
                value_35 = unit_232313f05355.fn_t2p_rt_core_ts_superResult_100484____33c71a2647(state, value_33, value_34, True)
                return None
            else:
                pass
            value_36 = local_t2p_l752_f592c34038_16
            value_37 = _storage._read_tag_f170232bf178d6(value_36, None)
            value_38 = value_37 == 11
            if value_38:
                value_39 = local_t2p_l752_f592c34038_16
                if value_39.tag != 11:
                    raise PortableFault(1, None)
                value_40 = (value_39._payload[1] if type(value_39._payload) is tuple else value_39._payload[1].get())
                value_41 = local_t2p_l749_43b5bcfde9_1
                value_42 = local_t2p_l750_a99328a5cb_2
                value_43 = local_t2p_l751_0ff01b33b6_3
                if value_40 is None:
                    raise PortableFault(1, None)
                value_44 = value_40.invoke(value_41, value_42, value_43)
                value_45 = local_t2p_l749_43b5bcfde9_1
                value_46 = unit_232313f05355.fn_t2p_rt_core_ts_superResult_100484____33c71a2647(state, value_44, value_45, True)
                return None
            else:
                pass
        else:
            pass
        value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Super constructor is not a constructor", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_errorStackGet_107542____9ef2c21a1e = False
def fn_t2p_rt_core_ts_errorStackGet_107542____9ef2c21a1e(state, local_t2p_l820_155c17c366_0, local_t2p_l821_1fd1a58e33_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_errorStackGet_107542____9ef2c21a1e"
    if not _by_value:
        local_t2p_l820_155c17c366_0 = local_t2p_l820_155c17c366_0._value if not local_t2p_l820_155c17c366_0._state else local_t2p_l820_155c17c366_0.get()
    global _linked_fn_t2p_rt_core_ts_errorStackGet_107542____9ef2c21a1e, unit_8bbb157562b1, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_errorStackGet_107542____9ef2c21a1e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_errorStackGet_107542____9ef2c21a1e = True
    try:
        value_3 = local_t2p_l820_155c17c366_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_6)
        else:
            pass
        value_7 = state.global_t2p_rt_core_ts_errorStacks_106021____4413ef0f47
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = local_t2p_l820_155c17c366_0
        if value_8.tag != 7:
            raise PortableFault(1, None)
        value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
        value_10 = state.global_t2p_rt_core_ts_absentStack_106089____a2ffa7fadc
        value_10 = value_10._value if not value_10._state else value_10.get()
        if not isinstance(value_7, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
        value_11 = value_7.entries.get(id(value_9))
        if value_11 is None:
            value_12 = value_10
        else:
            value_12 = value_11[1]
        value_13 = value_12
        local_t2p_l822_2e65f76d5d_13 = value_13
        value_15 = local_t2p_l822_2e65f76d5d_13
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
        if value_17:
            value_18 = None
            try:
                value_20 = local_t2p_l822_2e65f76d5d_13
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_19 = value_21
            except PortableFault as value_22:
                value_18 = value_22
                value_19 = None
            if value_18 is not None:
                raise value_18
            value_19._cell(0).value = False
            value_23 = None
            try:
                try:
                    value_25 = None
                    try:
                        value_27 = local_t2p_l822_2e65f76d5d_13
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27._value if not value_27._state else value_27.get()
                        value_26 = value_28
                    except PortableFault as value_29:
                        value_25 = value_29
                        value_26 = None
                    value_30 = local_t2p_l820_155c17c366_0
                    value_31 = local_t2p_l822_2e65f76d5d_13
                    value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_formatSourceStack_107022__cedbb99661(state, value_30, value_31, True)
                    if value_25 is not None:
                        raise value_25
                    value_26._cell(1).value = value_32
                    value_33 = None
                    try:
                        value_35 = local_t2p_l822_2e65f76d5d_13
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35._value if not value_35._state else value_35.get()
                        value_34 = value_36
                    except PortableFault as value_37:
                        value_33 = value_37
                        value_34 = None
                    value_38 = _Vector([], 0)
                    local_t2p_l823_f61a35aebc_38 = _Cell(value_38)
                    value_40 = local_t2p_l823_f61a35aebc_38
                    value_41 = value_40
                    if value_33 is not None:
                        raise value_33
                    value_34._cell(3).value = value_41
                    value_42 = None
                    try:
                        value_44 = local_t2p_l822_2e65f76d5d_13
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44._value if not value_44._state else value_44.get()
                        value_43 = value_45
                    except PortableFault as value_46:
                        value_42 = value_46
                        value_43 = None
                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    if value_42 is not None:
                        raise value_42
                    value_43._cell(2).value = value_47
                except _Thrown as value_24:
                    if value_24.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l824_24222d541b_47 = _Cell(value_24.value)
                        value_49 = None
                        try:
                            value_51 = local_t2p_l822_2e65f76d5d_13
                            if value_51 is None:
                                raise PortableFault(1, None)
                            value_52 = value_51._value if not value_51._state else value_51.get()
                            value_50 = value_52
                        except PortableFault as value_53:
                            value_49 = value_53
                            value_50 = None
                        if value_49 is not None:
                            raise value_49
                        value_50._cell(0).value = True
                        value_54 = local_t2p_l824_24222d541b_47._value if not local_t2p_l824_24222d541b_47._state else local_t2p_l824_24222d541b_47.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_54, True)
                    else:
                        raise
            except BaseException as value_24:
                value_23 = value_24
            if not isinstance(value_23, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_23):
                        pass
                except BaseException as value_24:
                    value_23 = value_24
            if value_23 is not None:
                raise value_23
        else:
            pass
        value_55 = local_t2p_l822_2e65f76d5d_13
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
        raise _Return(value_57)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, local_t2p_l879_00509f165a_0, local_t2p_l880_52670afae0_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514"
    if not _by_value:
        local_t2p_l879_00509f165a_0 = local_t2p_l879_00509f165a_0._value if not local_t2p_l879_00509f165a_0._state else local_t2p_l879_00509f165a_0.get()
        local_t2p_l880_52670afae0_1 = local_t2p_l880_52670afae0_1._value if not local_t2p_l880_52670afae0_1._state else local_t2p_l880_52670afae0_1.get()
    _leaf_result = None
    value_3 = local_t2p_l879_00509f165a_0
    value_4 = value_3.tag
    value_5 = value_4 == 4
    value_6 = value_5
    if value_5:
        value_7 = local_t2p_l879_00509f165a_0
        if value_7.tag != 4:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        value_9 = local_t2p_l880_52670afae0_1
        value_10 = value_8 == value_9
        value_6 = value_10
    _leaf_result = value_6
    return _leaf_result

_linked_fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda = False
def fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda(state, local_t2p_l906_90092b2cc7_0, local_t2p_l907_a3437a993c_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda"
    if not _by_value:
        local_t2p_l907_a3437a993c_1 = local_t2p_l907_a3437a993c_1._value if not local_t2p_l907_a3437a993c_1._state else local_t2p_l907_a3437a993c_1.get()
    global _linked_fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda, unit_51fda80c043a, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda = True
    try:
        value_3 = local_t2p_l907_a3437a993c_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_4, True)
        value_6 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_symbolForKey_119691____c2c51970fc(state, value_5, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0 = False
def fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0(state, local_t2p_l931_ee078de018_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0"
    if not _by_value:
        local_t2p_l931_ee078de018_0 = local_t2p_l931_ee078de018_0._value if not local_t2p_l931_ee078de018_0._state else local_t2p_l931_ee078de018_0.get()
    global _linked_fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0, unit_51fda80c043a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0 = True
    try:
        value_2 = local_t2p_l931_ee078de018_0
        value_3 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_2, True)
        local_t2p_l932_91bedf4b7a_3 = value_3
        value_5 = local_t2p_l931_ee078de018_0
        value_6 = value_5.tag
        value_7 = value_6 == 3
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l931_ee078de018_0
            value_10 = value_9.tag
            value_11 = value_10 == 2
            value_8 = value_11
        value_12 = value_8
        if not value_8:
            value_13 = local_t2p_l931_ee078de018_0
            value_14 = value_13.tag
            value_15 = value_14 == 1
            value_12 = value_15
        if value_12:
            value_16 = local_t2p_l932_91bedf4b7a_3
            value_17 = local_t2p_l931_ee078de018_0
            value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_17, True)
            value_19 = " " + value_18
            value_20 = value_16 + value_19
            local_t2p_l932_91bedf4b7a_3 = value_20
        else:
            pass
        value_21 = local_t2p_l931_ee078de018_0
        value_22 = value_21.tag
        value_23 = value_22 == 4
        if value_23:
            value_24 = local_t2p_l932_91bedf4b7a_3
            value_25 = local_t2p_l931_ee078de018_0
            if value_25.tag != 4:
                raise PortableFault(1, None)
            value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
            value_27 = " \"" + value_26
            value_28 = value_27 + "\""
            value_29 = value_24 + value_28
            local_t2p_l932_91bedf4b7a_3 = value_29
        else:
            pass
        value_30 = local_t2p_l932_91bedf4b7a_3
        value_31 = value_30 + " is not a function"
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d = False
def fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, local_t2p_l1018_14cb2ba68c_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d"
    if not _by_value:
        local_t2p_l1018_14cb2ba68c_0 = local_t2p_l1018_14cb2ba68c_0._value if not local_t2p_l1018_14cb2ba68c_0._state else local_t2p_l1018_14cb2ba68c_0.get()
    global _linked_fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d = True
    try:
        value_2 = local_t2p_l1018_14cb2ba68c_0
        value_3 = value_2.tag
        value_4 = value_3 == 4
        if value_4:
            value_5 = local_t2p_l1018_14cb2ba68c_0
            if value_5.tag != 4:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            return value_6
        else:
            pass
        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: a value the compiler types as string is not a string", True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0 = False
def fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0(state, local_t2p_l1022_a0269abee9_0, local_t2p_l1023_c295018892_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0"
    if not _by_value:
        local_t2p_l1023_c295018892_1 = local_t2p_l1023_c295018892_1._value if not local_t2p_l1023_c295018892_1._state else local_t2p_l1023_c295018892_1.get()
    global _linked_fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0 = True
    try:
        value_3 = local_t2p_l1023_c295018892_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_6,))
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsBooleanGlobal_136293____016c8ccad6 = False
def fn_t2p_rt_core_ts_jsBooleanGlobal_136293____016c8ccad6(state):
    "Generated function: fn_t2p_rt_core_ts_jsBooleanGlobal_136293____016c8ccad6"
    global _linked_fn_t2p_rt_core_ts_jsBooleanGlobal_136293____016c8ccad6, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsBooleanGlobal_136293____016c8ccad6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsBooleanGlobal_136293____016c8ccad6 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_booleanGlobalCache_15280__231e0bf5a8
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            value_4 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
            value_4 = value_4._value if not value_4._state else value_4.get()
            value_5 = value_4
            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_5,))
            value_7 = "Boolean"
            def value_8():
                def invoke(argument0, argument1):
                    return fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_8()
                return _Function(fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0, invoke, clone, state._function_code(fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0), (state, ))
            value_9 = value_8()
            value_10 = value_9
            def value_11():
                def invoke(argument0, argument1):
                    return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_11()
                return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56), (state, ))
            value_12 = value_11()
            value_13 = value_12
            value_14 = ""
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_7, value_10, value_13, value_14,))
            value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_6, value_15, True)
            value_17 = value_16
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_17,))
            local_t2p_l1034_89709077ed_18 = value_18
            value_20 = local_t2p_l1034_89709077ed_18
            if value_20.tag != 7:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
            value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_21, "Boolean", 1.0, True)
            value_23 = local_t2p_l1034_89709077ed_18
            state.global_t2p_rt_core_ts_booleanGlobalCache_15280__231e0bf5a8.value = value_23
            value_24 = local_t2p_l1034_89709077ed_18
            value_25 = value_24.tag
            value_26 = value_25 == 7
            if value_26:
                value_27 = local_t2p_l1034_89709077ed_18
                if value_27.tag != 7:
                    raise PortableFault(1, None)
                value_28 = (value_27._payload[0] if type(value_27._payload) is tuple else value_27._payload[0].get())
                value_29 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b
                value_29 = value_29._value if not value_29._state else value_29.get()
                value_30 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_29, True)
                value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_28, "prototype", value_30, False, False, False, True)
            else:
                pass
            value_32 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b
            value_32 = value_32._value if not value_32._state else value_32.get()
            value_33 = local_t2p_l1034_89709077ed_18
            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_32, "constructor", value_33, False, True, True, True)
            value_35 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b
            value_35 = value_35._value if not value_35._state else value_35.get()
            def value_36():
                def invoke(argument0, argument1):
                    return unit_ac73ed8aef22.fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_36()
                return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7), (state, ))
            value_37 = value_36()
            value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "toString", value_37, True)
            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_35, "toString", value_38, False, True, True, True)
            value_40 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b
            value_40 = value_40._value if not value_40._state else value_40.get()
            def value_41():
                def invoke(argument0, argument1):
                    return unit_51fda80c043a.fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_41()
                return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c), (state, ))
            value_42 = value_41()
            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "valueOf", value_42, True)
            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_40, "valueOf", value_43, False, True, True, True)
        else:
            pass
        value_45 = state.global_t2p_rt_core_ts_booleanGlobalCache_15280__231e0bf5a8
        value_45 = value_45._value if not value_45._state else value_45.get()
        return value_45
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintRightByAbsolute_151_30dcd46c7d = False
def fn_t2p_rt_core_ts_bigintRightByAbsolute_151_30dcd46c7d(state, local_t2p_l1173_1088a66643_0, local_t2p_l1174_300cd6e339_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_bigintRightByAbsolute_151_30dcd46c7d"
    if not _by_value:
        local_t2p_l1173_1088a66643_0 = local_t2p_l1173_1088a66643_0._value if not local_t2p_l1173_1088a66643_0._state else local_t2p_l1173_1088a66643_0.get()
        local_t2p_l1174_300cd6e339_1 = local_t2p_l1174_300cd6e339_1._value if not local_t2p_l1174_300cd6e339_1._state else local_t2p_l1174_300cd6e339_1.get()
    global _linked_fn_t2p_rt_core_ts_bigintRightByAbsolute_151_30dcd46c7d, unit_524762336638, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_bigintRightByAbsolute_151_30dcd46c7d:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_bigintRightByAbsolute_151_30dcd46c7d = True
    try:
        value_3 = local_t2p_l1174_300cd6e339_1
        value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792(state, value_3, True)
        local_t2p_l1175_28e549dce9_4 = value_4
        value_6 = local_t2p_l1175_28e549dce9_4
        value_7 = value_6 < 0.0
        if value_7:
            value_8 = local_t2p_l1173_1088a66643_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
            if value_10:
                value_12 = "-1"
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, (value_12,))
                value_11 = value_13
            else:
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c(state)
                value_11 = value_14
            return value_11
        else:
            pass
        value_15 = local_t2p_l1173_1088a66643_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
        value_18 = not (value_17)
        if value_18:
            value_19 = local_t2p_l1173_1088a66643_0
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
            value_22 = local_t2p_l1175_28e549dce9_4
            value_23 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftRight_62_1b3777c68e(state, value_21, value_22, True)
            value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, False, value_23, True)
            return value_24
        else:
            pass
        value_25 = local_t2p_l1173_1088a66643_0
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
        value_28 = _Cell(1.0)
        value_29 = _Vector([value_28], 1)
        local_t2p_l1176_0132ea759c_29 = _Cell(value_29)
        value_31 = local_t2p_l1176_0132ea759c_29
        value_32 = value_31
        value_33 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magSub_3760____c5cc2fe9e2(state, value_27, value_32, True)
        value_34 = local_t2p_l1175_28e549dce9_4
        value_35 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftRight_62_1b3777c68e(state, value_33, value_34, True)
        local_t2p_l1177_430b8f22ad_35 = value_35
        value_37 = local_t2p_l1177_430b8f22ad_35
        value_38 = _Cell(1.0)
        value_39 = _Vector([value_38], 1)
        local_t2p_l1178_c094519707_39 = _Cell(value_39)
        value_41 = local_t2p_l1178_c094519707_39
        value_42 = value_41
        value_43 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magAdd_3331____1ff7b303bb(state, value_37, value_42, True)
        value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, True, value_43, True)
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintOperation_153903____72c0b23781 = False
def fn_t2p_rt_core_ts_bigintOperation_153903____72c0b23781(state, local_t2p_l1189_3bb59b895a_0, local_t2p_l1190_7168b3a1f4_1, local_t2p_l1191_f17017950f_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_bigintOperation_153903____72c0b23781"
    if not _by_value:
        local_t2p_l1189_3bb59b895a_0 = local_t2p_l1189_3bb59b895a_0._value if not local_t2p_l1189_3bb59b895a_0._state else local_t2p_l1189_3bb59b895a_0.get()
        local_t2p_l1190_7168b3a1f4_1 = local_t2p_l1190_7168b3a1f4_1._value if not local_t2p_l1190_7168b3a1f4_1._state else local_t2p_l1190_7168b3a1f4_1.get()
        local_t2p_l1191_f17017950f_2 = local_t2p_l1191_f17017950f_2._value if not local_t2p_l1191_f17017950f_2._state else local_t2p_l1191_f17017950f_2.get()
    global _linked_fn_t2p_rt_core_ts_bigintOperation_153903____72c0b23781, unit_232313f05355, unit_524762336638, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_bigintOperation_153903____72c0b23781:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_bigintOperation_153903____72c0b23781 = True
    try:
        value_4 = local_t2p_l1190_7168b3a1f4_1
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72(state, value_4, True)
        local_t2p_l1192_c7aab0fa79_5 = value_5
        value_7 = local_t2p_l1191_f17017950f_2
        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72(state, value_7, True)
        local_t2p_l1193_dbd913d0dd_8 = value_8
        value_10 = local_t2p_l1189_3bb59b895a_0
        value_11 = value_10 == "Add"
        if value_11:
            value_12 = local_t2p_l1192_c7aab0fa79_5
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
            value_15 = local_t2p_l1192_c7aab0fa79_5
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
            value_18 = local_t2p_l1193_dbd913d0dd_8
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
            value_21 = local_t2p_l1193_dbd913d0dd_8
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
            value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce(state, value_14, value_17, value_20, value_23, True)
            return value_24
        else:
            pass
        value_25 = local_t2p_l1189_3bb59b895a_0
        value_26 = value_25 == "Sub"
        if value_26:
            value_27 = local_t2p_l1192_c7aab0fa79_5
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
            value_30 = local_t2p_l1192_c7aab0fa79_5
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
            value_33 = local_t2p_l1193_dbd913d0dd_8
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
            value_36 = not (value_35)
            value_37 = local_t2p_l1193_dbd913d0dd_8
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
            value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce(state, value_29, value_32, value_36, value_39, True)
            return value_40
        else:
            pass
        value_41 = local_t2p_l1189_3bb59b895a_0
        value_42 = value_41 == "Mul"
        if value_42:
            value_43 = local_t2p_l1192_c7aab0fa79_5
            value_44 = local_t2p_l1193_dbd913d0dd_8
            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_bigintMultiplySigned_1507_a63322ff75(state, value_43, value_44, True)
            local_t2p_l1194_eb8a6869ea_45 = value_45
            value_47 = local_t2p_l1194_eb8a6869ea_45
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
            value_50 = local_t2p_l1194_eb8a6869ea_45
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
            value_53 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_49, value_52, True)
            return value_53
        else:
            pass
        value_54 = local_t2p_l1189_3bb59b895a_0
        value_55 = value_54 == "Div"
        value_56 = value_55
        if not value_55:
            value_57 = local_t2p_l1189_3bb59b895a_0
            value_58 = value_57 == "Rem"
            value_56 = value_58
        if value_56:
            value_59 = local_t2p_l1193_dbd913d0dd_8
            if value_59 is None:
                raise PortableFault(1, None)
            value_60 = value_59._value if not value_59._state else value_59.get()
            value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = len(value_62.cells)
            value_64 = int(value_63) & ((1 << 64) - 1)
            value_65 = float(value_64)
            value_66 = value_65 == 0.0
            if value_66:
                value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                value_68 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_67, "Division by zero", True)
                value_69 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_68, True)
                return value_69
            else:
                pass
            value_70 = local_t2p_l1192_c7aab0fa79_5
            if value_70 is None:
                raise PortableFault(1, None)
            value_71 = value_70._value if not value_70._state else value_70.get()
            value_72 = (value_71._fields[1].get() if value_71._addressed & (1 << 1) else value_71._fields[1])
            value_73 = local_t2p_l1193_dbd913d0dd_8
            if value_73 is None:
                raise PortableFault(1, None)
            value_74 = value_73._value if not value_73._state else value_73.get()
            value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
            value_76 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, value_72, value_75, True)
            value_77 = value_76 < 0.0
            if value_77:
                value_78 = local_t2p_l1189_3bb59b895a_0
                value_79 = value_78 == "Div"
                if value_79:
                    value_81 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c(state)
                    value_80 = value_81
                else:
                    value_82 = local_t2p_l1192_c7aab0fa79_5
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82._value if not value_82._state else value_82.get()
                    value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                    value_85 = local_t2p_l1192_c7aab0fa79_5
                    if value_85 is None:
                        raise PortableFault(1, None)
                    value_86 = value_85._value if not value_85._state else value_85.get()
                    value_87 = (value_86._fields[1].get() if value_86._addressed & (1 << 1) else value_86._fields[1])
                    value_88 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_84, value_87, True)
                    value_80 = value_88
                return value_80
            else:
                pass
            value_89 = local_t2p_l1192_c7aab0fa79_5
            if value_89 is None:
                raise PortableFault(1, None)
            value_90 = value_89._value if not value_89._state else value_89.get()
            value_91 = (value_90._fields[1].get() if value_90._addressed & (1 << 1) else value_90._fields[1])
            value_92 = local_t2p_l1193_dbd913d0dd_8
            if value_92 is None:
                raise PortableFault(1, None)
            value_93 = value_92._value if not value_92._state else value_92.get()
            value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
            value_95 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magDivMod_4951___33c8fc6d46(state, value_91, value_94, True)
            local_t2p_l1195_3eea0226e0_95 = value_95
            value_97 = local_t2p_l1189_3bb59b895a_0
            value_98 = value_97 == "Div"
            if value_98:
                value_99 = local_t2p_l1192_c7aab0fa79_5
                if value_99 is None:
                    raise PortableFault(1, None)
                value_100 = value_99._value if not value_99._state else value_99.get()
                value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                value_102 = local_t2p_l1193_dbd913d0dd_8
                if value_102 is None:
                    raise PortableFault(1, None)
                value_103 = value_102._value if not value_102._state else value_102.get()
                value_104 = (value_103._fields[0].get() if value_103._addressed & (1 << 0) else value_103._fields[0])
                value_105 = value_101 != value_104
                value_106 = local_t2p_l1195_3eea0226e0_95
                if value_106 is None:
                    raise PortableFault(1, None)
                value_107 = value_106._value if not value_106._state else value_106.get()
                value_108 = (value_107._fields[0].get() if value_107._addressed & (1 << 0) else value_107._fields[0])
                value_109 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_105, value_108, True)
                return value_109
            else:
                pass
            value_110 = local_t2p_l1192_c7aab0fa79_5
            if value_110 is None:
                raise PortableFault(1, None)
            value_111 = value_110._value if not value_110._state else value_110.get()
            value_112 = (value_111._fields[0].get() if value_111._addressed & (1 << 0) else value_111._fields[0])
            value_113 = local_t2p_l1195_3eea0226e0_95
            if value_113 is None:
                raise PortableFault(1, None)
            value_114 = value_113._value if not value_113._state else value_113.get()
            value_115 = (value_114._fields[1].get() if value_114._addressed & (1 << 1) else value_114._fields[1])
            value_116 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_112, value_115, True)
            return value_116
        else:
            pass
        value_117 = local_t2p_l1189_3bb59b895a_0
        value_118 = value_117 == "Exp"
        if value_118:
            value_119 = local_t2p_l1192_c7aab0fa79_5
            value_120 = local_t2p_l1193_dbd913d0dd_8
            value_121 = unit_232313f05355.fn_t2p_rt_core_ts_bigintExponentiate_152234_0c0cc72f6b(state, value_119, value_120, True)
            return value_121
        else:
            pass
        value_122 = local_t2p_l1189_3bb59b895a_0
        value_123 = value_122 == "Shl"
        value_124 = value_123
        if not value_123:
            value_125 = local_t2p_l1189_3bb59b895a_0
            value_126 = value_125 == "Sar"
            value_124 = value_126
        if value_124:
            value_127 = local_t2p_l1193_dbd913d0dd_8
            if value_127 is None:
                raise PortableFault(1, None)
            value_128 = value_127._value if not value_127._state else value_127.get()
            value_129 = (value_128._fields[1].get() if value_128._addressed & (1 << 1) else value_128._fields[1])
            if value_129 is None:
                raise PortableFault(1, None)
            value_130 = value_129._value if not value_129._state else value_129.get()
            value_131 = len(value_130.cells)
            value_132 = int(value_131) & ((1 << 64) - 1)
            value_133 = float(value_132)
            value_134 = value_133 == 0.0
            value_135 = value_134
            if not value_134:
                value_136 = local_t2p_l1192_c7aab0fa79_5
                if value_136 is None:
                    raise PortableFault(1, None)
                value_137 = value_136._value if not value_136._state else value_136.get()
                value_138 = (value_137._fields[1].get() if value_137._addressed & (1 << 1) else value_137._fields[1])
                if value_138 is None:
                    raise PortableFault(1, None)
                value_139 = value_138._value if not value_138._state else value_138.get()
                value_140 = len(value_139.cells)
                value_141 = int(value_140) & ((1 << 64) - 1)
                value_142 = float(value_141)
                value_143 = value_142 == 0.0
                value_135 = value_143
            if value_135:
                value_144 = local_t2p_l1192_c7aab0fa79_5
                if value_144 is None:
                    raise PortableFault(1, None)
                value_145 = value_144._value if not value_144._state else value_144.get()
                value_146 = (value_145._fields[0].get() if value_145._addressed & (1 << 0) else value_145._fields[0])
                value_147 = local_t2p_l1192_c7aab0fa79_5
                if value_147 is None:
                    raise PortableFault(1, None)
                value_148 = value_147._value if not value_147._state else value_147.get()
                value_149 = (value_148._fields[1].get() if value_148._addressed & (1 << 1) else value_148._fields[1])
                value_150 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_146, value_149, True)
                return value_150
            else:
                pass
            value_151 = local_t2p_l1189_3bb59b895a_0
            value_152 = value_151 == "Shl"
            value_153 = local_t2p_l1193_dbd913d0dd_8
            if value_153 is None:
                raise PortableFault(1, None)
            value_154 = value_153._value if not value_153._state else value_153.get()
            value_155 = (value_154._fields[0].get() if value_154._addressed & (1 << 0) else value_154._fields[0])
            value_156 = value_152 != value_155
            local_t2p_l1196_a0afc2fcaa_156 = value_156
            value_158 = local_t2p_l1196_a0afc2fcaa_156
            if value_158:
                value_160 = local_t2p_l1192_c7aab0fa79_5
                value_161 = local_t2p_l1193_dbd913d0dd_8
                if value_161 is None:
                    raise PortableFault(1, None)
                value_162 = value_161._value if not value_161._state else value_161.get()
                value_163 = (value_162._fields[1].get() if value_162._addressed & (1 << 1) else value_162._fields[1])
                value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_bigintLeftByAbsolute_1514_80adcc0082(state, value_160, value_163, True)
                value_159 = value_164
            else:
                value_165 = local_t2p_l1192_c7aab0fa79_5
                value_166 = local_t2p_l1193_dbd913d0dd_8
                if value_166 is None:
                    raise PortableFault(1, None)
                value_167 = value_166._value if not value_166._state else value_166.get()
                value_168 = (value_167._fields[1].get() if value_167._addressed & (1 << 1) else value_167._fields[1])
                value_169 = fn_t2p_rt_core_ts_bigintRightByAbsolute_151_30dcd46c7d(state, value_165, value_168, True)
                value_159 = value_169
            return value_159
        else:
            pass
        value_170 = local_t2p_l1189_3bb59b895a_0
        value_171 = value_170 == "Shr"
        if value_171:
            value_172 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "BigInts have no unsigned right shift, use >> instead", True)
            return value_172
        else:
            pass
        value_173 = local_t2p_l1189_3bb59b895a_0
        value_174 = value_173 == "And"
        value_175 = value_174
        if not value_174:
            value_176 = local_t2p_l1189_3bb59b895a_0
            value_177 = value_176 == "Or"
            value_175 = value_177
        value_178 = value_175
        if not value_175:
            value_179 = local_t2p_l1189_3bb59b895a_0
            value_180 = value_179 == "Xor"
            value_178 = value_180
        if value_178:
            value_181 = local_t2p_l1189_3bb59b895a_0
            value_182 = value_181 == "And"
            value_183 = value_182
            if value_182:
                value_184 = local_t2p_l1192_c7aab0fa79_5
                if value_184 is None:
                    raise PortableFault(1, None)
                value_185 = value_184._value if not value_184._state else value_184.get()
                value_186 = (value_185._fields[0].get() if value_185._addressed & (1 << 0) else value_185._fields[0])
                value_183 = value_186
            value_187 = value_183
            if value_183:
                value_188 = local_t2p_l1193_dbd913d0dd_8
                if value_188 is None:
                    raise PortableFault(1, None)
                value_189 = value_188._value if not value_188._state else value_188.get()
                value_190 = (value_189._fields[0].get() if value_189._addressed & (1 << 0) else value_189._fields[0])
                value_187 = value_190
            value_191 = value_187
            if not value_187:
                value_192 = local_t2p_l1189_3bb59b895a_0
                value_193 = value_192 == "Xor"
                value_194 = value_193
                if value_193:
                    value_195 = local_t2p_l1192_c7aab0fa79_5
                    if value_195 is None:
                        raise PortableFault(1, None)
                    value_196 = value_195._value if not value_195._state else value_195.get()
                    value_197 = (value_196._fields[0].get() if value_196._addressed & (1 << 0) else value_196._fields[0])
                    value_198 = local_t2p_l1193_dbd913d0dd_8
                    if value_198 is None:
                        raise PortableFault(1, None)
                    value_199 = value_198._value if not value_198._state else value_198.get()
                    value_200 = (value_199._fields[0].get() if value_199._addressed & (1 << 0) else value_199._fields[0])
                    value_201 = value_197 != value_200
                    value_194 = value_201
                value_191 = value_194
            if value_191:
                value_202 = local_t2p_l1192_c7aab0fa79_5
                if value_202 is None:
                    raise PortableFault(1, None)
                value_203 = value_202._value if not value_202._state else value_202.get()
                value_204 = (value_203._fields[1].get() if value_203._addressed & (1 << 1) else value_203._fields[1])
                value_205 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_digits64_149884____3f83515717(state, value_204, True)
                local_t2p_l1197_7d28133d04_205 = value_205
                value_207 = local_t2p_l1193_dbd913d0dd_8
                if value_207 is None:
                    raise PortableFault(1, None)
                value_208 = value_207._value if not value_207._state else value_207.get()
                value_209 = (value_208._fields[1].get() if value_208._addressed & (1 << 1) else value_208._fields[1])
                value_210 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_digits64_149884____3f83515717(state, value_209, True)
                local_t2p_l1198_5d4ea10ee2_210 = value_210
                value_212 = local_t2p_l1197_7d28133d04_205
                value_213 = local_t2p_l1198_5d4ea10ee2_210
                value_214 = value_212 > value_213
                if value_214:
                    value_216 = local_t2p_l1197_7d28133d04_205
                    value_215 = value_216
                else:
                    value_217 = local_t2p_l1198_5d4ea10ee2_210
                    value_215 = value_217
                value_218 = value_215 + 1.0
                value_219 = state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__1f5d2e0577
                value_219 = value_219._value if not value_219._state else value_219.get()
                value_220 = value_218 > value_219
                if value_220:
                    value_221 = unit_de618a50001c.fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37(state)
                    return value_221
                else:
                    pass
            else:
                pass
            value_222 = local_t2p_l1189_3bb59b895a_0
            value_223 = local_t2p_l1192_c7aab0fa79_5
            if value_223 is None:
                raise PortableFault(1, None)
            value_224 = value_223._value if not value_223._state else value_223.get()
            value_225 = (value_224._fields[0].get() if value_224._addressed & (1 << 0) else value_224._fields[0])
            value_226 = local_t2p_l1192_c7aab0fa79_5
            if value_226 is None:
                raise PortableFault(1, None)
            value_227 = value_226._value if not value_226._state else value_226.get()
            value_228 = (value_227._fields[1].get() if value_227._addressed & (1 << 1) else value_227._fields[1])
            value_229 = local_t2p_l1193_dbd913d0dd_8
            if value_229 is None:
                raise PortableFault(1, None)
            value_230 = value_229._value if not value_229._state else value_229.get()
            value_231 = (value_230._fields[0].get() if value_230._addressed & (1 << 0) else value_230._fields[0])
            value_232 = local_t2p_l1193_dbd913d0dd_8
            if value_232 is None:
                raise PortableFault(1, None)
            value_233 = value_232._value if not value_232._state else value_232.get()
            value_234 = (value_233._fields[1].get() if value_233._addressed & (1 << 1) else value_233._fields[1])
            value_235 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magBitwise_7590__60a9057bfc(state, value_222, value_225, value_228, value_231, value_234, True)
            local_t2p_l1199_490996e109_235 = value_235
            value_237 = local_t2p_l1199_490996e109_235
            if value_237 is None:
                raise PortableFault(1, None)
            value_238 = value_237._value if not value_237._state else value_237.get()
            value_239 = (value_238._fields[0].get() if value_238._addressed & (1 << 0) else value_238._fields[0])
            value_240 = local_t2p_l1199_490996e109_235
            if value_240 is None:
                raise PortableFault(1, None)
            value_241 = value_240._value if not value_240._state else value_240.get()
            value_242 = (value_241._fields[1].get() if value_241._addressed & (1 << 1) else value_241._fields[1])
            value_243 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_239, value_242, True)
            return value_243
        else:
            pass
        value_244 = local_t2p_l1189_3bb59b895a_0
        value_245 = "t2p: unknown BigInt operation " + value_244
        value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_245, True)
        return value_246
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1 = False
def fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1(state, local_t2p_l1315_6d85839cc5_0, local_t2p_l1316_94b83c0777_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1"
    if not _by_value:
        local_t2p_l1315_6d85839cc5_0 = local_t2p_l1315_6d85839cc5_0._value if not local_t2p_l1315_6d85839cc5_0._state else local_t2p_l1315_6d85839cc5_0.get()
        local_t2p_l1316_94b83c0777_1 = local_t2p_l1316_94b83c0777_1._value if not local_t2p_l1316_94b83c0777_1._state else local_t2p_l1316_94b83c0777_1.get()
    global _linked_fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1 = True
    try:
        value_3 = local_t2p_l1315_6d85839cc5_0
        value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed(state, value_3, "charCodeAt", True)
        local_t2p_l1317_65ba9e4b78_4 = value_4
        value_6 = local_t2p_l1316_94b83c0777_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_7, True)
        local_t2p_l1318_7602cd944c_8 = value_8
        value_10 = local_t2p_l1318_7602cd944c_8
        value_11 = value_10 < 0.0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l1318_7602cd944c_8
            value_14 = local_t2p_l1317_65ba9e4b78_4
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 >= value_18
            value_12 = value_19
        if value_12:
            if 0.0 == 0.0:
                value_20 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_20 = 0.0 / 0.0
            value_21 = value_20
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
            return value_22
        else:
            pass
        value_23 = local_t2p_l1317_65ba9e4b78_4
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = local_t2p_l1318_7602cd944c_8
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
        value_28 = value_24.cells[value_27]
        value_28 = value_28._value if not value_28._state else value_28.get()
        value_29 = value_28
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_29,))
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringStartsWith_168776___b86321993d = False
def fn_t2p_rt_core_ts_stringStartsWith_168776___b86321993d(state, local_t2p_l1346_ad29a86e6d_0, local_t2p_l1347_9a48aa4f2f_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringStartsWith_168776___b86321993d"
    if not _by_value:
        local_t2p_l1346_ad29a86e6d_0 = local_t2p_l1346_ad29a86e6d_0._value if not local_t2p_l1346_ad29a86e6d_0._state else local_t2p_l1346_ad29a86e6d_0.get()
        local_t2p_l1347_9a48aa4f2f_1 = local_t2p_l1347_9a48aa4f2f_1._value if not local_t2p_l1347_9a48aa4f2f_1._state else local_t2p_l1347_9a48aa4f2f_1.get()
    global _linked_fn_t2p_rt_core_ts_stringStartsWith_168776___b86321993d, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringStartsWith_168776___b86321993d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringStartsWith_168776___b86321993d = True
    try:
        value_3 = local_t2p_l1346_ad29a86e6d_0
        value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_3, "startsWith", True)
        local_t2p_l1348_742556e8e3_4 = value_4
        value_6 = local_t2p_l1347_9a48aa4f2f_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736(state, value_7, "startsWith", True)
        value_9 = local_t2p_l1347_9a48aa4f2f_1
        value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_argUnits_163799____4650281b43(state, value_9, 0.0, True)
        local_t2p_l1349_ff749b0420_10 = value_10
        value_12 = local_t2p_l1347_9a48aa4f2f_1
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 1.0, True)
        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_13, True)
        value_15 = local_t2p_l1348_742556e8e3_4
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = len(value_16.cells)
        value_18 = int(value_17) & ((1 << 64) - 1)
        value_19 = float(value_18)
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, value_14, 0.0, value_19, True)
        local_t2p_l1350_ddfdc68450_20 = value_20
        value_22 = local_t2p_l1348_742556e8e3_4
        value_23 = local_t2p_l1349_ff749b0420_10
        value_24 = local_t2p_l1350_ddfdc68450_20
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_unitsMatchAt_165497____b50737925f(state, value_22, value_23, value_24, True)
        value_26 = value_25
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringPadEnd_172810____8d23952c1c = False
def fn_t2p_rt_core_ts_stringPadEnd_172810____8d23952c1c(state, local_t2p_l1409_8ad94046d1_0, local_t2p_l1410_94bf5acd57_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringPadEnd_172810____8d23952c1c"
    if not _by_value:
        local_t2p_l1409_8ad94046d1_0 = local_t2p_l1409_8ad94046d1_0._value if not local_t2p_l1409_8ad94046d1_0._state else local_t2p_l1409_8ad94046d1_0.get()
        local_t2p_l1410_94bf5acd57_1 = local_t2p_l1410_94bf5acd57_1._value if not local_t2p_l1410_94bf5acd57_1._state else local_t2p_l1410_94bf5acd57_1.get()
    global _linked_fn_t2p_rt_core_ts_stringPadEnd_172810____8d23952c1c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_stringPadEnd_172810____8d23952c1c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_stringPadEnd_172810____8d23952c1c = True
    try:
        value_3 = local_t2p_l1409_8ad94046d1_0
        value_4 = local_t2p_l1410_94bf5acd57_1
        value_5 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_padUnits_171757____6931cfff10(state, value_3, value_4, "padEnd", False, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_lowerOf_186610____462a37894e = False
def fn_t2p_rt_core_ts_lowerOf_186610____462a37894e(state, local_t2p_l1564_e5776ec7dd_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_lowerOf_186610____462a37894e"
    if not _by_value:
        local_t2p_l1564_e5776ec7dd_0 = local_t2p_l1564_e5776ec7dd_0._value if not local_t2p_l1564_e5776ec7dd_0._state else local_t2p_l1564_e5776ec7dd_0.get()
    global _linked_fn_t2p_rt_core_ts_lowerOf_186610____462a37894e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_lowerOf_186610____462a37894e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_lowerOf_186610____462a37894e = True
    try:
        value_2 = local_t2p_l1564_e5776ec7dd_0
        value_3 = value_2 < 128.0
        if value_3:
            value_4 = local_t2p_l1564_e5776ec7dd_0
            value_5 = value_4 >= 65.0
            value_6 = value_5
            if value_5:
                value_7 = local_t2p_l1564_e5776ec7dd_0
                value_8 = value_7 <= 90.0
                value_6 = value_8
            if value_6:
                value_10 = local_t2p_l1564_e5776ec7dd_0
                value_11 = value_10 + 32.0
                value_9 = value_11
            else:
                value_12 = local_t2p_l1564_e5776ec7dd_0
                value_9 = value_12
            return value_9
        else:
            pass
        value_13 = local_t2p_l1564_e5776ec7dd_0
        value_14 = value_13 < 256.0
        if value_14:
            value_15 = local_t2p_l1564_e5776ec7dd_0
            value_16 = value_15 >= 192.0
            value_17 = value_16
            if value_16:
                value_18 = local_t2p_l1564_e5776ec7dd_0
                value_19 = value_18 <= 222.0
                value_17 = value_19
            value_20 = value_17
            if value_17:
                value_21 = local_t2p_l1564_e5776ec7dd_0
                value_22 = value_21 != 215.0
                value_20 = value_22
            if value_20:
                value_24 = local_t2p_l1564_e5776ec7dd_0
                value_25 = value_24 + 32.0
                value_23 = value_25
            else:
                value_26 = local_t2p_l1564_e5776ec7dd_0
                value_23 = value_26
            return value_23
        else:
            pass
        value_27 = local_t2p_l1564_e5776ec7dd_0
        value_28 = value_27 < 384.0
        if value_28:
            value_29 = local_t2p_l1564_e5776ec7dd_0
            value_30 = value_29 == 304.0
            if value_30:
                value_31 = -(1.0)
                return value_31
            else:
                pass
            value_32 = local_t2p_l1564_e5776ec7dd_0
            value_33 = value_32 == 376.0
            if value_33:
                return 255.0
            else:
                pass
            value_34 = local_t2p_l1564_e5776ec7dd_0
            value_35 = value_34 >= 256.0
            value_36 = value_35
            if value_35:
                value_37 = local_t2p_l1564_e5776ec7dd_0
                value_38 = value_37 <= 311.0
                value_36 = value_38
            value_39 = value_36
            if not value_36:
                value_40 = local_t2p_l1564_e5776ec7dd_0
                value_41 = value_40 >= 330.0
                value_42 = value_41
                if value_41:
                    value_43 = local_t2p_l1564_e5776ec7dd_0
                    value_44 = value_43 <= 375.0
                    value_42 = value_44
                value_39 = value_42
            if value_39:
                value_45 = local_t2p_l1564_e5776ec7dd_0
                if 2.0 == 0.0:
                    value_46 = float('nan')
                else:
                    try:
                        value_46 = math.fmod(value_45, 2.0)
                    except ValueError:
                        value_46 = float('nan')
                value_47 = value_46 == 0.0
                if value_47:
                    value_49 = local_t2p_l1564_e5776ec7dd_0
                    value_50 = value_49 + 1.0
                    value_48 = value_50
                else:
                    value_51 = local_t2p_l1564_e5776ec7dd_0
                    value_48 = value_51
                return value_48
            else:
                pass
            value_52 = local_t2p_l1564_e5776ec7dd_0
            value_53 = value_52 >= 313.0
            value_54 = value_53
            if value_53:
                value_55 = local_t2p_l1564_e5776ec7dd_0
                value_56 = value_55 <= 328.0
                value_54 = value_56
            value_57 = value_54
            if not value_54:
                value_58 = local_t2p_l1564_e5776ec7dd_0
                value_59 = value_58 >= 377.0
                value_60 = value_59
                if value_59:
                    value_61 = local_t2p_l1564_e5776ec7dd_0
                    value_62 = value_61 <= 382.0
                    value_60 = value_62
                value_57 = value_60
            if value_57:
                value_63 = local_t2p_l1564_e5776ec7dd_0
                if 2.0 == 0.0:
                    value_64 = float('nan')
                else:
                    try:
                        value_64 = math.fmod(value_63, 2.0)
                    except ValueError:
                        value_64 = float('nan')
                value_65 = value_64 == 1.0
                if value_65:
                    value_67 = local_t2p_l1564_e5776ec7dd_0
                    value_68 = value_67 + 1.0
                    value_66 = value_68
                else:
                    value_69 = local_t2p_l1564_e5776ec7dd_0
                    value_66 = value_69
                return value_66
            else:
                pass
            value_70 = local_t2p_l1564_e5776ec7dd_0
            return value_70
        else:
            pass
        value_71 = local_t2p_l1564_e5776ec7dd_0
        value_72 = value_71 >= 902.0
        value_73 = value_72
        if value_72:
            value_74 = local_t2p_l1564_e5776ec7dd_0
            value_75 = value_74 <= 974.0
            value_73 = value_75
        if value_73:
            value_76 = local_t2p_l1564_e5776ec7dd_0
            value_77 = value_76 >= 913.0
            value_78 = value_77
            if value_77:
                value_79 = local_t2p_l1564_e5776ec7dd_0
                value_80 = value_79 <= 937.0
                value_78 = value_80
            value_81 = value_78
            if value_78:
                value_82 = local_t2p_l1564_e5776ec7dd_0
                value_83 = value_82 != 930.0
                value_81 = value_83
            if value_81:
                value_84 = local_t2p_l1564_e5776ec7dd_0
                value_85 = value_84 + 32.0
                return value_85
            else:
                pass
            value_86 = local_t2p_l1564_e5776ec7dd_0
            value_87 = value_86 == 902.0
            if value_87:
                return 940.0
            else:
                pass
            value_88 = local_t2p_l1564_e5776ec7dd_0
            value_89 = value_88 >= 904.0
            value_90 = value_89
            if value_89:
                value_91 = local_t2p_l1564_e5776ec7dd_0
                value_92 = value_91 <= 906.0
                value_90 = value_92
            if value_90:
                value_93 = local_t2p_l1564_e5776ec7dd_0
                value_94 = value_93 + 37.0
                return value_94
            else:
                pass
            value_95 = local_t2p_l1564_e5776ec7dd_0
            value_96 = value_95 == 908.0
            if value_96:
                return 972.0
            else:
                pass
            value_97 = local_t2p_l1564_e5776ec7dd_0
            value_98 = value_97 == 910.0
            value_99 = value_98
            if not value_98:
                value_100 = local_t2p_l1564_e5776ec7dd_0
                value_101 = value_100 == 911.0
                value_99 = value_101
            if value_99:
                value_102 = local_t2p_l1564_e5776ec7dd_0
                value_103 = value_102 + 63.0
                return value_103
            else:
                pass
            value_104 = local_t2p_l1564_e5776ec7dd_0
            value_105 = value_104 == 938.0
            value_106 = value_105
            if not value_105:
                value_107 = local_t2p_l1564_e5776ec7dd_0
                value_108 = value_107 == 939.0
                value_106 = value_108
            if value_106:
                value_109 = local_t2p_l1564_e5776ec7dd_0
                value_110 = value_109 + 32.0
                return value_110
            else:
                pass
            value_111 = local_t2p_l1564_e5776ec7dd_0
            return value_111
        else:
            pass
        value_112 = local_t2p_l1564_e5776ec7dd_0
        value_113 = value_112 >= 1024.0
        value_114 = value_113
        if value_113:
            value_115 = local_t2p_l1564_e5776ec7dd_0
            value_116 = value_115 <= 1327.0
            value_114 = value_116
        if value_114:
            value_117 = local_t2p_l1564_e5776ec7dd_0
            value_118 = value_117 >= 1040.0
            value_119 = value_118
            if value_118:
                value_120 = local_t2p_l1564_e5776ec7dd_0
                value_121 = value_120 <= 1071.0
                value_119 = value_121
            if value_119:
                value_122 = local_t2p_l1564_e5776ec7dd_0
                value_123 = value_122 + 32.0
                return value_123
            else:
                pass
            value_124 = local_t2p_l1564_e5776ec7dd_0
            value_125 = value_124 >= 1024.0
            value_126 = value_125
            if value_125:
                value_127 = local_t2p_l1564_e5776ec7dd_0
                value_128 = value_127 <= 1039.0
                value_126 = value_128
            if value_126:
                value_129 = local_t2p_l1564_e5776ec7dd_0
                value_130 = value_129 + 80.0
                return value_130
            else:
                pass
            value_131 = local_t2p_l1564_e5776ec7dd_0
            value_132 = value_131 == 1216.0
            if value_132:
                return 1231.0
            else:
                pass
            value_133 = local_t2p_l1564_e5776ec7dd_0
            value_134 = value_133 >= 1120.0
            value_135 = value_134
            if value_134:
                value_136 = local_t2p_l1564_e5776ec7dd_0
                value_137 = value_136 <= 1153.0
                value_135 = value_137
            value_138 = value_135
            if not value_135:
                value_139 = local_t2p_l1564_e5776ec7dd_0
                value_140 = value_139 >= 1162.0
                value_141 = value_140
                if value_140:
                    value_142 = local_t2p_l1564_e5776ec7dd_0
                    value_143 = value_142 <= 1215.0
                    value_141 = value_143
                value_138 = value_141
            value_144 = value_138
            if not value_138:
                value_145 = local_t2p_l1564_e5776ec7dd_0
                value_146 = value_145 >= 1232.0
                value_147 = value_146
                if value_146:
                    value_148 = local_t2p_l1564_e5776ec7dd_0
                    value_149 = value_148 <= 1327.0
                    value_147 = value_149
                value_144 = value_147
            if value_144:
                value_150 = local_t2p_l1564_e5776ec7dd_0
                if 2.0 == 0.0:
                    value_151 = float('nan')
                else:
                    try:
                        value_151 = math.fmod(value_150, 2.0)
                    except ValueError:
                        value_151 = float('nan')
                value_152 = value_151 == 0.0
                if value_152:
                    value_154 = local_t2p_l1564_e5776ec7dd_0
                    value_155 = value_154 + 1.0
                    value_153 = value_155
                else:
                    value_156 = local_t2p_l1564_e5776ec7dd_0
                    value_153 = value_156
                return value_153
            else:
                pass
            value_157 = local_t2p_l1564_e5776ec7dd_0
            value_158 = value_157 >= 1217.0
            value_159 = value_158
            if value_158:
                value_160 = local_t2p_l1564_e5776ec7dd_0
                value_161 = value_160 <= 1230.0
                value_159 = value_161
            if value_159:
                value_162 = local_t2p_l1564_e5776ec7dd_0
                if 2.0 == 0.0:
                    value_163 = float('nan')
                else:
                    try:
                        value_163 = math.fmod(value_162, 2.0)
                    except ValueError:
                        value_163 = float('nan')
                value_164 = value_163 == 1.0
                if value_164:
                    value_166 = local_t2p_l1564_e5776ec7dd_0
                    value_167 = value_166 + 1.0
                    value_165 = value_167
                else:
                    value_168 = local_t2p_l1564_e5776ec7dd_0
                    value_165 = value_168
                return value_165
            else:
                pass
            value_169 = local_t2p_l1564_e5776ec7dd_0
            return value_169
        else:
            pass
        value_170 = local_t2p_l1564_e5776ec7dd_0
        value_171 = value_170 >= 65313.0
        value_172 = value_171
        if value_171:
            value_173 = local_t2p_l1564_e5776ec7dd_0
            value_174 = value_173 <= 65338.0
            value_172 = value_174
        if value_172:
            value_175 = local_t2p_l1564_e5776ec7dd_0
            value_176 = value_175 + 32.0
            return value_176
        else:
            pass
        value_177 = local_t2p_l1564_e5776ec7dd_0
        value_178 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_caseNotYet_183854____64df867a63(state, value_177, True)
        if value_178:
            value_180 = -(1.0)
            value_179 = value_180
        else:
            value_181 = local_t2p_l1564_e5776ec7dd_0
            value_179 = value_181
        return value_179
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33 = False
def fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33(state, local_t2p_l1805_e6b1443515_0, local_t2p_l1806_b3808705ac_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33"
    if not _by_value:
        local_t2p_l1805_e6b1443515_0 = local_t2p_l1805_e6b1443515_0._value if not local_t2p_l1805_e6b1443515_0._state else local_t2p_l1805_e6b1443515_0.get()
        local_t2p_l1806_b3808705ac_1 = local_t2p_l1806_b3808705ac_1._value if not local_t2p_l1806_b3808705ac_1._state else local_t2p_l1806_b3808705ac_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33 = True
    try:
        value_3 = local_t2p_l1805_e6b1443515_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1807_3763327257_4 = value_4
        value_6 = local_t2p_l1806_b3808705ac_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l1808_8d3b704df6_7 = value_7
        value_9 = local_t2p_l1808_8d3b704df6_7
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_9, True)
        value_11 = local_t2p_l1806_b3808705ac_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        local_t2p_l1809_c7c1522d57_12 = value_12
        local_t2p_l1810_149d83d473_13 = 0.0
        while True:
            value_15 = local_t2p_l1810_149d83d473_13
            value_16 = local_t2p_l1807_3763327257_4
            value_17 = value_15 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l1808_8d3b704df6_7
                value_20 = local_t2p_l1809_c7c1522d57_12
                value_21 = local_t2p_l1805_e6b1443515_0
                value_22 = local_t2p_l1810_149d83d473_13
                value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_21, value_22, True)
                value_24 = _Cell(value_23)
                value_25 = local_t2p_l1810_149d83d473_13
                value_26 = value_25
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
                value_28 = _Cell(value_27)
                value_29 = local_t2p_l1805_e6b1443515_0
                value_30 = _Cell(value_29)
                value_31 = _Vector([value_24, value_28, value_30], 3)
                local_t2p_l1811_fc8bc43709_31 = _Cell(value_31)
                value_33 = local_t2p_l1811_fc8bc43709_31
                value_34 = value_33
                value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_19, value_20, value_34, True)
                value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
                if value_36:
                    value_37 = local_t2p_l1810_149d83d473_13
                    value_38 = value_37
                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
                    return value_39
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_40 = local_t2p_l1810_149d83d473_13
                value_41 = value_40 + 1.0
                local_t2p_l1810_149d83d473_13 = value_41
            except _Continue:
                continue
            except _Break:
                break
        value_42 = -(1.0)
        value_43 = value_42
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_43,))
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_reflectConstructorCheck_2_a338d8b4f2 = False
def fn_t2p_rt_core_ts_reflectConstructorCheck_2_a338d8b4f2(state, local_t2p_l2155_4d58ccb075_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_reflectConstructorCheck_2_a338d8b4f2"
    if not _by_value:
        local_t2p_l2155_4d58ccb075_0 = local_t2p_l2155_4d58ccb075_0._value if not local_t2p_l2155_4d58ccb075_0._state else local_t2p_l2155_4d58ccb075_0.get()
    global _linked_fn_t2p_rt_core_ts_reflectConstructorCheck_2_a338d8b4f2, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_reflectConstructorCheck_2_a338d8b4f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_reflectConstructorCheck_2_a338d8b4f2 = True
    try:
        value_2 = local_t2p_l2155_4d58ccb075_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l2155_4d58ccb075_0
            value_7 = state.global_t2p_rt_core_ts_objectGlobalCache_15008___2e7446a37a
            value_7 = value_7._value if not value_7._state else value_7.get()
            value_8 = _storage._equal_e18b50ad06c684(value_6, value_7)
            value_9 = value_8
            if not value_8:
                value_10 = local_t2p_l2155_4d58ccb075_0
                value_11 = state.global_t2p_rt_core_ts_arrayGlobalCache_15063____bbb3b137b2
                value_11 = value_11._value if not value_11._state else value_11.get()
                value_12 = _storage._equal_e18b50ad06c684(value_10, value_11)
                value_9 = value_12
            value_13 = value_9
            if not value_9:
                value_14 = local_t2p_l2155_4d58ccb075_0
                value_15 = state.global_t2p_rt_core_ts_numberGlobalCache_15170___009c426a88
                value_15 = value_15._value if not value_15._state else value_15.get()
                value_16 = _storage._equal_e18b50ad06c684(value_14, value_15)
                value_13 = value_16
            value_17 = value_13
            if not value_13:
                value_18 = local_t2p_l2155_4d58ccb075_0
                value_19 = state.global_t2p_rt_core_ts_stringGlobalCache_15225___b3b05dc2db
                value_19 = value_19._value if not value_19._state else value_19.get()
                value_20 = _storage._equal_e18b50ad06c684(value_18, value_19)
                value_17 = value_20
            value_5 = value_17
        if value_5:
            value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: this builtin constructor needs its original allocation protocol", True)
        else:
            pass
        value_22 = local_t2p_l2155_4d58ccb075_0
        value_23 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, value_22, True)
        if value_23:
            return None
        else:
            pass
        value_24 = local_t2p_l2155_4d58ccb075_0
        value_25 = value_24.tag
        value_26 = value_25 != 7
        if value_26:
            value_27 = local_t2p_l2155_4d58ccb075_0
            value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_27, True)
            value_29 = value_28 + " is not a constructor"
            value_30 = "" + value_29
            value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_30, True)
            return None
        else:
            pass
        value_32 = local_t2p_l2155_4d58ccb075_0
        if value_32.tag != 7:
            raise PortableFault(1, None)
        value_33 = (value_32._payload[0] if type(value_32._payload) is tuple else value_32._payload[0].get())
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = (value_34._fields[6].get() if value_34._addressed & (1 << 6) else value_34._fields[6])
        value_36 = _storage._copy_f170232bf178d6(value_35, False)
        local_t2p_l2156_3417de69d5_36 = value_36
        local_t2p_l2157_93a8b1c3f5_37 = ""
        value_39 = local_t2p_l2156_3417de69d5_36
        value_40 = _storage._read_tag_f170232bf178d6(value_39, None)
        value_41 = value_40 == 5
        if value_41:
            value_42 = local_t2p_l2156_3417de69d5_36
            if value_42.tag != 5:
                raise PortableFault(1, None)
            value_43 = (value_42._payload[3] if type(value_42._payload) is tuple else value_42._payload[3].get())
            value_44 = value_43 == ""
            value_45 = value_44
            if not value_44:
                value_46 = local_t2p_l2156_3417de69d5_36
                if value_46.tag != 5:
                    raise PortableFault(1, None)
                value_47 = (value_46._payload[3] if type(value_46._payload) is tuple else value_46._payload[3].get())
                value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e(state, value_47, True)
                value_49 = value_48 > 100.0
                value_45 = value_49
            if value_45:
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: constructor diagnostics need original callable runtime text", True)
                return None
            else:
                pass
            value_51 = local_t2p_l2156_3417de69d5_36
            if value_51.tag != 5:
                raise PortableFault(1, None)
            value_52 = (value_51._payload[3] if type(value_51._payload) is tuple else value_51._payload[3].get())
            local_t2p_l2157_93a8b1c3f5_37 = value_52
        else:
            value_53 = local_t2p_l2156_3417de69d5_36
            value_54 = _storage._read_tag_f170232bf178d6(value_53, None)
            value_55 = value_54 == 9
            if value_55:
                value_56 = local_t2p_l2156_3417de69d5_36
                if value_56.tag != 9:
                    raise PortableFault(1, None)
                value_57 = (value_56._payload[0] if type(value_56._payload) is tuple else value_56._payload[0].get())
                value_58 = value_57 + "() { [native code] }"
                value_59 = "function " + value_58
                local_t2p_l2157_93a8b1c3f5_37 = value_59
            else:
                value_60 = local_t2p_l2156_3417de69d5_36
                value_61 = _storage._read_tag_f170232bf178d6(value_60, None)
                value_62 = value_61 == 3
                if value_62:
                    local_t2p_l2157_93a8b1c3f5_37 = "[object Array]"
                else:
                    value_63 = local_t2p_l2156_3417de69d5_36
                    value_64 = _storage._read_tag_f170232bf178d6(value_63, None)
                    value_65 = value_64 == 0
                    value_66 = value_65
                    if value_65:
                        value_67 = local_t2p_l2155_4d58ccb075_0
                        if value_67.tag != 7:
                            raise PortableFault(1, None)
                        value_68 = (value_67._payload[0] if type(value_67._payload) is tuple else value_67._payload[0].get())
                        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_68, True)
                        value_70 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
                        value_70 = value_70._value if not value_70._state else value_70.get()
                        value_71 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_70, True)
                        value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_69, value_71, True)
                        value_66 = value_72
                    if value_66:
                        local_t2p_l2157_93a8b1c3f5_37 = "#<Object>"
                    else:
                        value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: constructor diagnostics need original side-effect-free object inspection", True)
                        return None
        value_74 = local_t2p_l2157_93a8b1c3f5_37
        value_75 = value_74 + " is not a constructor"
        value_76 = "" + value_75
        value_77 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_76, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a = False
def fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a(state, local_t2p_l2158_8e8c6bef3e_0, local_t2p_l2159_dafe2c5c42_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a"
    if not _by_value:
        local_t2p_l2159_dafe2c5c42_1 = local_t2p_l2159_dafe2c5c42_1._value if not local_t2p_l2159_dafe2c5c42_1._state else local_t2p_l2159_dafe2c5c42_1.get()
    global _linked_fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a = True
    try:
        value_3 = local_t2p_l2159_dafe2c5c42_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l2160_492c193f66_4 = value_4
        value_6 = local_t2p_l2160_492c193f66_4
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_requireConstructBody_9305_ce9b454a20(state, value_6, True)
        value_8 = local_t2p_l2160_492c193f66_4
        value_9 = fn_t2p_rt_core_ts_reflectConstructorCheck_2_a338d8b4f2(state, value_8, True)
        value_10 = local_t2p_l2159_dafe2c5c42_1
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 < 3.0
        if value_15:
            value_17 = local_t2p_l2160_492c193f66_4
            value_16 = value_17
        else:
            value_18 = local_t2p_l2159_dafe2c5c42_1
            value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 2.0, True)
            value_16 = value_19
        local_t2p_l2161_f4c16a19cc_19 = value_16
        value_21 = local_t2p_l2159_dafe2c5c42_1
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = len(value_22.cells)
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = float(value_24)
        value_26 = value_25 >= 3.0
        if value_26:
            value_27 = local_t2p_l2161_f4c16a19cc_19
            value_28 = fn_t2p_rt_core_ts_reflectConstructorCheck_2_a338d8b4f2(state, value_27, True)
        else:
            pass
        value_29 = local_t2p_l2159_dafe2c5c42_1
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_29, 1.0, True)
        value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55(state, value_30, "Reflect.construct", True)
        local_t2p_l2162_9f7c4d84a0_31 = value_31
        value_33 = local_t2p_l2160_492c193f66_4
        value_34 = local_t2p_l2162_9f7c4d84a0_31
        value_35 = local_t2p_l2161_f4c16a19cc_19
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665(state, value_33, value_34, value_35, True)
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903 = False
def fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903(state, local_t2p_l2215_cc92003ec6_0, local_t2p_l2216_a79b808d12_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903"
    if not _by_value:
        local_t2p_l2216_a79b808d12_1 = local_t2p_l2216_a79b808d12_1._value if not local_t2p_l2216_a79b808d12_1._state else local_t2p_l2216_a79b808d12_1.get()
    global _linked_fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903 = True
    try:
        value_3 = local_t2p_l2216_a79b808d12_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l2217_917c6f84b1_4 = value_4
        value_6 = local_t2p_l2217_917c6f84b1_4
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Reflect.has called on non-object", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l2217_917c6f84b1_4
        value_11 = local_t2p_l2216_a79b808d12_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_12, True)
        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_10, value_13, True)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyPrototype_260648____45aa05a98a = False
def fn_t2p_rt_core_ts_proxyPrototype_260648____45aa05a98a(state, local_t2p_l2375_4d6e20cb2e_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_proxyPrototype_260648____45aa05a98a"
    if not _by_value:
        local_t2p_l2375_4d6e20cb2e_0 = local_t2p_l2375_4d6e20cb2e_0._value if not local_t2p_l2375_4d6e20cb2e_0._state else local_t2p_l2375_4d6e20cb2e_0.get()
    global _linked_fn_t2p_rt_core_ts_proxyPrototype_260648____45aa05a98a, unit_232313f05355, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_proxyPrototype_260648____45aa05a98a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_proxyPrototype_260648____45aa05a98a = True
    try:
        value_2 = local_t2p_l2375_4d6e20cb2e_0
        value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_2, "getPrototypeOf", True)
        local_t2p_l2376_82adad8ebe_3 = value_3
        value_5 = local_t2p_l2376_82adad8ebe_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        local_t2p_l2377_fdca215500_7 = value_7
        value_9 = local_t2p_l2376_82adad8ebe_3
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
        local_t2p_l2378_e598130898_11 = value_11
        value_13 = local_t2p_l2378_e598130898_11
        value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_13, "getPrototypeOf", True)
        local_t2p_l2379_235b47e7fe_14 = value_14
        value_16 = local_t2p_l2379_235b47e7fe_14
        value_17 = value_16.tag
        value_18 = value_17 == 0
        if value_18:
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_20 = _Cell(value_19)
            value_21 = local_t2p_l2377_fdca215500_7
            value_22 = _Cell(value_21)
            value_23 = _Vector([value_22], 1)
            local_t2p_l2380_79e4731f5d_23 = _Cell(value_23)
            value_25 = local_t2p_l2380_79e4731f5d_23
            value_26 = value_25
            value_27 = fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6(state, value_20, value_26, True)
            return value_27
        else:
            pass
        value_28 = local_t2p_l2379_235b47e7fe_14
        value_29 = local_t2p_l2378_e598130898_11
        value_30 = local_t2p_l2377_fdca215500_7
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_31], 1)
        local_t2p_l2381_bec785af05_32 = _Cell(value_32)
        value_34 = local_t2p_l2381_bec785af05_32
        value_35 = value_34
        value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_28, value_29, value_35, True)
        local_t2p_l2382_e4f1ef2514_36 = value_36
        value_38 = local_t2p_l2382_e4f1ef2514_36
        value_39 = value_38.tag
        value_40 = value_39 != 7
        value_41 = value_40
        if value_40:
            value_42 = local_t2p_l2382_e4f1ef2514_36
            value_43 = value_42.tag
            value_44 = value_43 != 1
            value_41 = value_44
        if value_41:
            value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "'getPrototypeOf' on proxy: trap returned neither object nor null", True)
            return value_45
        else:
            pass
        value_46 = local_t2p_l2377_fdca215500_7
        value_47 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_46, True)
        value_48 = not (value_47)
        value_49 = value_48
        if value_48:
            value_50 = local_t2p_l2382_e4f1ef2514_36
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_52 = _Cell(value_51)
            value_53 = local_t2p_l2377_fdca215500_7
            value_54 = _Cell(value_53)
            value_55 = _Vector([value_54], 1)
            local_t2p_l2383_20d39dd500_55 = _Cell(value_55)
            value_57 = local_t2p_l2383_20d39dd500_55
            value_58 = value_57
            value_59 = fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6(state, value_52, value_58, True)
            value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_50, value_59, True)
            value_61 = not (value_60)
            value_49 = value_61
        if value_49:
            value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "'getPrototypeOf' on proxy: proxy target is non-extensible but the trap did not return its actual prototype", True)
            return value_62
        else:
            pass
        value_63 = local_t2p_l2382_e4f1ef2514_36
        return value_63
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyDeleteMode_262212____21bfded573 = False
def fn_t2p_rt_core_ts_proxyDeleteMode_262212____21bfded573(state, local_t2p_l2393_83f2ec8e2a_0, local_t2p_l2394_09b31e8bbe_1, local_t2p_l2395_24c24955ca_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyDeleteMode_262212____21bfded573"
    if not _by_value:
        local_t2p_l2393_83f2ec8e2a_0 = local_t2p_l2393_83f2ec8e2a_0._value if not local_t2p_l2393_83f2ec8e2a_0._state else local_t2p_l2393_83f2ec8e2a_0.get()
        local_t2p_l2394_09b31e8bbe_1 = local_t2p_l2394_09b31e8bbe_1._value if not local_t2p_l2394_09b31e8bbe_1._state else local_t2p_l2394_09b31e8bbe_1.get()
        local_t2p_l2395_24c24955ca_2 = local_t2p_l2395_24c24955ca_2._value if not local_t2p_l2395_24c24955ca_2._state else local_t2p_l2395_24c24955ca_2.get()
    global _linked_fn_t2p_rt_core_ts_proxyDeleteMode_262212____21bfded573, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_proxyDeleteMode_262212____21bfded573:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_proxyDeleteMode_262212____21bfded573 = True
    try:
        value_4 = local_t2p_l2393_83f2ec8e2a_0
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_4, "deleteProperty", True)
        local_t2p_l2396_f7888f7815_5 = value_5
        value_7 = local_t2p_l2396_f7888f7815_5
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        local_t2p_l2397_41e4c50039_9 = value_9
        value_11 = local_t2p_l2396_f7888f7815_5
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
        local_t2p_l2398_8fbc045fe4_13 = value_13
        value_15 = local_t2p_l2398_8fbc045fe4_13
        value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_15, "deleteProperty", True)
        local_t2p_l2399_59d403042f_16 = value_16
        value_18 = local_t2p_l2399_59d403042f_16
        value_19 = value_18.tag
        value_20 = value_19 == 0
        if value_20:
            value_21 = local_t2p_l2397_41e4c50039_9
            value_22 = local_t2p_l2394_09b31e8bbe_1
            value_23 = local_t2p_l2395_24c24955ca_2
            value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, value_21, value_22, value_23, True)
            return value_24
        else:
            pass
        value_25 = local_t2p_l2399_59d403042f_16
        value_26 = local_t2p_l2398_8fbc045fe4_13
        value_27 = local_t2p_l2397_41e4c50039_9
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l2394_09b31e8bbe_1
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_28, value_30], 2)
        local_t2p_l2400_f66aabf3ee_31 = _Cell(value_31)
        value_33 = local_t2p_l2400_f66aabf3ee_31
        value_34 = value_33
        value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_25, value_26, value_34, True)
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
        value_37 = not (value_36)
        if value_37:
            value_38 = local_t2p_l2395_24c24955ca_2
            if value_38:
                value_39 = local_t2p_l2394_09b31e8bbe_1
                value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_39, True)
                value_41 = "'deleteProperty' on proxy: trap returned falsish for property '" + value_40
                value_42 = value_41 + "'"
                value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_42, True)
            else:
                pass
            return False
        else:
            pass
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_45 = _Cell(value_44)
        value_46 = local_t2p_l2397_41e4c50039_9
        value_47 = _Cell(value_46)
        value_48 = local_t2p_l2394_09b31e8bbe_1
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_47, value_49], 2)
        local_t2p_l2401_867febf691_50 = _Cell(value_50)
        value_52 = local_t2p_l2401_867febf691_50
        value_53 = value_52
        value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_45, value_53, True)
        local_t2p_l2402_533fd0da7e_54 = value_54
        value_56 = local_t2p_l2402_533fd0da7e_54
        value_57 = value_56.tag
        value_58 = value_57 == 0
        if value_58:
            return True
        else:
            pass
        value_59 = local_t2p_l2402_533fd0da7e_54
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "configurable", True)
        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_60, True)
        value_62 = not (value_61)
        if value_62:
            value_63 = local_t2p_l2394_09b31e8bbe_1
            value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_63, True)
            value_65 = "'deleteProperty' on proxy: trap returned truish for property '" + value_64
            value_66 = value_65 + "' which is non-configurable in the proxy target"
            value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_66, True)
        else:
            pass
        value_68 = local_t2p_l2397_41e4c50039_9
        value_69 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_68, True)
        value_70 = not (value_69)
        if value_70:
            value_71 = local_t2p_l2394_09b31e8bbe_1
            value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_71, True)
            value_73 = "'deleteProperty' on proxy: trap returned truish for property '" + value_72
            value_74 = value_73 + "' but the proxy target is non-extensible"
            value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_74, True)
        else:
            pass
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsReflectGlobal_265177____a5b051b641 = False
def fn_t2p_rt_core_ts_jsReflectGlobal_265177____a5b051b641(state):
    "Generated function: fn_t2p_rt_core_ts_jsReflectGlobal_265177____a5b051b641"
    global _linked_fn_t2p_rt_core_ts_jsReflectGlobal_265177____a5b051b641, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsReflectGlobal_265177____a5b051b641:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsReflectGlobal_265177____a5b051b641 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_reflectGlobalCache_238370_73a25973cf
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l2420_5f8d40f5de_4 = value_4
            value_6 = local_t2p_l2420_5f8d40f5de_4
            value_7 = value_6.tag
            value_8 = value_7 == 7
            if value_8:
                value_9 = None
                try:
                    value_11 = local_t2p_l2420_5f8d40f5de_4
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
                if value_9 is not None:
                    raise value_9
                value_10._cell(8).value = "Reflect"
                value_15 = local_t2p_l2420_5f8d40f5de_4
                if value_15.tag != 7:
                    raise PortableFault(1, None)
                value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
                value_18 = "Reflect"
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_16, value_17, value_19, False, False, True, True)
                value_21 = local_t2p_l2420_5f8d40f5de_4
                if value_21.tag != 7:
                    raise PortableFault(1, None)
                value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
                def value_23():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_23()
                    return _Function(fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a, invoke, clone, state._function_code(fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a), (state, ))
                value_24 = value_23()
                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "construct", 2.0, value_24, True)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_22, "construct", value_25, False, True, True, True)
                value_27 = local_t2p_l2420_5f8d40f5de_4
                if value_27.tag != 7:
                    raise PortableFault(1, None)
                value_28 = (value_27._payload[0] if type(value_27._payload) is tuple else value_27._payload[0].get())
                def value_29():
                    def invoke(argument0, argument1):
                        return unit_978244ecfe9e.fn_t2p_rt_core_ts_reflectGet_132981____65899318ce(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_29()
                    return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_reflectGet_132981____65899318ce, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_reflectGet_132981____65899318ce), (state, ))
                value_30 = value_29()
                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get", 2.0, value_30, True)
                value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_28, "get", value_31, False, True, True, True)
                value_33 = local_t2p_l2420_5f8d40f5de_4
                if value_33.tag != 7:
                    raise PortableFault(1, None)
                value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
                def value_35():
                    def invoke(argument0, argument1):
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_35()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb), (state, ))
                value_36 = value_35()
                value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "set", 3.0, value_36, True)
                value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_34, "set", value_37, False, True, True, True)
                value_39 = local_t2p_l2420_5f8d40f5de_4
                if value_39.tag != 7:
                    raise PortableFault(1, None)
                value_40 = (value_39._payload[0] if type(value_39._payload) is tuple else value_39._payload[0].get())
                def value_41():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_41()
                    return _Function(fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903, invoke, clone, state._function_code(fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903), (state, ))
                value_42 = value_41()
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "has", 2.0, value_42, True)
                value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_40, "has", value_43, False, True, True, True)
                value_45 = local_t2p_l2420_5f8d40f5de_4
                if value_45.tag != 7:
                    raise PortableFault(1, None)
                value_46 = (value_45._payload[0] if type(value_45._payload) is tuple else value_45._payload[0].get())
                def value_47():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_47()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231), (state, ))
                value_48 = value_47()
                value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "apply", 3.0, value_48, True)
                value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_46, "apply", value_49, False, True, True, True)
                value_51 = local_t2p_l2420_5f8d40f5de_4
                if value_51.tag != 7:
                    raise PortableFault(1, None)
                value_52 = (value_51._payload[0] if type(value_51._payload) is tuple else value_51._payload[0].get())
                def value_53():
                    def invoke(argument0, argument1):
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_53()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de), (state, ))
                value_54 = value_53()
                value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "getOwnPropertyDescriptor", 2.0, value_54, True)
                value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_52, "getOwnPropertyDescriptor", value_55, False, True, True, True)
                value_57 = local_t2p_l2420_5f8d40f5de_4
                if value_57.tag != 7:
                    raise PortableFault(1, None)
                value_58 = (value_57._payload[0] if type(value_57._payload) is tuple else value_57._payload[0].get())
                def value_59():
                    def invoke(argument0, argument1):
                        return unit_978244ecfe9e.fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_59()
                    return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5), (state, ))
                value_60 = value_59()
                value_61 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "defineProperty", 3.0, value_60, True)
                value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_58, "defineProperty", value_61, False, True, True, True)
                value_63 = local_t2p_l2420_5f8d40f5de_4
                if value_63.tag != 7:
                    raise PortableFault(1, None)
                value_64 = (value_63._payload[0] if type(value_63._payload) is tuple else value_63._payload[0].get())
                def value_65():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_reflectDelete_246340____7a7de4e4ff(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_65()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_reflectDelete_246340____7a7de4e4ff, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_reflectDelete_246340____7a7de4e4ff), (state, ))
                value_66 = value_65()
                value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "deleteProperty", 2.0, value_66, True)
                value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_64, "deleteProperty", value_67, False, True, True, True)
                value_69 = local_t2p_l2420_5f8d40f5de_4
                if value_69.tag != 7:
                    raise PortableFault(1, None)
                value_70 = (value_69._payload[0] if type(value_69._payload) is tuple else value_69._payload[0].get())
                def value_71():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_71()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f), (state, ))
                value_72 = value_71()
                value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "getPrototypeOf", 1.0, value_72, True)
                value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_70, "getPrototypeOf", value_73, False, True, True, True)
                value_75 = local_t2p_l2420_5f8d40f5de_4
                if value_75.tag != 7:
                    raise PortableFault(1, None)
                value_76 = (value_75._payload[0] if type(value_75._payload) is tuple else value_75._payload[0].get())
                def value_77():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_77()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326), (state, ))
                value_78 = value_77()
                value_79 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "isExtensible", 1.0, value_78, True)
                value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_76, "isExtensible", value_79, False, True, True, True)
                value_81 = local_t2p_l2420_5f8d40f5de_4
                if value_81.tag != 7:
                    raise PortableFault(1, None)
                value_82 = (value_81._payload[0] if type(value_81._payload) is tuple else value_81._payload[0].get())
                def value_83():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_83()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744), (state, ))
                value_84 = value_83()
                value_85 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "ownKeys", 1.0, value_84, True)
                value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_82, "ownKeys", value_85, False, True, True, True)
                value_87 = local_t2p_l2420_5f8d40f5de_4
                if value_87.tag != 7:
                    raise PortableFault(1, None)
                value_88 = (value_87._payload[0] if type(value_87._payload) is tuple else value_87._payload[0].get())
                def value_89():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_89()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb), (state, ))
                value_90 = value_89()
                value_91 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "setPrototypeOf", 2.0, value_90, True)
                value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_88, "setPrototypeOf", value_91, False, True, True, True)
                value_93 = local_t2p_l2420_5f8d40f5de_4
                if value_93.tag != 7:
                    raise PortableFault(1, None)
                value_94 = (value_93._payload[0] if type(value_93._payload) is tuple else value_93._payload[0].get())
                def value_95():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_95()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037), (state, ))
                value_96 = value_95()
                value_97 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "preventExtensions", 1.0, value_96, True)
                value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_94, "preventExtensions", value_97, False, True, True, True)
                value_99 = local_t2p_l2420_5f8d40f5de_4
                if value_99.tag != 7:
                    raise PortableFault(1, None)
                value_100 = (value_99._payload[0] if type(value_99._payload) is tuple else value_99._payload[0].get())
                value_101 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_100, "Reflect", True)
            else:
                pass
            value_102 = local_t2p_l2420_5f8d40f5de_4
            state.global_t2p_rt_core_ts_reflectGlobalCache_238370_73a25973cf.value = value_102
        else:
            pass
        value_103 = state.global_t2p_rt_core_ts_reflectGlobalCache_238370_73a25973cf
        value_103 = value_103._value if not value_103._state else value_103.get()
        return value_103
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272890____4e2b11ef34 = False
def fn_t2p_rt_core_ts_t2p_top_272890____4e2b11ef34(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272890____4e2b11ef34"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272890____4e2b11ef34, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272890____4e2b11ef34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_272890____4e2b11ef34 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_de618a50001c.fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "map", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275069____f04ebcf775 = False
def fn_t2p_rt_core_ts_t2p_top_275069____f04ebcf775(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275069____f04ebcf775"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275069____f04ebcf775, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275069____f04ebcf775:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275069____f04ebcf775 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "repeat", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275471____352626e267 = False
def fn_t2p_rt_core_ts_t2p_top_275471____352626e267(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275471____352626e267"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275471____352626e267, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275471____352626e267:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275471____352626e267 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_232313f05355.fn_t2p_rt_core_ts_stringLocaleCompare_18139_3cc93dc0a4(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_232313f05355.fn_t2p_rt_core_ts_stringLocaleCompare_18139_3cc93dc0a4, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_stringLocaleCompare_18139_3cc93dc0a4), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "localeCompare", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275534____87e064a342 = False
def fn_t2p_rt_core_ts_t2p_top_275534____87e064a342(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275534____87e064a342"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275534____87e064a342, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275534____87e064a342:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275534____87e064a342 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_8bbb157562b1.fn_t2p_rt_core_ts_stringNormalize_182551____401e078ecc(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_stringNormalize_182551____401e078ecc, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_stringNormalize_182551____401e078ecc), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "normalize", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275829____e6b87d2b96 = False
def fn_t2p_rt_core_ts_t2p_top_275829____e6b87d2b96(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275829____e6b87d2b96"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275829____e6b87d2b96, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275829____e6b87d2b96:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275829____e6b87d2b96 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "toLocaleUpperCase", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c = False
def fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c(state, local_t2p_l2499_5ceae92f47_0, local_t2p_l2500_fc8fcd43c5_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c"
    if not _by_value:
        local_t2p_l2499_5ceae92f47_0 = local_t2p_l2499_5ceae92f47_0._value if not local_t2p_l2499_5ceae92f47_0._state else local_t2p_l2499_5ceae92f47_0.get()
        local_t2p_l2500_fc8fcd43c5_1 = local_t2p_l2500_fc8fcd43c5_1._value if not local_t2p_l2500_fc8fcd43c5_1._state else local_t2p_l2500_fc8fcd43c5_1.get()
    global _linked_fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c = True
    try:
        value_3 = local_t2p_l2500_fc8fcd43c5_1
        value_4 = local_t2p_l2499_5ceae92f47_0
        value_5 = _Vector([], 0)
        local_t2p_l2501_fd99b11bf2_5 = _Cell(value_5)
        value_7 = local_t2p_l2501_fd99b11bf2_5
        value_8 = value_7
        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_3, value_4, value_8, True)
        local_t2p_l2502_fdcfea9e7c_9 = value_9
        value_11 = local_t2p_l2502_fdcfea9e7c_9
        value_12 = value_11.tag
        value_13 = value_12 != 7
        if value_13:
            value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Result of the Symbol.iterator method is not an object", True)
            return value_14
        else:
            pass
        value_15 = local_t2p_l2502_fdcfea9e7c_9
        value_16 = local_t2p_l2502_fdcfea9e7c_9
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "next", True)
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10342____cedd8b1230(value_15, value_17, value_18, False)
        local_t2p_l2503_c261f21df5_19 = _Cell(value_19)
        value_21 = local_t2p_l2503_c261f21df5_19
        value_22 = value_21
        local_t2p_l2504_d6031db121_22 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_25 = local_t2p_l2504_d6031db121_22
        value_26 = value_25
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(26, (value_26,))
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_24, value_27, True)
        value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_28, True)
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7 = False
def fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, local_t2p_l2511_967afc32c6_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7"
    if not _by_value:
        local_t2p_l2511_967afc32c6_0 = local_t2p_l2511_967afc32c6_0._value if not local_t2p_l2511_967afc32c6_0._state else local_t2p_l2511_967afc32c6_0.get()
    global _linked_fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7 = True
    try:
        value_2 = local_t2p_l2511_967afc32c6_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        if value_4:
            value_5 = local_t2p_l2511_967afc32c6_0
            if value_5.tag != 7:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
            value_9 = _storage._copy_f170232bf178d6(value_8, False)
            local_t2p_l2512_7a89aa214d_9 = value_9
            value_11 = local_t2p_l2512_7a89aa214d_9
            value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
            value_13 = value_12 == 26
            value_14 = value_13
            if value_13:
                value_15 = local_t2p_l2512_7a89aa214d_9
                if value_15.tag != 26:
                    raise PortableFault(1, None)
                value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
                value_19 = not (value_18)
                value_14 = value_19
            if value_14:
                value_20 = local_t2p_l2512_7a89aa214d_9
                if value_20.tag != 26:
                    raise PortableFault(1, None)
                value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
                local_t2p_l2513_fb6ed2aafc_21 = value_21
                value_23 = None
                try:
                    value_25 = local_t2p_l2513_fb6ed2aafc_21
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25._value if not value_25._state else value_25.get()
                    value_24 = value_26
                except PortableFault as value_27:
                    value_23 = value_27
                    value_24 = None
                if value_23 is not None:
                    raise value_23
                value_24._cell(3).value = True
                value_28 = local_t2p_l2513_fb6ed2aafc_21
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "return", True)
                local_t2p_l2514_d404c8bb22_31 = value_31
                value_33 = local_t2p_l2514_d404c8bb22_31
                value_34 = value_33.tag
                value_35 = value_34 == 0
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l2514_d404c8bb22_31
                    value_38 = value_37.tag
                    value_39 = value_38 == 1
                    value_36 = value_39
                if value_36:
                    return None
                else:
                    pass
                value_40 = local_t2p_l2514_d404c8bb22_31
                value_41 = local_t2p_l2513_fb6ed2aafc_21
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                value_44 = _Vector([], 0)
                local_t2p_l2515_c880718888_44 = _Cell(value_44)
                value_46 = local_t2p_l2515_c880718888_44
                value_47 = value_46
                value_48 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_40, value_43, value_47, True)
                local_t2p_l2516_1a41a36510_48 = value_48
                value_50 = local_t2p_l2516_1a41a36510_48
                value_51 = value_50.tag
                value_52 = value_51 != 7
                if value_52:
                    value_53 = local_t2p_l2516_1a41a36510_48
                    value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb(state, value_53, True)
                    value_55 = value_54 + " is not an object"
                    value_56 = "Iterator result " + value_55
                    value_57 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_56, True)
                else:
                    pass
            else:
                pass
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424 = False
def fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424(state, local_t2p_l2695_12184df097_0, local_t2p_l2696_da3bdc5dc8_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424"
    if not _by_value:
        local_t2p_l2695_12184df097_0 = local_t2p_l2695_12184df097_0._value if not local_t2p_l2695_12184df097_0._state else local_t2p_l2695_12184df097_0.get()
        local_t2p_l2696_da3bdc5dc8_1 = local_t2p_l2696_da3bdc5dc8_1._value if not local_t2p_l2696_da3bdc5dc8_1._state else local_t2p_l2696_da3bdc5dc8_1.get()
    global _linked_fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424 = True
    try:
        value_3 = local_t2p_l2695_12184df097_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = local_t2p_l2695_12184df097_0
            return value_6
        else:
            pass
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_newEntries_303749____42251fbd17(state)
        local_t2p_l2697_70b55e7beb_7 = value_7
        value_9 = None
        try:
            value_11 = local_t2p_l2695_12184df097_0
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
        value_15 = local_t2p_l2697_70b55e7beb_7
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, (value_16,))
        if value_9 is not None:
            raise value_9
        value_10._cell(6).value = _storage._store_f170232bf178d6(value_10._cell(6).value, value_17)
        value_18 = local_t2p_l2695_12184df097_0
        value_19 = local_t2p_l2696_da3bdc5dc8_1
        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f(state, value_18, value_19, False, True)
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setForEach_312516____2ecc328a50 = False
def fn_t2p_rt_core_ts_setForEach_312516____2ecc328a50(state, local_t2p_l2739_4a749b00f8_0, local_t2p_l2740_876a097b68_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_setForEach_312516____2ecc328a50"
    if not _by_value:
        local_t2p_l2739_4a749b00f8_0 = local_t2p_l2739_4a749b00f8_0._value if not local_t2p_l2739_4a749b00f8_0._state else local_t2p_l2739_4a749b00f8_0.get()
        local_t2p_l2740_876a097b68_1 = local_t2p_l2740_876a097b68_1._value if not local_t2p_l2740_876a097b68_1._state else local_t2p_l2740_876a097b68_1.get()
    global _linked_fn_t2p_rt_core_ts_setForEach_312516____2ecc328a50, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_setForEach_312516____2ecc328a50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_setForEach_312516____2ecc328a50 = True
    try:
        value_3 = local_t2p_l2739_4a749b00f8_0
        value_4 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282(state, value_3, "forEach", True)
        local_t2p_l2741_3ccf936f28_4 = value_4
        value_6 = local_t2p_l2740_876a097b68_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l2742_38df97f94f_7 = value_7
        value_9 = local_t2p_l2742_38df97f94f_7
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_9, True)
        value_11 = local_t2p_l2740_876a097b68_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        local_t2p_l2743_d8c6c99868_12 = value_12
        local_t2p_l2744_9172d369a0_13 = 0.0
        while True:
            value_15 = local_t2p_l2744_9172d369a0_13
            value_16 = local_t2p_l2741_3ccf936f28_4
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_15 < value_22
            value_24 = value_23
            if not value_24:
                break
            try:
                value_25 = local_t2p_l2741_3ccf936f28_4
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = local_t2p_l2744_9172d369a0_13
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
                if value_32:
                    value_33 = local_t2p_l2742_38df97f94f_7
                    value_34 = local_t2p_l2743_d8c6c99868_12
                    value_35 = local_t2p_l2741_3ccf936f28_4
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = local_t2p_l2744_9172d369a0_13
                    value_40 = value_39
                    if math.isnan(value_40):
                        value_40 = 0
                    elif math.isinf(value_40):
                        value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                    else:
                        value_40 = int(value_40)
                    value_41 = int(value_40) & ((1 << 64) - 1)
                    if value_41 < 0 or value_41 >= len(value_38.cells):
                        raise PortableFault(1, None)
                    value_42 = value_38.cells[value_41]
                    value_42 = value_42._value if not value_42._state else value_42.get()
                    value_43 = _Cell(value_42)
                    value_44 = local_t2p_l2741_3ccf936f28_4
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = local_t2p_l2744_9172d369a0_13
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
                    value_52 = _Cell(value_51)
                    value_53 = local_t2p_l2739_4a749b00f8_0
                    value_54 = _Cell(value_53)
                    value_55 = _Vector([value_43, value_52, value_54], 3)
                    local_t2p_l2745_c3a590ed24_55 = _Cell(value_55)
                    value_57 = local_t2p_l2745_c3a590ed24_55
                    value_58 = value_57
                    value_59 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_33, value_34, value_58, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_60 = local_t2p_l2744_9172d369a0_13
                value_61 = value_60 + 1.0
                local_t2p_l2744_9172d369a0_13 = value_61
            except _Continue:
                continue
            except _Break:
                break
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_62
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f = False
def fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f(state, local_t2p_l2890_a92042bd63_0, local_t2p_l2891_dcab88f2e5_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f"
    if not _by_value:
        local_t2p_l2891_dcab88f2e5_1 = local_t2p_l2891_dcab88f2e5_1._value if not local_t2p_l2891_dcab88f2e5_1._state else local_t2p_l2891_dcab88f2e5_1.get()
    global _linked_fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f = True
    try:
        value_3 = local_t2p_l2891_dcab88f2e5_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_4, True)
        local_t2p_l2892_29ce2b5977_5 = value_5
        value_7 = local_t2p_l2891_dcab88f2e5_1
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 1.0, True)
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_8, True)
        local_t2p_l2893_68e7608564_9 = value_9
        value_11 = local_t2p_l2892_29ce2b5977_5
        value_12 = local_t2p_l2893_68e7608564_9
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984(state, value_11, value_12, True)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6 = False
def fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6(state, local_t2p_l2907_8fb35d0450_0, local_t2p_l2908_4886336e0d_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6"
    if not _by_value:
        local_t2p_l2908_4886336e0d_1 = local_t2p_l2908_4886336e0d_1._value if not local_t2p_l2908_4886336e0d_1._state else local_t2p_l2908_4886336e0d_1.get()
    global _linked_fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6 = True
    try:
        value_3 = local_t2p_l2908_4886336e0d_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_4, True)
        local_t2p_l2909_b7755bb608_5 = value_5
        value_7 = local_t2p_l2909_b7755bb608_5
        value_8 = value_7.tag
        value_9 = value_8 == 7
        if value_9:
            value_10 = local_t2p_l2909_b7755bb608_5
            if value_10.tag != 7:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_11, True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l2909_b7755bb608_5
        value_14 = value_13.tag
        value_15 = value_14 == 4
        if value_15:
            value_16 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
            value_16 = value_16._value if not value_16._state else value_16.get()
            value_17 = value_16
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_17,))
            return value_18
        else:
            pass
        value_19 = local_t2p_l2909_b7755bb608_5
        value_20 = value_19.tag
        value_21 = value_20 == 6
        if value_21:
            value_22 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558
            value_22 = value_22._value if not value_22._state else value_22.get()
            value_23 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_22, True)
            return value_23
        else:
            pass
        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: primitive prototype boxing for this value is not translated yet", True)
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_requirePropertyBase_35526_ee468a67d3 = False
def fn_t2p_rt_core_ts_requirePropertyBase_35526_ee468a67d3(state, local_t2p_l3102_e6b468c85a_0, local_t2p_l3103_a6426f0e42_1, local_t2p_l3104_9f7f2b62e2_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_requirePropertyBase_35526_ee468a67d3"
    if not _by_value:
        local_t2p_l3102_e6b468c85a_0 = local_t2p_l3102_e6b468c85a_0._value if not local_t2p_l3102_e6b468c85a_0._state else local_t2p_l3102_e6b468c85a_0.get()
        local_t2p_l3103_a6426f0e42_1 = local_t2p_l3103_a6426f0e42_1._value if not local_t2p_l3103_a6426f0e42_1._state else local_t2p_l3103_a6426f0e42_1.get()
        local_t2p_l3104_9f7f2b62e2_2 = local_t2p_l3104_9f7f2b62e2_2._value if not local_t2p_l3104_9f7f2b62e2_2._state else local_t2p_l3104_9f7f2b62e2_2.get()
    global _linked_fn_t2p_rt_core_ts_requirePropertyBase_35526_ee468a67d3, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_requirePropertyBase_35526_ee468a67d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_requirePropertyBase_35526_ee468a67d3 = True
    try:
        value_4 = local_t2p_l3102_e6b468c85a_0
        value_5 = value_4.tag
        value_6 = value_5 != 0
        value_7 = value_6
        if value_6:
            value_8 = local_t2p_l3102_e6b468c85a_0
            value_9 = value_8.tag
            value_10 = value_9 != 1
            value_7 = value_10
        if value_7:
            return None
        else:
            pass
        value_11 = local_t2p_l3102_e6b468c85a_0
        value_12 = local_t2p_l3103_a6426f0e42_1
        value_13 = local_t2p_l3104_9f7f2b62e2_2
        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42(state, value_11, value_12, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc = False
def fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, local_t2p_l3134_42be3cc762_0, local_t2p_l3135_f26e03e406_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc"
    if not _by_value:
        local_t2p_l3134_42be3cc762_0 = local_t2p_l3134_42be3cc762_0._value if not local_t2p_l3134_42be3cc762_0._state else local_t2p_l3134_42be3cc762_0.get()
        local_t2p_l3135_f26e03e406_1 = local_t2p_l3135_f26e03e406_1._value if not local_t2p_l3135_f26e03e406_1._state else local_t2p_l3135_f26e03e406_1.get()
    global _linked_fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc, unit_7b3fe7ddb961, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc = True
    try:
        value_3 = local_t2p_l3135_f26e03e406_1
        value_4 = value_3.tag
        value_5 = value_4 == 3
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l3134_42be3cc762_0
            value_8 = value_7.tag
            value_9 = value_8 == 7
            value_6 = value_9
        value_10 = value_6
        if value_6:
            value_11 = local_t2p_l3134_42be3cc762_0
            if value_11.tag != 7:
                raise PortableFault(1, None)
            value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
            value_15 = _storage._read_tag_f170232bf178d6(value_14, None)
            value_16 = value_15 == 33
            value_10 = value_16
        if value_10:
            value_17 = local_t2p_l3134_42be3cc762_0
            value_18 = local_t2p_l3135_f26e03e406_1
            if value_18.tag != 3:
                raise PortableFault(1, None)
            value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
            value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_17, value_19, True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l3134_42be3cc762_0
        value_22 = local_t2p_l3134_42be3cc762_0
        value_23 = local_t2p_l3135_f26e03e406_1
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_23, True)
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_21, value_24, True)
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsToPropertyKey_359832____9c81d3f476 = False
def fn_t2p_rt_core_ts_jsToPropertyKey_359832____9c81d3f476(state, local_t2p_l3148_6f6045b7e7_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsToPropertyKey_359832____9c81d3f476"
    if not _by_value:
        local_t2p_l3148_6f6045b7e7_0 = local_t2p_l3148_6f6045b7e7_0._value if not local_t2p_l3148_6f6045b7e7_0._state else local_t2p_l3148_6f6045b7e7_0.get()
    global _linked_fn_t2p_rt_core_ts_jsToPropertyKey_359832____9c81d3f476, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsToPropertyKey_359832____9c81d3f476:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsToPropertyKey_359832____9c81d3f476 = True
    try:
        value_2 = local_t2p_l3148_6f6045b7e7_0
        value_3 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_2, True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe = False
def fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe(state, local_t2p_l3150_e6c8b2b259_0, local_t2p_l3151_dfbaa1d4ad_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe"
    if not _by_value:
        local_t2p_l3151_dfbaa1d4ad_1 = local_t2p_l3151_dfbaa1d4ad_1._value if not local_t2p_l3151_dfbaa1d4ad_1._state else local_t2p_l3151_dfbaa1d4ad_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe = True
    try:
        value_3 = local_t2p_l3151_dfbaa1d4ad_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_4, True)
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_6,))
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac = False
def fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac(state, local_t2p_l3152_f7d00e373d_0, local_t2p_l3153_374439c096_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac"
    if not _by_value:
        local_t2p_l3153_374439c096_1 = local_t2p_l3153_374439c096_1._value if not local_t2p_l3153_374439c096_1._state else local_t2p_l3153_374439c096_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac = True
    try:
        value_3 = local_t2p_l3153_374439c096_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l3154_7cdae9ef5a_4 = value_4
        value_6 = local_t2p_l3153_374439c096_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 1.0, True)
        local_t2p_l3155_6f830824e2_7 = value_7
        value_9 = local_t2p_l3155_6f830824e2_7
        value_10 = value_9.tag
        value_11 = value_10 != 0
        if value_11:
            value_12 = local_t2p_l3155_6f830824e2_7
            value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_12, True)
        else:
            pass
        value_14 = local_t2p_l3154_7cdae9ef5a_4
        value_15 = value_14.tag
        value_16 = value_15 == 0
        value_17 = value_16
        if not value_16:
            value_18 = local_t2p_l3154_7cdae9ef5a_4
            value_19 = value_18.tag
            value_20 = value_19 == 1
            value_17 = value_20
        if value_17:
            value_21 = local_t2p_l3154_7cdae9ef5a_4
            value_22 = value_21.tag
            value_23 = value_22 == 1
            if value_23:
                value_24 = "object null"
            else:
                value_24 = "undefined"
            value_25 = value_24 + " is not iterable (cannot read property Symbol(Symbol.iterator))"
            value_26 = "" + value_25
            value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_26, True)
            raise _Return(value_27)
        else:
            pass
        value_28 = local_t2p_l3154_7cdae9ef5a_4
        value_29 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
        local_t2p_l3156_e573643a58_30 = value_30
        value_32 = local_t2p_l3156_e573643a58_30
        value_33 = value_32.tag
        value_34 = value_33 == 0
        value_35 = value_34
        if not value_34:
            value_36 = local_t2p_l3156_e573643a58_30
            value_37 = value_36.tag
            value_38 = value_37 == 1
            value_35 = value_38
        if value_35:
            value_39 = local_t2p_l3154_7cdae9ef5a_4
            value_40 = local_t2p_l3155_6f830824e2_7
            value_41 = local_t2p_l3153_374439c096_1
            value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_41, 2.0, True)
            value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayFromLike_361705____49222f9d8a(state, value_39, value_40, value_42, True)
            raise _Return(value_43)
        else:
            pass
        value_44 = local_t2p_l3156_e573643a58_30
        value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_44, True)
        value_46 = not (value_45)
        if value_46:
            value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "%Array%.from requires that the property of the first argument, items[Symbol.iterator], when exists, be a function", True)
            raise _Return(value_47)
        else:
            pass
        value_48 = local_t2p_l3154_7cdae9ef5a_4
        value_49 = local_t2p_l3156_e573643a58_30
        value_50 = fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c(state, value_48, value_49, True)
        local_t2p_l3157_c341b06b76_50 = value_50
        value_52 = _Vector([], 0)
        local_t2p_l3158_8691571d4f_52 = _Cell(value_52)
        value_54 = local_t2p_l3158_8691571d4f_52
        value_55 = value_54
        local_t2p_l3159_1899719eaf_55 = value_55
        local_t2p_l3160_2ef7bd4e38_56 = 0.0
        value_58 = None
        try:
            try:
                value_60 = local_t2p_l3157_c341b06b76_50
                value_61 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_60, 0.0, True)
                local_t2p_l3161_8ef69239fd_61 = value_61
                while True:
                    value_63 = local_t2p_l3161_8ef69239fd_61
                    value_64 = value_63 >= 0.0
                    value_65 = value_64
                    if not value_65:
                        break
                    try:
                        value_66 = local_t2p_l3157_c341b06b76_50
                        value_67 = local_t2p_l3161_8ef69239fd_61
                        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_66, value_67, True)
                        local_t2p_l3162_cce26b36bb_68 = value_68
                        value_70 = local_t2p_l3159_1899719eaf_55
                        if value_70 is None:
                            raise PortableFault(1, None)
                        value_71 = value_70._value if not value_70._state else value_70.get()
                        value_72 = local_t2p_l3155_6f830824e2_7
                        value_73 = value_72.tag
                        value_74 = value_73 == 0
                        if value_74:
                            value_76 = local_t2p_l3162_cce26b36bb_68
                            value_75 = value_76
                        else:
                            value_77 = local_t2p_l3155_6f830824e2_7
                            value_78 = local_t2p_l3153_374439c096_1
                            value_79 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_78, 2.0, True)
                            def value_80():
                                nonlocal local_t2p_l3153_374439c096_1, local_t2p_l3160_2ef7bd4e38_56, local_t2p_l3161_8ef69239fd_61
                                value_81 = local_t2p_l3162_cce26b36bb_68
                                value_82 = _Cell(value_81)
                                value_83 = local_t2p_l3160_2ef7bd4e38_56
                                value_84 = value_83
                                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_84,))
                                value_86 = _Cell(value_85)
                                value_87 = _Vector([value_82, value_86], 2)
                                local_t2p_l3163_557b80c921_87 = _Cell(value_87)
                                value_89 = local_t2p_l3163_557b80c921_87
                                value_90 = value_89
                                return value_90
                            value_91 = value_80()
                            value_92 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_77, value_79, value_91, True)
                            value_75 = value_92
                        value_93 = value_71.capacity
                        try:
                            value_71.cells.append(_Cell(value_75))
                            value_94 = len(value_71.cells)
                            value_71.capacity = value_93 if value_94 <= value_93 else max(value_94, max(1, value_93 * 2))
                            if value_71.capacity != value_93:
                                value_71.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                        value_95 = local_t2p_l3160_2ef7bd4e38_56
                        value_96 = value_95 + 1.0
                        local_t2p_l3160_2ef7bd4e38_56 = value_96
                        value_97 = local_t2p_l3157_c341b06b76_50
                        value_98 = local_t2p_l3161_8ef69239fd_61
                        value_99 = value_98 + 1.0
                        value_100 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_97, value_99, True)
                        local_t2p_l3161_8ef69239fd_61 = value_100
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
            except _Thrown as value_59:
                if value_59.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l3164_ac9d3cfd14_100 = _Cell(value_59.value)
                    value_102 = None
                    try:
                        try:
                            def value_104():
                                nonlocal local_t2p_l3153_374439c096_1, local_t2p_l3160_2ef7bd4e38_56
                                value_105 = local_t2p_l3157_c341b06b76_50
                                value_106 = fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_105, True)
                            value_104()
                        except _Thrown as value_103:
                            if value_103.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l3165_b1fa7984a6_106 = _Cell(value_103.value)
                            else:
                                raise
                    except BaseException as value_103:
                        value_102 = value_103
                    if not isinstance(value_102, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_102):
                                pass
                        except BaseException as value_103:
                            value_102 = value_103
                    if value_102 is not None:
                        raise value_102
                    value_108 = local_t2p_l3164_ac9d3cfd14_100._value if not local_t2p_l3164_ac9d3cfd14_100._state else local_t2p_l3164_ac9d3cfd14_100.get()
                    value_109 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_108, True)
                else:
                    raise
        except BaseException as value_59:
            value_58 = value_59
        if not isinstance(value_58, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_58):
                    pass
            except BaseException as value_59:
                value_58 = value_59
        if value_58 is not None:
            raise value_58
        value_110 = local_t2p_l3159_1899719eaf_55
        value_111 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_110, True)
        raise _Return(value_111)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSloppyReceiver_362789___a13304bf26 = False
def fn_t2p_rt_core_ts_jsSloppyReceiver_362789___a13304bf26(state, local_t2p_l3181_7b1289f2a0_0, local_t2p_l3182_aa5aa39658_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsSloppyReceiver_362789___a13304bf26"
    if not _by_value:
        local_t2p_l3181_7b1289f2a0_0 = local_t2p_l3181_7b1289f2a0_0._value if not local_t2p_l3181_7b1289f2a0_0._state else local_t2p_l3181_7b1289f2a0_0.get()
        local_t2p_l3182_aa5aa39658_1 = local_t2p_l3182_aa5aa39658_1._value if not local_t2p_l3182_aa5aa39658_1._state else local_t2p_l3182_aa5aa39658_1.get()
    global _linked_fn_t2p_rt_core_ts_jsSloppyReceiver_362789___a13304bf26, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsSloppyReceiver_362789___a13304bf26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsSloppyReceiver_362789___a13304bf26 = True
    try:
        value_3 = local_t2p_l3181_7b1289f2a0_0
        value_4 = value_3.tag
        value_5 = value_4 == 0
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l3181_7b1289f2a0_0
            value_8 = value_7.tag
            value_9 = value_8 == 1
            value_6 = value_9
        if value_6:
            value_10 = local_t2p_l3182_aa5aa39658_1
            return value_10
        else:
            pass
        value_11 = local_t2p_l3181_7b1289f2a0_0
        value_12 = value_11.tag
        value_13 = value_12 == 7
        if value_13:
            value_14 = local_t2p_l3181_7b1289f2a0_0
            return value_14
        else:
            pass
        value_15 = local_t2p_l3181_7b1289f2a0_0
        value_16 = value_15.tag
        value_17 = value_16 == 4
        if value_17:
            value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: a sloppy function called on a string needs its String exotic object", True)
            return value_18
        else:
            pass
        value_19 = local_t2p_l3181_7b1289f2a0_0
        value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_boxedPrimitive_363202____c8644fe4b1(state, value_19, True)
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049 = False
def fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049(state, local_t2p_l3195_833c4616c9_0, local_t2p_l3196_207b7dbd25_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049"
    if not _by_value:
        local_t2p_l3196_207b7dbd25_1 = local_t2p_l3196_207b7dbd25_1._value if not local_t2p_l3196_207b7dbd25_1._state else local_t2p_l3196_207b7dbd25_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049 = True
    try:
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = local_t2p_l3196_207b7dbd25_1
        value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d(state, value_3, value_4, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mathMax_381180____803eff434b = False
def fn_t2p_rt_core_ts_mathMax_381180____803eff434b(state, local_t2p_l3330_5e325d9e76_0, local_t2p_l3331_e95f03ea3f_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mathMax_381180____803eff434b"
    if not _by_value:
        local_t2p_l3331_e95f03ea3f_1 = local_t2p_l3331_e95f03ea3f_1._value if not local_t2p_l3331_e95f03ea3f_1._state else local_t2p_l3331_e95f03ea3f_1.get()
    global _linked_fn_t2p_rt_core_ts_mathMax_381180____803eff434b, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mathMax_381180____803eff434b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mathMax_381180____803eff434b = True
    try:
        value_3 = -(1.0)
        if 0.0 == 0.0:
            value_4 = float('nan') if value_3 == 0.0 or math.isnan(value_3) else math.copysign(float('inf'), value_3 * math.copysign(1.0, 0.0))
        else:
            value_4 = value_3 / 0.0
        local_t2p_l3332_52e6bf1c59_4 = value_4
        local_t2p_l3333_71fb1aca8e_5 = False
        local_t2p_l3334_6023e9d619_6 = 0.0
        while True:
            value_8 = local_t2p_l3334_6023e9d619_6
            value_9 = local_t2p_l3331_e95f03ea3f_1
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_8 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l3331_e95f03ea3f_1
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l3334_6023e9d619_6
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
                value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_21, True)
                local_t2p_l3335_fc2ee58157_22 = value_22
                value_24 = local_t2p_l3335_fc2ee58157_22
                value_25 = local_t2p_l3335_fc2ee58157_22
                value_26 = value_24 != value_25
                if value_26:
                    local_t2p_l3333_71fb1aca8e_5 = True
                else:
                    pass
                value_27 = local_t2p_l3335_fc2ee58157_22
                value_28 = local_t2p_l3332_52e6bf1c59_4
                value_29 = value_27 > value_28
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l3335_fc2ee58157_22
                    value_32 = value_31 == 0.0
                    value_33 = value_32
                    if value_32:
                        value_34 = local_t2p_l3332_52e6bf1c59_4
                        value_35 = value_34 == 0.0
                        value_33 = value_35
                    value_36 = value_33
                    if value_33:
                        value_37 = local_t2p_l3332_52e6bf1c59_4
                        if value_37 == 0.0:
                            value_38 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_37))
                        else:
                            value_38 = 1.0 / value_37
                        value_39 = value_38 < 0.0
                        value_36 = value_39
                    value_30 = value_36
                if value_30:
                    value_40 = local_t2p_l3335_fc2ee58157_22
                    local_t2p_l3332_52e6bf1c59_4 = value_40
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_41 = local_t2p_l3334_6023e9d619_6
                value_42 = value_41 + 1.0
                local_t2p_l3334_6023e9d619_6 = value_42
            except _Continue:
                continue
            except _Break:
                break
        value_43 = local_t2p_l3333_71fb1aca8e_5
        if value_43:
            if 0.0 == 0.0:
                value_45 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_45 = 0.0 / 0.0
            value_44 = value_45
        else:
            value_46 = local_t2p_l3332_52e6bf1c59_4
            value_44 = value_46
        value_47 = value_44
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_47,))
        return value_48
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_static_fn_78190____a0955eb08f = False
def fn_t2p_rt_core_ts_t2p_static_fn_78190____a0955eb08f(state, local_t2p_l3580_bc63e2169a_0, local_t2p_l3581_711811e5e0_1, local_t2p_l3582_87688dc10b_2, local_t2p_l3583_f4c84553e2_3, local_t2p_l3584_2ca8b0ef2b_4, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_78190____a0955eb08f"
    if not _by_value:
        local_t2p_l3580_bc63e2169a_0 = local_t2p_l3580_bc63e2169a_0._value if not local_t2p_l3580_bc63e2169a_0._state else local_t2p_l3580_bc63e2169a_0.get()
        local_t2p_l3583_f4c84553e2_3 = local_t2p_l3583_f4c84553e2_3._value if not local_t2p_l3583_f4c84553e2_3._state else local_t2p_l3583_f4c84553e2_3.get()
        local_t2p_l3584_2ca8b0ef2b_4 = local_t2p_l3584_2ca8b0ef2b_4._value if not local_t2p_l3584_2ca8b0ef2b_4._state else local_t2p_l3584_2ca8b0ef2b_4.get()
    global _linked_fn_t2p_rt_core_ts_t2p_static_fn_78190____a0955eb08f, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_static_fn_78190____a0955eb08f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_static_fn_78190____a0955eb08f = True
    try:
        value_6 = local_t2p_l3580_bc63e2169a_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = value_7.tag
        value_9 = value_8 == 0
        if value_9:
            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_10 = value_11
        else:
            value_12 = local_t2p_l3580_bc63e2169a_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = local_t2p_l3583_f4c84553e2_3
            value_15 = local_t2p_l3584_2ca8b0ef2b_4
            value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_13, value_14, value_15, True)
            value_10 = value_16
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_t2p_static_fn_82888____37a6af14f3(state, local_t2p_l3585_0b5c79c602_0, local_t2p_l3586_cedf7f0c83_1, local_t2p_l3587_3558b08da3_2, local_t2p_l3588_342bdf429a_3, local_t2p_l3589_705636df02_4, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_82888____37a6af14f3"
    if not _by_value:
        local_t2p_l3585_0b5c79c602_0 = local_t2p_l3585_0b5c79c602_0._value if not local_t2p_l3585_0b5c79c602_0._state else local_t2p_l3585_0b5c79c602_0.get()
        local_t2p_l3586_cedf7f0c83_1 = local_t2p_l3586_cedf7f0c83_1._value if not local_t2p_l3586_cedf7f0c83_1._state else local_t2p_l3586_cedf7f0c83_1.get()
        local_t2p_l3588_342bdf429a_3 = local_t2p_l3588_342bdf429a_3._value if not local_t2p_l3588_342bdf429a_3._state else local_t2p_l3588_342bdf429a_3.get()
        local_t2p_l3589_705636df02_4 = local_t2p_l3589_705636df02_4._value if not local_t2p_l3589_705636df02_4._state else local_t2p_l3589_705636df02_4.get()
    try:
        value_6 = local_t2p_l3585_0b5c79c602_0
        value_7 = local_t2p_l3586_cedf7f0c83_1
        value_8 = local_t2p_l3588_342bdf429a_3
        value_9 = local_t2p_l3589_705636df02_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_10 = value_6.invoke(value_7, value_8, value_9)
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_typeErrorClassCache_14614_b7f514f38c = False
def fn_t2p_rt_core_ts_typeErrorClassCache_14614_b7f514f38c(state):
    "Generated function: fn_t2p_rt_core_ts_typeErrorClassCache_14614_b7f514f38c"
    global _linked_fn_t2p_rt_core_ts_typeErrorClassCache_14614_b7f514f38c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_typeErrorClassCache_14614_b7f514f38c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_typeErrorClassCache_14614_b7f514f38c = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_a1ac8ac2f2 = False
def fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_a1ac8ac2f2(state):
    "Generated function: fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_a1ac8ac2f2"
    global _linked_fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_a1ac8ac2f2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_a1ac8ac2f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_a1ac8ac2f2 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_symbolPrototype_116343____a138d024ea = False
def fn_t2p_rt_core_ts_symbolPrototype_116343____a138d024ea(state):
    "Generated function: fn_t2p_rt_core_ts_symbolPrototype_116343____a138d024ea"
    global _linked_fn_t2p_rt_core_ts_symbolPrototype_116343____a138d024ea, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_symbolPrototype_116343____a138d024ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_symbolPrototype_116343____a138d024ea = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_1, True)
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_2, value_3, True)
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_271328_done___ini_24fae4d0dd = False
def fn_t2p_rt_core_ts_t2p_top_271328_done___ini_24fae4d0dd(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271328_done___ini_24fae4d0dd"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271328_done___ini_24fae4d0dd, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271328_done___ini_24fae4d0dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_271328_done___ini_24fae4d0dd = True
    try:
        value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_271328____15eb628768(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272569_done___ini_812ecb313c = False
def fn_t2p_rt_core_ts_t2p_top_272569_done___ini_812ecb313c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272569_done___ini_812ecb313c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272569_done___ini_812ecb313c, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272569_done___ini_812ecb313c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_272569_done___ini_812ecb313c = True
    try:
        value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_272569____02a571ea68(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273250_done___ini_54c80e0da5 = False
def fn_t2p_rt_core_ts_t2p_top_273250_done___ini_54c80e0da5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273250_done___ini_54c80e0da5"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273250_done___ini_54c80e0da5, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273250_done___ini_54c80e0da5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_273250_done___ini_54c80e0da5 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_273250____abdc915915(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274448_done___ini_7f3f46d877 = False
def fn_t2p_rt_core_ts_t2p_top_274448_done___ini_7f3f46d877(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274448_done___ini_7f3f46d877"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274448_done___ini_7f3f46d877, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274448_done___ini_7f3f46d877:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_274448_done___ini_7f3f46d877 = True
    try:
        value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_274448____ece81358bc(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274605_done___ini_0c6cf78f83 = False
def fn_t2p_rt_core_ts_t2p_top_274605_done___ini_0c6cf78f83(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274605_done___ini_0c6cf78f83"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274605_done___ini_0c6cf78f83, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274605_done___ini_0c6cf78f83:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_274605_done___ini_0c6cf78f83 = True
    try:
        value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_274605____edd5f19f34(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275214_done___ini_2042a2fe81 = False
def fn_t2p_rt_core_ts_t2p_top_275214_done___ini_2042a2fe81(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275214_done___ini_2042a2fe81"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275214_done___ini_2042a2fe81, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275214_done___ini_2042a2fe81:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_275214_done___ini_2042a2fe81 = True
    try:
        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_275214____048357f636(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_276336_done___ini_f8db097b2f = False
def fn_t2p_rt_core_ts_t2p_top_276336_done___ini_f8db097b2f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276336_done___ini_f8db097b2f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276336_done___ini_f8db097b2f, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276336_done___ini_f8db097b2f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_276336_done___ini_f8db097b2f = True
    try:
        value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_276336____6a22954c4d(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408793_done___ini_735e73061b = False
def fn_t2p_rt_core_ts_t2p_top_408793_done___ini_735e73061b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408793_done___ini_735e73061b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408793_done___ini_735e73061b, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408793_done___ini_735e73061b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_top_408793_done___ini_735e73061b = True
    try:
        value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_408793____bc48a79d5d(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
