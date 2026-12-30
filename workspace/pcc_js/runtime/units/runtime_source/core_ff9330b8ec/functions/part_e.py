# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b = False
def fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state):
    "Generated function: fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b"
    global _linked_fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

def fn_t2p_rt_core_ts_materializeGlobalProperty_320782e76d(state, local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_materializeGlobalProperty_320782e76d"
    if not _by_value:
        local_t2p_l208_22c452a454_0 = local_t2p_l208_22c452a454_0._value if not local_t2p_l208_22c452a454_0._state else local_t2p_l208_22c452a454_0.get()
        local_t2p_l209_724b6680cc_1 = local_t2p_l209_724b6680cc_1._value if not local_t2p_l209_724b6680cc_1._state else local_t2p_l209_724b6680cc_1.get()
    try:
        value_3 = local_t2p_l208_22c452a454_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
        value_6 = _storage._copy_f170232bf178d6(value_5, False)
        local_t2p_l210_0f00f135c2_6 = value_6
        value_8 = local_t2p_l209_724b6680cc_1
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[8].get() if value_9._addressed & (1 << 8) else value_9._fields[8])
        value_11 = value_10 != ""
        value_12 = value_11
        if value_11:
            value_13 = local_t2p_l210_0f00f135c2_6
            value_14 = _storage._read_tag_f170232bf178d6(value_13, None)
            value_15 = value_14 == 14
            value_12 = value_15
        if value_12:
            value_16 = local_t2p_l210_0f00f135c2_6
            if value_16.tag != 14:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            value_18 = local_t2p_l209_724b6680cc_1
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
            if value_17 is None:
                raise PortableFault(1, None)
            value_21 = value_17.invoke(value_20)
        else:
            pass
        value_22 = local_t2p_l209_724b6680cc_1
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[8].get() if value_23._addressed & (1 << 8) else value_23._fields[8])
        value_25 = value_24 != ""
        value_26 = value_25
        if value_25:
            value_27 = local_t2p_l210_0f00f135c2_6
            value_28 = _storage._read_tag_f170232bf178d6(value_27, None)
            value_29 = value_28 == 35
            value_26 = value_29
        if value_26:
            value_30 = local_t2p_l210_0f00f135c2_6
            if value_30.tag != 35:
                raise PortableFault(1, None)
            value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
            value_32 = local_t2p_l209_724b6680cc_1
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
            if value_31 is None:
                raise PortableFault(1, None)
            value_35 = value_31.invoke(value_34)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4 = False
def fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, local_t2p_l324_b4cf9a5979_0, local_t2p_l325_70cef00322_1, local_t2p_l326_c078a6d1d4_2, local_t2p_l327_e6eb69a503_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4"
    if not _by_value:
        local_t2p_l324_b4cf9a5979_0 = local_t2p_l324_b4cf9a5979_0._value if not local_t2p_l324_b4cf9a5979_0._state else local_t2p_l324_b4cf9a5979_0.get()
        local_t2p_l325_70cef00322_1 = local_t2p_l325_70cef00322_1._value if not local_t2p_l325_70cef00322_1._state else local_t2p_l325_70cef00322_1.get()
        local_t2p_l326_c078a6d1d4_2 = local_t2p_l326_c078a6d1d4_2._value if not local_t2p_l326_c078a6d1d4_2._state else local_t2p_l326_c078a6d1d4_2.get()
        local_t2p_l327_e6eb69a503_3 = local_t2p_l327_e6eb69a503_3._value if not local_t2p_l327_e6eb69a503_3._state else local_t2p_l327_e6eb69a503_3.get()
    global _linked_fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4 = True
    try:
        value_5 = local_t2p_l324_b4cf9a5979_0
        value_6 = value_5.tag
        value_7 = value_6 != 7
        if value_7:
            value_8 = local_t2p_l327_e6eb69a503_3
            value_9 = not (value_8)
            value_10 = value_9
            if value_9:
                value_11 = local_t2p_l324_b4cf9a5979_0
                value_12 = value_11.tag
                value_13 = value_12 != 0
                value_10 = value_13
            value_14 = value_10
            if value_10:
                value_15 = local_t2p_l324_b4cf9a5979_0
                value_16 = value_15.tag
                value_17 = value_16 != 1
                value_14 = value_17
            if value_14:
                return None
            else:
                pass
            value_18 = local_t2p_l324_b4cf9a5979_0
            value_19 = value_18.tag
            value_20 = value_19 == 0
            value_21 = value_20
            if not value_20:
                value_22 = local_t2p_l324_b4cf9a5979_0
                value_23 = value_22.tag
                value_24 = value_23 == 1
                value_21 = value_24
            if value_21:
                value_25 = local_t2p_l324_b4cf9a5979_0
                value_26 = local_t2p_l325_70cef00322_1
                value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42(state, value_25, value_26, False, True)
                return None
            else:
                pass
            value_28 = local_t2p_l324_b4cf9a5979_0
            value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_28, True)
            value_30 = "Cannot set properties of " + value_29
            value_31 = local_t2p_l325_70cef00322_1
            value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_31, True)
            value_33 = value_32 + "')"
            value_34 = " (setting '" + value_33
            value_35 = value_30 + value_34
            value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_35, True)
            return None
        else:
            pass
        value_37 = local_t2p_l324_b4cf9a5979_0
        if value_37.tag != 7:
            raise PortableFault(1, None)
        value_38 = (value_37._payload[0] if type(value_37._payload) is tuple else value_37._payload[0].get())
        if value_38 is None:
            raise PortableFault(1, None)
        value_39 = value_38._value if not value_38._state else value_38.get()
        value_40 = (value_39._fields[6].get() if value_39._addressed & (1 << 6) else value_39._fields[6])
        value_41 = _storage._copy_f170232bf178d6(value_40, False)
        local_t2p_l328_670452ffce_41 = value_41
        value_43 = local_t2p_l328_670452ffce_41
        value_44 = _storage._read_tag_f170232bf178d6(value_43, None)
        value_45 = value_44 == 1
        if value_45:
            value_46 = local_t2p_l324_b4cf9a5979_0
            value_47 = local_t2p_l325_70cef00322_1
            value_48 = local_t2p_l326_c078a6d1d4_2
            value_49 = local_t2p_l324_b4cf9a5979_0
            value_50 = local_t2p_l327_e6eb69a503_3
            value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67(state, value_46, value_47, value_48, value_49, value_50, True)
            return None
        else:
            pass
        value_52 = local_t2p_l328_670452ffce_41
        value_53 = _storage._read_tag_f170232bf178d6(value_52, None)
        value_54 = value_53 == 36
        value_55 = value_54
        if value_54:
            value_56 = local_t2p_l325_70cef00322_1
            value_57 = value_56.tag
            value_58 = value_57 == 4
            value_55 = value_58
        if value_55:
            value_59 = local_t2p_l325_70cef00322_1
            if value_59.tag != 4:
                raise PortableFault(1, None)
            value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
            value_61 = "Failed to set a named property '" + value_60
            value_62 = value_61 + "' on 'WindowProperties': Named property setter is not supported."
            value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_62, True)
            return None
        else:
            pass
        value_64 = local_t2p_l328_670452ffce_41
        value_65 = _storage._read_tag_f170232bf178d6(value_64, None)
        value_66 = value_65 == 16
        if value_66:
            value_67 = local_t2p_l328_670452ffce_41
            if value_67.tag != 16:
                raise PortableFault(1, None)
            value_68 = (value_67._payload[1] if type(value_67._payload) is tuple else value_67._payload[1].get())
            value_69 = local_t2p_l325_70cef00322_1
            value_70 = local_t2p_l326_c078a6d1d4_2
            if value_68 is None:
                raise PortableFault(1, None)
            value_71 = value_68.invoke(value_69, value_70)
            return None
        else:
            pass
        value_72 = local_t2p_l328_670452ffce_41
        value_73 = _storage._read_tag_f170232bf178d6(value_72, None)
        value_74 = value_73 == 33
        if value_74:
            value_75 = local_t2p_l328_670452ffce_41
            if value_75.tag != 33:
                raise PortableFault(1, None)
            value_76 = (value_75._payload[0] if type(value_75._payload) is tuple else value_75._payload[0].get())
            value_77 = local_t2p_l325_70cef00322_1
            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_76, value_77, True)
            local_t2p_l329_66e44cccec_78 = value_78
            value_80 = local_t2p_l329_66e44cccec_78
            value_81 = -(2.0)
            value_82 = value_80 != value_81
            if value_82:
                value_83 = local_t2p_l328_670452ffce_41
                if value_83.tag != 33:
                    raise PortableFault(1, None)
                value_84 = (value_83._payload[0] if type(value_83._payload) is tuple else value_83._payload[0].get())
                value_85 = local_t2p_l329_66e44cccec_78
                value_86 = local_t2p_l326_c078a6d1d4_2
                value_87 = unit_73e301235121.fn_t2p_rt_core_ts_viewWrite_52866____4ba3c49e40(state, value_84, value_85, value_86, True)
                return None
            else:
                pass
        else:
            pass
        value_88 = local_t2p_l328_670452ffce_41
        value_89 = _storage._read_tag_f170232bf178d6(value_88, None)
        value_90 = value_89 == 30
        value_91 = value_90
        if value_90:
            value_92 = local_t2p_l325_70cef00322_1
            value_93 = value_92.tag
            value_94 = value_93 == 4
            value_91 = value_94
        if value_91:
            value_95 = local_t2p_l327_e6eb69a503_3
            value_96 = not (value_95)
            if value_96:
                return None
            else:
                pass
            value_97 = local_t2p_l328_670452ffce_41
            if value_97.tag != 30:
                raise PortableFault(1, None)
            value_98 = (value_97._payload[1] if type(value_97._payload) is tuple else value_97._payload[1].get())
            value_99 = local_t2p_l325_70cef00322_1
            if value_99.tag != 4:
                raise PortableFault(1, None)
            value_100 = (value_99._payload[0] if type(value_99._payload) is tuple else value_99._payload[0].get())
            value_101 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_98, value_100, True)
            value_102 = value_101 < 0.0
            if value_102:
                value_103 = local_t2p_l325_70cef00322_1
                value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_103, True)
                value_105 = value_104 + ", object is not extensible"
                value_106 = "Cannot add property " + value_105
                value_107 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_106, True)
            else:
                value_108 = local_t2p_l325_70cef00322_1
                value_109 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_108, True)
                value_110 = value_109 + "' of object '[object Module]'"
                value_111 = "Cannot assign to read only property '" + value_110
                value_112 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_111, True)
            return None
        else:
            pass
        value_113 = local_t2p_l328_670452ffce_41
        value_114 = _storage._read_tag_f170232bf178d6(value_113, None)
        value_115 = value_114 == 3
        value_116 = value_115
        if value_115:
            value_117 = local_t2p_l325_70cef00322_1
            value_118 = value_117.tag
            value_119 = value_118 == 4
            value_116 = value_119
        if value_116:
            value_120 = local_t2p_l325_70cef00322_1
            if value_120.tag != 4:
                raise PortableFault(1, None)
            value_121 = (value_120._payload[0] if type(value_120._payload) is tuple else value_120._payload[0].get())
            value_122 = value_121 == "length"
            if value_122:
                value_123 = local_t2p_l328_670452ffce_41
                if value_123.tag != 3:
                    raise PortableFault(1, None)
                value_124 = (value_123._payload[2] if type(value_123._payload) is tuple else value_123._payload[2].get())
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124._value if not value_124._state else value_124.get()
                value_126 = (value_125._fields[4].get() if value_125._addressed & (1 << 4) else value_125._fields[4])
                value_127 = not (value_126)
                if value_127:
                    value_128 = local_t2p_l327_e6eb69a503_3
                    if value_128:
                        value_129 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot assign to read only property 'length' of object '[object Array]'", True)
                    else:
                        pass
                    return None
                else:
                    pass
                value_130 = local_t2p_l324_b4cf9a5979_0
                value_131 = local_t2p_l326_c078a6d1d4_2
                value_132 = local_t2p_l327_e6eb69a503_3
                value_133 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArraySetLengthMode_5966_33432a0f78(state, value_130, value_131, value_132, True)
                return None
            else:
                pass
        else:
            pass
        value_134 = local_t2p_l324_b4cf9a5979_0
        if value_134.tag != 7:
            raise PortableFault(1, None)
        value_135 = (value_134._payload[0] if type(value_134._payload) is tuple else value_134._payload[0].get())
        local_t2p_l330_a7a556d2e6_135 = _Cell(value_135)
        value_137 = local_t2p_l328_670452ffce_41
        value_138 = _storage._read_tag_f170232bf178d6(value_137, None)
        value_139 = value_138 == 0
        local_t2p_l331_04a0b96ad3_139 = value_139
        while True:
            value_141 = True
            if not value_141:
                break
            try:
                value_142 = local_t2p_l330_a7a556d2e6_135._value if not local_t2p_l330_a7a556d2e6_135._state else local_t2p_l330_a7a556d2e6_135.get()
                if value_142 is None:
                    raise PortableFault(1, None)
                value_143 = value_142._value if not value_142._state else value_142.get()
                value_144 = (value_143._fields[6].get() if value_143._addressed & (1 << 6) else value_143._fields[6])
                value_145 = _storage._copy_f170232bf178d6(value_144, False)
                local_t2p_l332_2e8e5cea2c_145 = value_145
                value_147 = local_t2p_l332_2e8e5cea2c_145
                value_148 = _storage._read_tag_f170232bf178d6(value_147, None)
                value_149 = value_148 != 0
                if value_149:
                    local_t2p_l331_04a0b96ad3_139 = False
                else:
                    pass
                value_150 = local_t2p_l332_2e8e5cea2c_145
                value_151 = _storage._read_tag_f170232bf178d6(value_150, None)
                value_152 = value_151 == 1
                if value_152:
                    value_153 = local_t2p_l330_a7a556d2e6_135._value if not local_t2p_l330_a7a556d2e6_135._state else local_t2p_l330_a7a556d2e6_135.get()
                    value_154 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_153, True)
                    value_155 = local_t2p_l325_70cef00322_1
                    value_156 = local_t2p_l326_c078a6d1d4_2
                    value_157 = local_t2p_l324_b4cf9a5979_0
                    value_158 = local_t2p_l327_e6eb69a503_3
                    value_159 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67(state, value_154, value_155, value_156, value_157, value_158, True)
                    return None
                else:
                    pass
                value_160 = local_t2p_l332_2e8e5cea2c_145
                value_161 = _storage._read_tag_f170232bf178d6(value_160, None)
                value_162 = value_161 == 33
                value_163 = value_162
                if value_162:
                    value_164 = local_t2p_l330_a7a556d2e6_135._value if not local_t2p_l330_a7a556d2e6_135._state else local_t2p_l330_a7a556d2e6_135.get()
                    value_165 = local_t2p_l324_b4cf9a5979_0
                    if value_165.tag != 7:
                        raise PortableFault(1, None)
                    value_166 = (value_165._payload[0] if type(value_165._payload) is tuple else value_165._payload[0].get())
                    value_167 = _reference_identity(value_164) != _reference_identity(value_166)
                    value_163 = value_167
                value_168 = value_163
                if value_163:
                    value_169 = local_t2p_l332_2e8e5cea2c_145
                    if value_169.tag != 33:
                        raise PortableFault(1, None)
                    value_170 = (value_169._payload[0] if type(value_169._payload) is tuple else value_169._payload[0].get())
                    value_171 = local_t2p_l325_70cef00322_1
                    value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_170, value_171, True)
                    value_173 = -(2.0)
                    value_174 = value_172 != value_173
                    value_168 = value_174
                if value_168:
                    value_175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: assigning through an inherited byte view element is not translated yet", True)
                    return None
                else:
                    pass
                value_176 = local_t2p_l332_2e8e5cea2c_145
                value_177 = _storage._read_tag_f170232bf178d6(value_176, None)
                value_178 = value_177 == 3
                value_179 = value_178
                if value_178:
                    value_180 = local_t2p_l325_70cef00322_1
                    value_181 = value_180.tag
                    value_182 = value_181 == 4
                    value_179 = value_182
                if value_179:
                    value_183 = local_t2p_l325_70cef00322_1
                    if value_183.tag != 4:
                        raise PortableFault(1, None)
                    value_184 = (value_183._payload[0] if type(value_183._payload) is tuple else value_183._payload[0].get())
                    value_185 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_184, True)
                    local_t2p_l333_c4a0bbdee7_185 = value_185
                    value_187 = local_t2p_l325_70cef00322_1
                    if value_187.tag != 4:
                        raise PortableFault(1, None)
                    value_188 = (value_187._payload[0] if type(value_187._payload) is tuple else value_187._payload[0].get())
                    value_189 = value_188 == "length"
                    value_190 = value_189
                    if not value_189:
                        value_191 = local_t2p_l333_c4a0bbdee7_185
                        value_192 = value_191 >= 0.0
                        value_193 = value_192
                        if value_192:
                            value_194 = local_t2p_l333_c4a0bbdee7_185
                            value_195 = local_t2p_l332_2e8e5cea2c_145
                            if value_195.tag != 3:
                                raise PortableFault(1, None)
                            value_196 = (value_195._payload[0] if type(value_195._payload) is tuple else value_195._payload[0].get())
                            if value_196 is None:
                                raise PortableFault(1, None)
                            value_197 = value_196._value if not value_196._state else value_196.get()
                            value_198 = len(value_197.cells)
                            value_199 = int(value_198) & ((1 << 64) - 1)
                            value_200 = float(value_199)
                            value_201 = value_194 < value_200
                            value_193 = value_201
                        value_202 = value_193
                        if value_193:
                            value_203 = local_t2p_l332_2e8e5cea2c_145
                            if value_203.tag != 3:
                                raise PortableFault(1, None)
                            value_204 = (value_203._payload[1] if type(value_203._payload) is tuple else value_203._payload[1].get())
                            if value_204 is None:
                                raise PortableFault(1, None)
                            value_205 = value_204._value if not value_204._state else value_204.get()
                            value_206 = local_t2p_l333_c4a0bbdee7_185
                            value_207 = value_206
                            if math.isnan(value_207):
                                value_207 = 0
                            elif math.isinf(value_207):
                                value_207 = ((1 << 64) - 1) if value_207 > 0 else 0
                            else:
                                value_207 = int(value_207)
                            value_208 = int(value_207) & ((1 << 64) - 1)
                            if value_208 < 0 or value_208 >= len(value_205.cells):
                                raise PortableFault(1, None)
                            value_209 = value_205.cells[value_208]
                            value_209 = value_209._value if not value_209._state else value_209.get()
                            value_202 = value_209
                        value_190 = value_202
                    if value_190:
                        value_210 = local_t2p_l325_70cef00322_1
                        if value_210.tag != 4:
                            raise PortableFault(1, None)
                        value_211 = (value_210._payload[0] if type(value_210._payload) is tuple else value_210._payload[0].get())
                        value_212 = value_211 == "length"
                        if value_212:
                            value_214 = local_t2p_l332_2e8e5cea2c_145
                            if value_214.tag != 3:
                                raise PortableFault(1, None)
                            value_215 = (value_214._payload[2] if type(value_214._payload) is tuple else value_214._payload[2].get())
                            if value_215 is None:
                                raise PortableFault(1, None)
                            value_216 = value_215._value if not value_215._state else value_215.get()
                            value_217 = (value_216._fields[4].get() if value_216._addressed & (1 << 4) else value_216._fields[4])
                            value_218 = not (value_217)
                            value_213 = value_218
                        else:
                            value_219 = local_t2p_l332_2e8e5cea2c_145
                            if value_219.tag != 3:
                                raise PortableFault(1, None)
                            value_220 = (value_219._payload[2] if type(value_219._payload) is tuple else value_219._payload[2].get())
                            if value_220 is None:
                                raise PortableFault(1, None)
                            value_221 = value_220._value if not value_220._state else value_220.get()
                            value_222 = (value_221._fields[2].get() if value_221._addressed & (1 << 2) else value_221._fields[2])
                            value_213 = value_222
                        local_t2p_l334_b526001ead_222 = value_213
                        value_224 = local_t2p_l334_b526001ead_222
                        if value_224:
                            value_225 = local_t2p_l327_e6eb69a503_3
                            if value_225:
                                def value_226():
                                    nonlocal local_t2p_l324_b4cf9a5979_0, local_t2p_l325_70cef00322_1, local_t2p_l326_c078a6d1d4_2, local_t2p_l327_e6eb69a503_3, local_t2p_l331_04a0b96ad3_139, local_t2p_l333_c4a0bbdee7_185, local_t2p_l334_b526001ead_222
                                    value_227 = local_t2p_l324_b4cf9a5979_0
                                    value_228 = local_t2p_l325_70cef00322_1
                                    value_229 = unit_de618a50001c.fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657(state, value_227, value_228, True)
                                value_226()
                            else:
                                pass
                            return None
                        else:
                            pass
                        value_230 = local_t2p_l330_a7a556d2e6_135._value if not local_t2p_l330_a7a556d2e6_135._state else local_t2p_l330_a7a556d2e6_135.get()
                        value_231 = local_t2p_l324_b4cf9a5979_0
                        if value_231.tag != 7:
                            raise PortableFault(1, None)
                        value_232 = (value_231._payload[0] if type(value_231._payload) is tuple else value_231._payload[0].get())
                        value_233 = _reference_identity(value_230) == _reference_identity(value_232)
                        value_234 = value_233
                        if value_233:
                            value_235 = local_t2p_l333_c4a0bbdee7_185
                            value_236 = value_235 >= 0.0
                            value_234 = value_236
                        if value_234:
                            value_237 = None
                            try:
                                value_239 = local_t2p_l332_2e8e5cea2c_145
                                if value_239.tag != 3:
                                    raise PortableFault(1, None)
                                value_240 = (value_239._payload[0] if type(value_239._payload) is tuple else value_239._payload[0].get())
                                if value_240 is None:
                                    raise PortableFault(1, None)
                                value_241 = value_240._value if not value_240._state else value_240.get()
                                value_238 = value_241
                            except PortableFault as value_242:
                                value_237 = value_242
                                value_238 = None
                            value_243 = local_t2p_l333_c4a0bbdee7_185
                            value_244 = value_243
                            if math.isnan(value_244):
                                value_244 = 0
                            elif math.isinf(value_244):
                                value_244 = ((1 << 64) - 1) if value_244 > 0 else 0
                            else:
                                value_244 = int(value_244)
                            value_245 = int(value_244) & ((1 << 64) - 1)
                            value_246 = local_t2p_l326_c078a6d1d4_2
                            if value_237 is not None:
                                raise value_237
                            if value_245 < 0 or value_245 >= len(value_238.cells):
                                raise PortableFault(1, None)
                            value_238.cells[value_245].value = value_246
                            return None
                        else:
                            pass
                        value_247 = local_t2p_l324_b4cf9a5979_0
                        if value_247.tag != 7:
                            raise PortableFault(1, None)
                        value_248 = (value_247._payload[0] if type(value_247._payload) is tuple else value_247._payload[0].get())
                        if value_248 is None:
                            raise PortableFault(1, None)
                        value_249 = value_248._value if not value_248._state else value_248.get()
                        value_250 = (value_249._fields[9].get() if value_249._addressed & (1 << 9) else value_249._fields[9])
                        value_251 = not (value_250)
                        value_252 = value_251
                        if value_251:
                            value_253 = local_t2p_l330_a7a556d2e6_135._value if not local_t2p_l330_a7a556d2e6_135._state else local_t2p_l330_a7a556d2e6_135.get()
                            value_254 = local_t2p_l324_b4cf9a5979_0
                            if value_254.tag != 7:
                                raise PortableFault(1, None)
                            value_255 = (value_254._payload[0] if type(value_254._payload) is tuple else value_254._payload[0].get())
                            value_256 = _reference_identity(value_253) != _reference_identity(value_255)
                            value_252 = value_256
                        if value_252:
                            value_257 = local_t2p_l327_e6eb69a503_3
                            if value_257:
                                def value_258():
                                    nonlocal local_t2p_l324_b4cf9a5979_0, local_t2p_l325_70cef00322_1, local_t2p_l326_c078a6d1d4_2, local_t2p_l327_e6eb69a503_3, local_t2p_l331_04a0b96ad3_139, local_t2p_l333_c4a0bbdee7_185, local_t2p_l334_b526001ead_222
                                    value_259 = local_t2p_l325_70cef00322_1
                                    value_260 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_259, True)
                                    value_261 = value_260 + ", object is not extensible"
                                    value_262 = "Cannot add property " + value_261
                                    value_263 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_262, True)
                                value_258()
                            else:
                                pass
                            return None
                        else:
                            pass
                        value_264 = local_t2p_l328_670452ffce_41
                        value_265 = _storage._read_tag_f170232bf178d6(value_264, None)
                        value_266 = value_265 == 3
                        value_267 = value_266
                        if value_266:
                            value_268 = local_t2p_l333_c4a0bbdee7_185
                            value_269 = local_t2p_l328_670452ffce_41
                            if value_269.tag != 3:
                                raise PortableFault(1, None)
                            value_270 = (value_269._payload[2] if type(value_269._payload) is tuple else value_269._payload[2].get())
                            if value_270 is None:
                                raise PortableFault(1, None)
                            value_271 = value_270._value if not value_270._state else value_270.get()
                            value_272 = (value_271._fields[0].get() if value_271._addressed & (1 << 0) else value_271._fields[0])
                            value_273 = value_268 >= value_272
                            value_267 = value_273
                        value_274 = value_267
                        if value_267:
                            value_275 = local_t2p_l328_670452ffce_41
                            if value_275.tag != 3:
                                raise PortableFault(1, None)
                            value_276 = (value_275._payload[2] if type(value_275._payload) is tuple else value_275._payload[2].get())
                            if value_276 is None:
                                raise PortableFault(1, None)
                            value_277 = value_276._value if not value_276._state else value_276.get()
                            value_278 = (value_277._fields[4].get() if value_277._addressed & (1 << 4) else value_277._fields[4])
                            value_279 = not (value_278)
                            value_274 = value_279
                        if value_274:
                            value_280 = local_t2p_l327_e6eb69a503_3
                            if value_280:
                                def value_281():
                                    nonlocal local_t2p_l324_b4cf9a5979_0, local_t2p_l325_70cef00322_1, local_t2p_l326_c078a6d1d4_2, local_t2p_l327_e6eb69a503_3, local_t2p_l331_04a0b96ad3_139, local_t2p_l333_c4a0bbdee7_185, local_t2p_l334_b526001ead_222
                                    value_282 = local_t2p_l324_b4cf9a5979_0
                                    value_283 = "length"
                                    value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_283,))
                                    value_285 = unit_de618a50001c.fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657(state, value_282, value_284, True)
                                value_281()
                            else:
                                pass
                            return None
                        else:
                            pass
                        value_286 = local_t2p_l324_b4cf9a5979_0
                        if value_286.tag != 7:
                            raise PortableFault(1, None)
                        value_287 = (value_286._payload[0] if type(value_286._payload) is tuple else value_286._payload[0].get())
                        value_288 = local_t2p_l325_70cef00322_1
                        value_289 = local_t2p_l326_c078a6d1d4_2
                        value_290 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_287, value_288, value_289, True, True, True, True)
                        return None
                    else:
                        pass
                else:
                    pass
                value_291 = local_t2p_l330_a7a556d2e6_135._value if not local_t2p_l330_a7a556d2e6_135._state else local_t2p_l330_a7a556d2e6_135.get()
                value_292 = local_t2p_l325_70cef00322_1
                value_293 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_291, value_292, True)
                local_t2p_l335_a902c26e78_293 = value_293
                value_295 = local_t2p_l335_a902c26e78_293
                value_296 = value_295 >= 0.0
                if value_296:
                    value_297 = local_t2p_l330_a7a556d2e6_135._value if not local_t2p_l330_a7a556d2e6_135._state else local_t2p_l330_a7a556d2e6_135.get()
                    if value_297 is None:
                        raise PortableFault(1, None)
                    value_298 = value_297._value if not value_297._state else value_297.get()
                    value_299 = (value_298._fields[3].get() if value_298._addressed & (1 << 3) else value_298._fields[3])
                    if value_299 is None:
                        raise PortableFault(1, None)
                    value_300 = value_299._value if not value_299._state else value_299.get()
                    value_301 = local_t2p_l335_a902c26e78_293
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
                    value_304 = value_300.cells[value_303]
                    value_304 = value_304._value if not value_304._state else value_304.get()
                    local_t2p_l336_38fbb941ca_304 = value_304
                    value_306 = local_t2p_l336_38fbb941ca_304
                    if value_306 is None:
                        raise PortableFault(1, None)
                    value_307 = value_306._value if not value_306._state else value_306.get()
                    value_308 = (value_307._fields[4].get() if value_307._addressed & (1 << 4) else value_307._fields[4])
                    if value_308:
                        value_309 = local_t2p_l330_a7a556d2e6_135._value if not local_t2p_l330_a7a556d2e6_135._state else local_t2p_l330_a7a556d2e6_135.get()
                        value_310 = local_t2p_l336_38fbb941ca_304
                        value_311 = fn_t2p_rt_core_ts_materializeGlobalProperty_320782e76d(state, value_309, value_310, True)
                        value_312 = local_t2p_l336_38fbb941ca_304
                        if value_312 is None:
                            raise PortableFault(1, None)
                        value_313 = value_312._value if not value_312._state else value_312.get()
                        value_314 = (value_313._fields[8].get() if value_313._addressed & (1 << 8) else value_313._fields[8])
                        value_315 = value_314 != ""
                        if value_315:
                            value_316 = local_t2p_l336_38fbb941ca_304
                            if value_316 is None:
                                raise PortableFault(1, None)
                            value_317 = value_316._value if not value_316._state else value_316.get()
                            value_318 = (value_317._fields[8].get() if value_317._addressed & (1 << 8) else value_317._fields[8])
                            value_319 = value_318 + " needs its original builtin setter protocol"
                            value_320 = "t2p: " + value_319
                            value_321 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_320, True)
                            return None
                        else:
                            pass
                        value_322 = local_t2p_l336_38fbb941ca_304
                        if value_322 is None:
                            raise PortableFault(1, None)
                        value_323 = value_322._value if not value_322._state else value_322.get()
                        value_324 = (value_323._fields[3].get() if value_323._addressed & (1 << 3) else value_323._fields[3])
                        value_325 = value_324.tag
                        value_326 = value_325 == 0
                        if value_326:
                            value_327 = local_t2p_l327_e6eb69a503_3
                            value_328 = not (value_327)
                            if value_328:
                                def value_329():
                                    nonlocal local_t2p_l324_b4cf9a5979_0, local_t2p_l325_70cef00322_1, local_t2p_l326_c078a6d1d4_2, local_t2p_l327_e6eb69a503_3, local_t2p_l331_04a0b96ad3_139, local_t2p_l335_a902c26e78_293
                                    raise _Return(None)
                                value_329()
                            else:
                                pass
                            value_330 = local_t2p_l328_670452ffce_41
                            value_331 = _storage._read_tag_f170232bf178d6(value_330, None)
                            value_332 = value_331 == 3
                            if value_332:
                                def value_333():
                                    nonlocal local_t2p_l324_b4cf9a5979_0, local_t2p_l325_70cef00322_1, local_t2p_l326_c078a6d1d4_2, local_t2p_l327_e6eb69a503_3, local_t2p_l331_04a0b96ad3_139, local_t2p_l335_a902c26e78_293
                                    value_334 = local_t2p_l325_70cef00322_1
                                    value_335 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_334, True)
                                    value_336 = value_335 + " of [object Array] which has only a getter"
                                    value_337 = "Cannot set property " + value_336
                                    value_338 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_337, True)
                                    raise _Return(None)
                                value_333()
                            else:
                                pass
                            value_339 = local_t2p_l328_670452ffce_41
                            value_340 = _storage._read_tag_f170232bf178d6(value_339, None)
                            value_341 = value_340 == 31
                            if value_341:
                                def value_342():
                                    nonlocal local_t2p_l324_b4cf9a5979_0, local_t2p_l325_70cef00322_1, local_t2p_l326_c078a6d1d4_2, local_t2p_l327_e6eb69a503_3, local_t2p_l331_04a0b96ad3_139, local_t2p_l335_a902c26e78_293
                                    value_343 = local_t2p_l325_70cef00322_1
                                    value_344 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_343, True)
                                    value_345 = value_344 + " of #<Object> which has only a getter"
                                    value_346 = "Cannot set property " + value_345
                                    value_347 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_346, True)
                                    raise _Return(None)
                                value_342()
                            else:
                                pass
                            value_348 = local_t2p_l328_670452ffce_41
                            value_349 = _storage._read_tag_f170232bf178d6(value_348, None)
                            value_350 = value_349 == 14
                            if value_350:
                                def value_351():
                                    nonlocal local_t2p_l324_b4cf9a5979_0, local_t2p_l325_70cef00322_1, local_t2p_l326_c078a6d1d4_2, local_t2p_l327_e6eb69a503_3, local_t2p_l331_04a0b96ad3_139, local_t2p_l335_a902c26e78_293
                                    value_352 = local_t2p_l325_70cef00322_1
                                    value_353 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_352, True)
                                    value_354 = value_353 + " of #<Object> which has only a getter"
                                    value_355 = "Cannot set property " + value_354
                                    value_356 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_355, True)
                                    raise _Return(None)
                                value_351()
                            else:
                                pass
                            value_357 = local_t2p_l325_70cef00322_1
                            value_358 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_357, True)
                            value_359 = "Cannot set property " + value_358
                            value_360 = local_t2p_l324_b4cf9a5979_0
                            value_361 = unit_51fda80c043a.fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382(state, value_360, True)
                            value_362 = value_361 + " which has only a getter"
                            value_363 = " of " + value_362
                            value_364 = value_359 + value_363
                            value_365 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_364, True)
                            return None
                        else:
                            pass
                        value_366 = local_t2p_l336_38fbb941ca_304
                        if value_366 is None:
                            raise PortableFault(1, None)
                        value_367 = value_366._value if not value_366._state else value_366.get()
                        value_368 = (value_367._fields[3].get() if value_367._addressed & (1 << 3) else value_367._fields[3])
                        value_369 = local_t2p_l324_b4cf9a5979_0
                        value_370 = local_t2p_l326_c078a6d1d4_2
                        value_371 = _Cell(value_370)
                        value_372 = _Vector([value_371], 1)
                        local_t2p_l337_e2a8cb9c5b_372 = _Cell(value_372)
                        value_374 = local_t2p_l337_e2a8cb9c5b_372
                        value_375 = value_374
                        value_376 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_368, value_369, value_375, True)
                        return None
                    else:
                        pass
                    value_377 = local_t2p_l336_38fbb941ca_304
                    if value_377 is None:
                        raise PortableFault(1, None)
                    value_378 = value_377._value if not value_377._state else value_377.get()
                    value_379 = (value_378._fields[6].get() if value_378._addressed & (1 << 6) else value_378._fields[6])
                    value_380 = not (value_379)
                    if value_380:
                        value_381 = local_t2p_l327_e6eb69a503_3
                        if value_381:
                            value_382 = local_t2p_l324_b4cf9a5979_0
                            value_383 = local_t2p_l325_70cef00322_1
                            value_384 = unit_de618a50001c.fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657(state, value_382, value_383, True)
                        else:
                            pass
                        return None
                    else:
                        pass
                    value_385 = local_t2p_l330_a7a556d2e6_135._value if not local_t2p_l330_a7a556d2e6_135._state else local_t2p_l330_a7a556d2e6_135.get()
                    value_386 = local_t2p_l324_b4cf9a5979_0
                    if value_386.tag != 7:
                        raise PortableFault(1, None)
                    value_387 = (value_386._payload[0] if type(value_386._payload) is tuple else value_386._payload[0].get())
                    value_388 = _reference_identity(value_385) == _reference_identity(value_387)
                    if value_388:
                        value_389 = local_t2p_l332_2e8e5cea2c_145
                        value_390 = _storage._read_tag_f170232bf178d6(value_389, None)
                        value_391 = value_390 == 31
                        value_392 = value_391
                        if value_391:
                            value_393 = local_t2p_l325_70cef00322_1
                            value_394 = value_393.tag
                            value_395 = value_394 == 4
                            value_392 = value_395
                        if value_392:
                            value_396 = local_t2p_l330_a7a556d2e6_135._value if not local_t2p_l330_a7a556d2e6_135._state else local_t2p_l330_a7a556d2e6_135.get()
                            value_397 = local_t2p_l325_70cef00322_1
                            if value_397.tag != 4:
                                raise PortableFault(1, None)
                            value_398 = (value_397._payload[0] if type(value_397._payload) is tuple else value_397._payload[0].get())
                            value_399 = local_t2p_l326_c078a6d1d4_2
                            value_400 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_writeArgumentAlias_31640__e82919f517(state, value_396, value_398, value_399, True)
                        else:
                            pass
                        value_401 = None
                        try:
                            value_403 = local_t2p_l330_a7a556d2e6_135._value if not local_t2p_l330_a7a556d2e6_135._state else local_t2p_l330_a7a556d2e6_135.get()
                            if value_403 is None:
                                raise PortableFault(1, None)
                            value_404 = value_403._value if not value_403._state else value_403.get()
                            value_405 = (value_404._fields[3].get() if value_404._addressed & (1 << 3) else value_404._fields[3])
                            if value_405 is None:
                                raise PortableFault(1, None)
                            value_406 = value_405._value if not value_405._state else value_405.get()
                            value_402 = value_406
                        except PortableFault as value_407:
                            value_401 = value_407
                            value_402 = None
                        value_408 = local_t2p_l335_a902c26e78_293
                        value_409 = value_408
                        if math.isnan(value_409):
                            value_409 = 0
                        elif math.isinf(value_409):
                            value_409 = ((1 << 64) - 1) if value_409 > 0 else 0
                        else:
                            value_409 = int(value_409)
                        value_410 = int(value_409) & ((1 << 64) - 1)
                        value_411 = local_t2p_l325_70cef00322_1
                        value_412 = local_t2p_l326_c078a6d1d4_2
                        value_413 = local_t2p_l336_38fbb941ca_304
                        if value_413 is None:
                            raise PortableFault(1, None)
                        value_414 = value_413._value if not value_413._state else value_413.get()
                        value_415 = (value_414._fields[2].get() if value_414._addressed & (1 << 2) else value_414._fields[2])
                        value_416 = local_t2p_l336_38fbb941ca_304
                        if value_416 is None:
                            raise PortableFault(1, None)
                        value_417 = value_416._value if not value_416._state else value_416.get()
                        value_418 = (value_417._fields[3].get() if value_417._addressed & (1 << 3) else value_417._fields[3])
                        value_419 = local_t2p_l336_38fbb941ca_304
                        if value_419 is None:
                            raise PortableFault(1, None)
                        value_420 = value_419._value if not value_419._state else value_419.get()
                        value_421 = (value_420._fields[5].get() if value_420._addressed & (1 << 5) else value_420._fields[5])
                        value_422 = local_t2p_l336_38fbb941ca_304
                        if value_422 is None:
                            raise PortableFault(1, None)
                        value_423 = value_422._value if not value_422._state else value_422.get()
                        value_424 = (value_423._fields[7].get() if value_423._addressed & (1 << 7) else value_423._fields[7])
                        value_425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_411, value_412, value_415, value_418, False, value_421, True, value_424, "")
                        local_t2p_l338_73e917c1d2_425 = _Cell(value_425)
                        value_427 = local_t2p_l338_73e917c1d2_425
                        value_428 = value_427
                        if value_401 is not None:
                            raise value_401
                        if value_410 < 0 or value_410 >= len(value_402.cells):
                            raise PortableFault(1, None)
                        value_402.cells[value_410].value = value_428
                        return None
                    else:
                        pass
                    value_429 = local_t2p_l324_b4cf9a5979_0
                    if value_429.tag != 7:
                        raise PortableFault(1, None)
                    value_430 = (value_429._payload[0] if type(value_429._payload) is tuple else value_429._payload[0].get())
                    if value_430 is None:
                        raise PortableFault(1, None)
                    value_431 = value_430._value if not value_430._state else value_430.get()
                    value_432 = (value_431._fields[9].get() if value_431._addressed & (1 << 9) else value_431._fields[9])
                    value_433 = not (value_432)
                    if value_433:
                        value_434 = local_t2p_l327_e6eb69a503_3
                        if value_434:
                            value_435 = local_t2p_l325_70cef00322_1
                            value_436 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_435, True)
                            value_437 = value_436 + ", object is not extensible"
                            value_438 = "Cannot add property " + value_437
                            value_439 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_438, True)
                        else:
                            pass
                        return None
                    else:
                        pass
                    value_440 = local_t2p_l328_670452ffce_41
                    value_441 = _storage._read_tag_f170232bf178d6(value_440, None)
                    value_442 = value_441 == 3
                    value_443 = value_442
                    if value_442:
                        value_444 = local_t2p_l325_70cef00322_1
                        value_445 = value_444.tag
                        value_446 = value_445 == 4
                        value_443 = value_446
                    value_447 = value_443
                    if value_443:
                        value_448 = local_t2p_l325_70cef00322_1
                        if value_448.tag != 4:
                            raise PortableFault(1, None)
                        value_449 = (value_448._payload[0] if type(value_448._payload) is tuple else value_448._payload[0].get())
                        value_450 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_449, True)
                        value_451 = local_t2p_l328_670452ffce_41
                        if value_451.tag != 3:
                            raise PortableFault(1, None)
                        value_452 = (value_451._payload[2] if type(value_451._payload) is tuple else value_451._payload[2].get())
                        if value_452 is None:
                            raise PortableFault(1, None)
                        value_453 = value_452._value if not value_452._state else value_452.get()
                        value_454 = (value_453._fields[0].get() if value_453._addressed & (1 << 0) else value_453._fields[0])
                        value_455 = value_450 >= value_454
                        value_447 = value_455
                    value_456 = value_447
                    if value_447:
                        value_457 = local_t2p_l328_670452ffce_41
                        if value_457.tag != 3:
                            raise PortableFault(1, None)
                        value_458 = (value_457._payload[2] if type(value_457._payload) is tuple else value_457._payload[2].get())
                        if value_458 is None:
                            raise PortableFault(1, None)
                        value_459 = value_458._value if not value_458._state else value_458.get()
                        value_460 = (value_459._fields[4].get() if value_459._addressed & (1 << 4) else value_459._fields[4])
                        value_461 = not (value_460)
                        value_456 = value_461
                    if value_456:
                        value_462 = local_t2p_l327_e6eb69a503_3
                        if value_462:
                            value_463 = local_t2p_l324_b4cf9a5979_0
                            value_464 = "length"
                            value_465 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_464,))
                            value_466 = unit_de618a50001c.fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657(state, value_463, value_465, True)
                        else:
                            pass
                        return None
                    else:
                        pass
                    value_467 = local_t2p_l324_b4cf9a5979_0
                    if value_467.tag != 7:
                        raise PortableFault(1, None)
                    value_468 = (value_467._payload[0] if type(value_467._payload) is tuple else value_467._payload[0].get())
                    value_469 = local_t2p_l325_70cef00322_1
                    value_470 = local_t2p_l326_c078a6d1d4_2
                    value_471 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_468, value_469, value_470, True, True, True, True)
                    return None
                else:
                    pass
                value_472 = local_t2p_l330_a7a556d2e6_135._value if not local_t2p_l330_a7a556d2e6_135._state else local_t2p_l330_a7a556d2e6_135.get()
                value_473 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_472, True)
                local_t2p_l339_697156627f_473 = value_473
                value_475 = local_t2p_l339_697156627f_473
                value_476 = value_475.tag
                value_477 = value_476 != 7
                if value_477:
                    value_478 = local_t2p_l324_b4cf9a5979_0
                    if value_478.tag != 7:
                        raise PortableFault(1, None)
                    value_479 = (value_478._payload[0] if type(value_478._payload) is tuple else value_478._payload[0].get())
                    if value_479 is None:
                        raise PortableFault(1, None)
                    value_480 = value_479._value if not value_479._state else value_479.get()
                    value_481 = (value_480._fields[9].get() if value_480._addressed & (1 << 9) else value_480._fields[9])
                    value_482 = not (value_481)
                    if value_482:
                        value_483 = local_t2p_l327_e6eb69a503_3
                        if value_483:
                            value_484 = local_t2p_l325_70cef00322_1
                            value_485 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_484, True)
                            value_486 = value_485 + ", object is not extensible"
                            value_487 = "Cannot add property " + value_486
                            value_488 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_487, True)
                        else:
                            pass
                        return None
                    else:
                        pass
                    value_489 = local_t2p_l328_670452ffce_41
                    value_490 = _storage._read_tag_f170232bf178d6(value_489, None)
                    value_491 = value_490 == 3
                    value_492 = value_491
                    if value_491:
                        value_493 = local_t2p_l325_70cef00322_1
                        value_494 = value_493.tag
                        value_495 = value_494 == 4
                        value_492 = value_495
                    value_496 = value_492
                    if value_492:
                        value_497 = local_t2p_l325_70cef00322_1
                        if value_497.tag != 4:
                            raise PortableFault(1, None)
                        value_498 = (value_497._payload[0] if type(value_497._payload) is tuple else value_497._payload[0].get())
                        value_499 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_498, True)
                        value_500 = local_t2p_l328_670452ffce_41
                        if value_500.tag != 3:
                            raise PortableFault(1, None)
                        value_501 = (value_500._payload[2] if type(value_500._payload) is tuple else value_500._payload[2].get())
                        if value_501 is None:
                            raise PortableFault(1, None)
                        value_502 = value_501._value if not value_501._state else value_501.get()
                        value_503 = (value_502._fields[0].get() if value_502._addressed & (1 << 0) else value_502._fields[0])
                        value_504 = value_499 >= value_503
                        value_496 = value_504
                    value_505 = value_496
                    if value_496:
                        value_506 = local_t2p_l328_670452ffce_41
                        if value_506.tag != 3:
                            raise PortableFault(1, None)
                        value_507 = (value_506._payload[2] if type(value_506._payload) is tuple else value_506._payload[2].get())
                        if value_507 is None:
                            raise PortableFault(1, None)
                        value_508 = value_507._value if not value_507._state else value_507.get()
                        value_509 = (value_508._fields[4].get() if value_508._addressed & (1 << 4) else value_508._fields[4])
                        value_510 = not (value_509)
                        value_505 = value_510
                    if value_505:
                        value_511 = local_t2p_l327_e6eb69a503_3
                        if value_511:
                            value_512 = local_t2p_l324_b4cf9a5979_0
                            value_513 = "length"
                            value_514 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_513,))
                            value_515 = unit_de618a50001c.fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657(state, value_512, value_514, True)
                        else:
                            pass
                        return None
                    else:
                        pass
                    value_516 = local_t2p_l331_04a0b96ad3_139
                    if value_516:
                        value_517 = local_t2p_l324_b4cf9a5979_0
                        if value_517.tag != 7:
                            raise PortableFault(1, None)
                        value_518 = (value_517._payload[0] if type(value_517._payload) is tuple else value_517._payload[0].get())
                        value_519 = local_t2p_l325_70cef00322_1
                        value_520 = local_t2p_l326_c078a6d1d4_2
                        value_521 = unit_73e301235121.fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39(state, value_518, value_519, value_520, True, True)
                    else:
                        value_522 = local_t2p_l324_b4cf9a5979_0
                        if value_522.tag != 7:
                            raise PortableFault(1, None)
                        value_523 = (value_522._payload[0] if type(value_522._payload) is tuple else value_522._payload[0].get())
                        value_524 = local_t2p_l325_70cef00322_1
                        value_525 = local_t2p_l326_c078a6d1d4_2
                        value_526 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_523, value_524, value_525, True, True, True, True)
                    return None
                else:
                    pass
                value_527 = local_t2p_l339_697156627f_473
                if value_527.tag != 7:
                    raise PortableFault(1, None)
                value_528 = (value_527._payload[0] if type(value_527._payload) is tuple else value_527._payload[0].get())
                local_t2p_l330_a7a556d2e6_135._value = value_528
                local_t2p_l330_a7a556d2e6_135._state = 0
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

def fn_t2p_rt_core_ts_jsTypedElementSize_53290__0194a8fb65(state, local_t2p_l362_879b73cb89_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsTypedElementSize_53290__0194a8fb65"
    if not _by_value:
        local_t2p_l362_879b73cb89_0 = local_t2p_l362_879b73cb89_0._value if not local_t2p_l362_879b73cb89_0._state else local_t2p_l362_879b73cb89_0.get()
    try:
        value_2 = local_t2p_l362_879b73cb89_0
        value_3 = value_2 == 0.0
        if value_3:
            value_4 = 1.0
        else:
            value_5 = local_t2p_l362_879b73cb89_0
            value_6 = value_5 == 3.0
            if value_6:
                value_7 = 8.0
            else:
                value_7 = 4.0
            value_4 = value_7
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSourceAsyncFunction_732_d343dd0900 = False
def fn_t2p_rt_core_ts_jsSourceAsyncFunction_732_d343dd0900(state, local_t2p_l554_0f472eb6b2_0, local_t2p_l555_dfdcbc3755_1, local_t2p_l556_15b400df29_2, local_t2p_l557_e2803761bd_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsSourceAsyncFunction_732_d343dd0900"
    if not _by_value:
        local_t2p_l554_0f472eb6b2_0 = local_t2p_l554_0f472eb6b2_0._value if not local_t2p_l554_0f472eb6b2_0._state else local_t2p_l554_0f472eb6b2_0.get()
        local_t2p_l555_dfdcbc3755_1 = local_t2p_l555_dfdcbc3755_1._value if not local_t2p_l555_dfdcbc3755_1._state else local_t2p_l555_dfdcbc3755_1.get()
        local_t2p_l556_15b400df29_2 = local_t2p_l556_15b400df29_2._value if not local_t2p_l556_15b400df29_2._state else local_t2p_l556_15b400df29_2.get()
        local_t2p_l557_e2803761bd_3 = local_t2p_l557_e2803761bd_3._value if not local_t2p_l557_e2803761bd_3._state else local_t2p_l557_e2803761bd_3.get()
    global _linked_fn_t2p_rt_core_ts_jsSourceAsyncFunction_732_d343dd0900, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsSourceAsyncFunction_732_d343dd0900:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsSourceAsyncFunction_732_d343dd0900 = True
    try:
        value_5 = local_t2p_l554_0f472eb6b2_0
        value_6 = local_t2p_l555_dfdcbc3755_1
        value_7 = local_t2p_l556_15b400df29_2
        value_8 = local_t2p_l557_e2803761bd_3
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_de618a50001c.fn_t2p_rt_core_ts_t2p_static_fn_73404____3cc97d5fcb(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = value_11.clone() if value_11 is not None else None
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_t2p_static_fn_73404____3cc97d5fcb, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_t2p_static_fn_73404____3cc97d5fcb), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_5, value_6, value_7, False, True, value_14, True)
        local_t2p_l558_a50ee4c0e6_15 = value_15
        value_17 = local_t2p_l558_a50ee4c0e6_15
        value_18 = value_17.tag
        value_19 = value_18 == 7
        if value_19:
            value_20 = None
            try:
                value_22 = local_t2p_l558_a50ee4c0e6_15
                if value_22.tag != 7:
                    raise PortableFault(1, None)
                value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_21 = value_24
            except PortableFault as value_25:
                value_20 = value_25
                value_21 = None
            value_26 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_8f5497e958
            value_26 = value_26._value if not value_26._state else value_26.get()
            value_27 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_26, True)
            if value_20 is not None:
                raise value_20
            value_21._cell(0).value = value_27
        else:
            pass
        value_28 = local_t2p_l558_a50ee4c0e6_15
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsGetSuperKey_92179____c0c2a18c52 = False
def fn_t2p_rt_core_ts_jsGetSuperKey_92179____c0c2a18c52(state, local_t2p_l709_b1faa52625_0, local_t2p_l710_4392852b6a_1, local_t2p_l711_e6ca9a797e_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsGetSuperKey_92179____c0c2a18c52"
    if not _by_value:
        local_t2p_l709_b1faa52625_0 = local_t2p_l709_b1faa52625_0._value if not local_t2p_l709_b1faa52625_0._state else local_t2p_l709_b1faa52625_0.get()
        local_t2p_l710_4392852b6a_1 = local_t2p_l710_4392852b6a_1._value if not local_t2p_l710_4392852b6a_1._state else local_t2p_l710_4392852b6a_1.get()
        local_t2p_l711_e6ca9a797e_2 = local_t2p_l711_e6ca9a797e_2._value if not local_t2p_l711_e6ca9a797e_2._state else local_t2p_l711_e6ca9a797e_2.get()
    global _linked_fn_t2p_rt_core_ts_jsGetSuperKey_92179____c0c2a18c52, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsGetSuperKey_92179____c0c2a18c52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsGetSuperKey_92179____c0c2a18c52 = True
    try:
        value_4 = local_t2p_l709_b1faa52625_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing class home object for super", True)
            return value_7
        else:
            pass
        value_8 = local_t2p_l709_b1faa52625_0
        if value_8.tag != 7:
            raise PortableFault(1, None)
        value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_9, True)
        local_t2p_l712_bf83713cf2_10 = value_10
        value_12 = local_t2p_l710_4392852b6a_1
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_12, True)
        local_t2p_l713_5ca124dbfe_13 = value_13
        value_15 = local_t2p_l712_bf83713cf2_10
        value_16 = value_15.tag
        value_17 = value_16 == 1
        if value_17:
            value_18 = local_t2p_l712_bf83713cf2_10
            value_19 = local_t2p_l713_5ca124dbfe_13
            value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l712_bf83713cf2_10
        value_22 = local_t2p_l713_5ca124dbfe_13
        value_23 = local_t2p_l711_e6ca9a797e_2
        value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_21, value_22, value_23, True)
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445 = False
def fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445(state):
    "Generated function: fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445"
    global _linked_fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445 = True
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
            value_6 = value_5.invoke("TypeError")
            return value_6
        else:
            pass
        value_7 = state.global_t2p_rt_core_ts_typeErrorClassCache_14614_11f3d19486
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = value_7.tag
        value_9 = value_8 == 0
        if value_9:
            value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb(state, "TypeError", True)
            state.global_t2p_rt_core_ts_typeErrorClassCache_14614_11f3d19486.value = value_10
        else:
            pass
        value_11 = state.global_t2p_rt_core_ts_typeErrorClassCache_14614_11f3d19486
        value_11 = value_11._value if not value_11._state else value_11.get()
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_symbolValue_121784____b6f6c3c008 = False
def fn_t2p_rt_core_ts_symbolValue_121784____b6f6c3c008(state, local_t2p_l914_cc39e8f058_0, local_t2p_l915_8f4ac80bf9_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_symbolValue_121784____b6f6c3c008"
    if not _by_value:
        local_t2p_l914_cc39e8f058_0 = local_t2p_l914_cc39e8f058_0._value if not local_t2p_l914_cc39e8f058_0._state else local_t2p_l914_cc39e8f058_0.get()
        local_t2p_l915_8f4ac80bf9_1 = local_t2p_l915_8f4ac80bf9_1._value if not local_t2p_l915_8f4ac80bf9_1._state else local_t2p_l915_8f4ac80bf9_1.get()
    global _linked_fn_t2p_rt_core_ts_symbolValue_121784____b6f6c3c008, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_symbolValue_121784____b6f6c3c008:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_symbolValue_121784____b6f6c3c008 = True
    try:
        value_3 = local_t2p_l914_cc39e8f058_0
        value_4 = value_3.tag
        value_5 = value_4 == 6
        if value_5:
            value_6 = local_t2p_l914_cc39e8f058_0
            return value_6
        else:
            pass
        value_7 = local_t2p_l914_cc39e8f058_0
        value_8 = value_7.tag
        value_9 = value_8 == 7
        if value_9:
            value_10 = local_t2p_l914_cc39e8f058_0
            if value_10.tag != 7:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[6].get() if value_12._addressed & (1 << 6) else value_12._fields[6])
            value_14 = _storage._copy_f170232bf178d6(value_13, False)
            local_t2p_l916_39a91f0ae6_14 = value_14
            value_16 = local_t2p_l916_39a91f0ae6_14
            value_17 = _storage._read_tag_f170232bf178d6(value_16, None)
            value_18 = value_17 == 21
            value_19 = value_18
            if value_18:
                value_20 = local_t2p_l916_39a91f0ae6_14
                if value_20.tag != 21:
                    raise PortableFault(1, None)
                value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
                value_22 = value_21.tag
                value_23 = value_22 == 6
                value_19 = value_23
            if value_19:
                value_24 = local_t2p_l916_39a91f0ae6_14
                if value_24.tag != 21:
                    raise PortableFault(1, None)
                value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
                return value_25
            else:
                pass
        else:
            pass
        value_26 = local_t2p_l915_8f4ac80bf9_1
        value_27 = value_26 == "[Symbol.toPrimitive]"
        if value_27:
            value_28 = "Symbol.prototype [ @@toPrimitive ] requires that 'this' be a Symbol"
        else:
            value_29 = local_t2p_l915_8f4ac80bf9_1
            value_30 = value_29 + " requires that 'this' be a Symbol"
            value_31 = "Symbol.prototype." + value_30
            value_28 = value_31
        value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_28, True)
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsNameComputedCallable_12_cb41fdaa16 = False
def fn_t2p_rt_core_ts_jsNameComputedCallable_12_cb41fdaa16(state, local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l973_88efa1536a_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsNameComputedCallable_12_cb41fdaa16"
    if not _by_value:
        local_t2p_l971_7d5ffef7e2_0 = local_t2p_l971_7d5ffef7e2_0._value if not local_t2p_l971_7d5ffef7e2_0._state else local_t2p_l971_7d5ffef7e2_0.get()
        local_t2p_l972_aad8dd7193_1 = local_t2p_l972_aad8dd7193_1._value if not local_t2p_l972_aad8dd7193_1._state else local_t2p_l972_aad8dd7193_1.get()
        local_t2p_l973_88efa1536a_2 = local_t2p_l973_88efa1536a_2._value if not local_t2p_l973_88efa1536a_2._state else local_t2p_l973_88efa1536a_2.get()
    global _linked_fn_t2p_rt_core_ts_jsNameComputedCallable_12_cb41fdaa16, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNameComputedCallable_12_cb41fdaa16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNameComputedCallable_12_cb41fdaa16 = True
    try:
        value_4 = local_t2p_l972_aad8dd7193_1
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_4, True)
        local_t2p_l974_6c445a6902_5 = value_5
        value_7 = local_t2p_l972_aad8dd7193_1
        value_8 = value_7.tag
        value_9 = value_8 == 6
        if value_9:
            value_10 = local_t2p_l972_aad8dd7193_1
            if value_10.tag != 6:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
            if value_13:
                value_15 = local_t2p_l972_aad8dd7193_1
                if value_15.tag != 6:
                    raise PortableFault(1, None)
                value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                value_19 = "[" + value_18
                value_20 = value_19 + "]"
                value_14 = value_20
            else:
                value_14 = ""
            local_t2p_l974_6c445a6902_5 = value_14
        else:
            pass
        value_21 = local_t2p_l973_88efa1536a_2
        value_22 = value_21 == "get"
        value_23 = value_22
        if not value_22:
            value_24 = local_t2p_l973_88efa1536a_2
            value_25 = value_24 == "set"
            value_23 = value_25
        if value_23:
            value_26 = local_t2p_l973_88efa1536a_2
            value_27 = value_26 + " "
            value_28 = local_t2p_l974_6c445a6902_5
            value_29 = value_27 + value_28
            local_t2p_l974_6c445a6902_5 = value_29
        else:
            pass
        value_30 = local_t2p_l971_7d5ffef7e2_0
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[6].get() if value_31._addressed & (1 << 6) else value_31._fields[6])
        value_33 = _storage._copy_f170232bf178d6(value_32, False)
        local_t2p_l975_343ca477a0_33 = value_33
        value_35 = local_t2p_l975_343ca477a0_33
        value_36 = _storage._read_tag_f170232bf178d6(value_35, None)
        value_37 = value_36 == 5
        if value_37:
            value_38 = None
            try:
                value_40 = local_t2p_l971_7d5ffef7e2_0
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_39 = value_41
            except PortableFault as value_42:
                value_38 = value_42
                value_39 = None
            value_43 = local_t2p_l974_6c445a6902_5
            value_44 = value_43
            value_45 = local_t2p_l975_343ca477a0_33
            if value_45.tag != 5:
                raise PortableFault(1, None)
            value_46 = (value_45._payload[1] if type(value_45._payload) is tuple else value_45._payload[1].get())
            value_47 = value_46
            value_48 = local_t2p_l975_343ca477a0_33
            if value_48.tag != 5:
                raise PortableFault(1, None)
            value_49 = (value_48._payload[2] if type(value_48._payload) is tuple else value_48._payload[2].get())
            value_50 = value_49
            value_51 = local_t2p_l975_343ca477a0_33
            if value_51.tag != 5:
                raise PortableFault(1, None)
            value_52 = (value_51._payload[3] if type(value_51._payload) is tuple else value_51._payload[3].get())
            value_53 = value_52
            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, (value_44, value_47, value_50, value_53,))
            if value_38 is not None:
                raise value_38
            value_39._cell(6).value = _storage._store_f170232bf178d6(value_39._cell(6).value, value_54)
        else:
            value_55 = local_t2p_l975_343ca477a0_33
            value_56 = _storage._read_tag_f170232bf178d6(value_55, None)
            value_57 = value_56 == 4
            if value_57:
                value_58 = None
                try:
                    value_60 = local_t2p_l971_7d5ffef7e2_0
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_59 = value_61
                except PortableFault as value_62:
                    value_58 = value_62
                    value_59 = None
                value_63 = local_t2p_l974_6c445a6902_5
                value_64 = value_63
                value_65 = local_t2p_l975_343ca477a0_33
                if value_65.tag != 4:
                    raise PortableFault(1, None)
                value_66 = (value_65._payload[1] if type(value_65._payload) is tuple else value_65._payload[1].get())
                value_67 = value_66
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, (value_64, value_67,))
                if value_58 is not None:
                    raise value_58
                value_59._cell(6).value = _storage._store_f170232bf178d6(value_59._cell(6).value, value_68)
            else:
                value_69 = local_t2p_l975_343ca477a0_33
                value_70 = _storage._read_tag_f170232bf178d6(value_69, None)
                value_71 = value_70 == 7
                if value_71:
                    value_72 = None
                    try:
                        value_74 = local_t2p_l971_7d5ffef7e2_0
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74._value if not value_74._state else value_74.get()
                        value_73 = value_75
                    except PortableFault as value_76:
                        value_72 = value_76
                        value_73 = None
                    value_77 = local_t2p_l974_6c445a6902_5
                    value_78 = value_77
                    value_79 = local_t2p_l975_343ca477a0_33
                    if value_79.tag != 7:
                        raise PortableFault(1, None)
                    value_80 = (value_79._payload[1] if type(value_79._payload) is tuple else value_79._payload[1].get())
                    value_81 = value_80
                    value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(7, (value_78, value_81,))
                    if value_72 is not None:
                        raise value_72
                    value_73._cell(6).value = _storage._store_f170232bf178d6(value_73._cell(6).value, value_82)
                else:
                    pass
        value_83 = local_t2p_l971_7d5ffef7e2_0
        value_84 = local_t2p_l974_6c445a6902_5
        value_85 = value_84
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
        value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_83, "name", value_86, False, False, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_booleanValue_135510____990a6a93ee = False
def fn_t2p_rt_core_ts_booleanValue_135510____990a6a93ee(state, local_t2p_l1026_e9986fd524_0, local_t2p_l1027_13f322c0dc_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_booleanValue_135510____990a6a93ee"
    if not _by_value:
        local_t2p_l1026_e9986fd524_0 = local_t2p_l1026_e9986fd524_0._value if not local_t2p_l1026_e9986fd524_0._state else local_t2p_l1026_e9986fd524_0.get()
        local_t2p_l1027_13f322c0dc_1 = local_t2p_l1027_13f322c0dc_1._value if not local_t2p_l1027_13f322c0dc_1._state else local_t2p_l1027_13f322c0dc_1.get()
    global _linked_fn_t2p_rt_core_ts_booleanValue_135510____990a6a93ee, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_booleanValue_135510____990a6a93ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_booleanValue_135510____990a6a93ee = True
    try:
        value_3 = local_t2p_l1026_e9986fd524_0
        value_4 = value_3.tag
        value_5 = value_4 == 2
        if value_5:
            value_6 = local_t2p_l1026_e9986fd524_0
            return value_6
        else:
            pass
        value_7 = local_t2p_l1026_e9986fd524_0
        value_8 = value_7.tag
        value_9 = value_8 == 7
        if value_9:
            value_10 = local_t2p_l1026_e9986fd524_0
            if value_10.tag != 7:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[6].get() if value_12._addressed & (1 << 6) else value_12._fields[6])
            value_14 = _storage._copy_f170232bf178d6(value_13, False)
            local_t2p_l1028_479a90378c_14 = value_14
            value_16 = local_t2p_l1028_479a90378c_14
            value_17 = _storage._read_tag_f170232bf178d6(value_16, None)
            value_18 = value_17 == 21
            value_19 = value_18
            if value_18:
                value_20 = local_t2p_l1028_479a90378c_14
                if value_20.tag != 21:
                    raise PortableFault(1, None)
                value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
                value_22 = value_21.tag
                value_23 = value_22 == 2
                value_19 = value_23
            if value_19:
                value_24 = local_t2p_l1028_479a90378c_14
                if value_24.tag != 21:
                    raise PortableFault(1, None)
                value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
                return value_25
            else:
                pass
        else:
            pass
        value_26 = local_t2p_l1027_13f322c0dc_1
        value_27 = value_26 + " requires that 'this' be a Boolean"
        value_28 = "Boolean.prototype." + value_27
        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_28, True)
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943 = False
def fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943(state, local_t2p_l1116_2736728410_0, local_t2p_l1117_af23be2dfd_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943"
    if not _by_value:
        local_t2p_l1116_2736728410_0 = local_t2p_l1116_2736728410_0._value if not local_t2p_l1116_2736728410_0._state else local_t2p_l1116_2736728410_0.get()
        local_t2p_l1117_af23be2dfd_1 = local_t2p_l1117_af23be2dfd_1._value if not local_t2p_l1117_af23be2dfd_1._state else local_t2p_l1117_af23be2dfd_1.get()
    global _linked_fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943 = True
    try:
        value_3 = local_t2p_l1116_2736728410_0
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_thisBigIntValue_146102____8a037c7fe7(state, value_3, "BigInt.prototype.toString", True)
        local_t2p_l1118_aebb9bd0d5_4 = value_4
        value_6 = local_t2p_l1117_af23be2dfd_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l1119_a7f4635d43_7 = value_7
        local_t2p_l1120_c39107b961_8 = 10.0
        value_10 = local_t2p_l1119_a7f4635d43_7
        value_11 = value_10.tag
        value_12 = value_11 != 0
        if value_12:
            value_13 = local_t2p_l1119_a7f4635d43_7
            value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_13, True)
            local_t2p_l1121_bb05cbfa67_14 = value_14
            value_16 = local_t2p_l1121_bb05cbfa67_14
            value_17 = local_t2p_l1121_bb05cbfa67_14
            value_18 = value_16 != value_17
            if value_18:
                value_19 = 0.0
            else:
                value_20 = local_t2p_l1121_bb05cbfa67_14
                value_21 = local_t2p_l1121_bb05cbfa67_14
                if 1.0 == 0.0:
                    value_22 = float('nan')
                else:
                    try:
                        value_22 = math.fmod(value_21, 1.0)
                    except ValueError:
                        value_22 = float('nan')
                value_23 = value_20 - value_22
                value_19 = value_23
            local_t2p_l1120_c39107b961_8 = value_19
            value_24 = local_t2p_l1120_c39107b961_8
            value_25 = value_24 < 2.0
            value_26 = value_25
            if not value_25:
                value_27 = local_t2p_l1120_c39107b961_8
                value_28 = value_27 > 36.0
                value_26 = value_28
            if value_26:
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_29, "toString() radix argument must be between 2 and 36", True)
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_30, True)
                return value_31
            else:
                pass
        else:
            pass
        value_32 = local_t2p_l1120_c39107b961_8
        value_33 = value_32 == 10.0
        if value_33:
            value_34 = local_t2p_l1118_aebb9bd0d5_4
            value_35 = value_34
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
            return value_36
        else:
            pass
        value_37 = local_t2p_l1118_aebb9bd0d5_4
        value_38 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintMagnitude_139907____9031924e0b(state, value_37, True)
        local_t2p_l1122_b3c1f89f72_38 = _Cell(value_38)
        value_40 = _Vector([], 0)
        local_t2p_l1123_ac5b5e871f_40 = _Cell(value_40)
        value_42 = local_t2p_l1123_ac5b5e871f_40
        value_43 = value_42
        local_t2p_l1124_23445257a5_43 = value_43
        while True:
            value_45 = True
            if not value_45:
                break
            try:
                value_46 = _Vector([], 0)
                local_t2p_l1125_d5b13939e9_46 = _Cell(value_46)
                value_48 = local_t2p_l1125_d5b13939e9_46
                value_49 = value_48
                local_t2p_l1126_0bb08889cf_49 = value_49
                local_t2p_l1127_4f25995696_50 = 0.0
                local_t2p_l1128_a1f5f07b7e_51 = 0.0
                while True:
                    value_53 = local_t2p_l1128_a1f5f07b7e_51
                    value_54 = local_t2p_l1122_b3c1f89f72_38._value if not local_t2p_l1122_b3c1f89f72_38._state else local_t2p_l1122_b3c1f89f72_38.get()
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54._value if not value_54._state else value_54.get()
                    value_56 = len(value_55.cells)
                    value_57 = int(value_56) & ((1 << 64) - 1)
                    value_58 = float(value_57)
                    value_59 = value_53 < value_58
                    value_60 = value_59
                    if not value_60:
                        break
                    try:
                        value_61 = local_t2p_l1127_4f25995696_50
                        value_62 = value_61 * 10.0
                        value_63 = local_t2p_l1122_b3c1f89f72_38._value if not local_t2p_l1122_b3c1f89f72_38._state else local_t2p_l1122_b3c1f89f72_38.get()
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63._value if not value_63._state else value_63.get()
                        value_65 = local_t2p_l1128_a1f5f07b7e_51
                        value_66 = value_65
                        if math.isnan(value_66):
                            value_66 = 0
                        elif math.isinf(value_66):
                            value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                        else:
                            value_66 = int(value_66)
                        value_67 = int(value_66) & ((1 << 64) - 1)
                        if value_67 < 0 or value_67 >= len(value_64.cells):
                            raise PortableFault(1, None)
                        value_68 = value_64.cells[value_67]
                        value_68 = value_68._value if not value_68._state else value_68.get()
                        value_69 = value_62 + value_68
                        local_t2p_l1129_24b8944fa4_69 = value_69
                        value_71 = local_t2p_l1129_24b8944fa4_69
                        value_72 = local_t2p_l1129_24b8944fa4_69
                        value_73 = local_t2p_l1120_c39107b961_8
                        if value_73 == 0.0:
                            value_74 = float('nan')
                        else:
                            try:
                                value_74 = math.fmod(value_72, value_73)
                            except ValueError:
                                value_74 = float('nan')
                        value_75 = value_71 - value_74
                        value_76 = local_t2p_l1120_c39107b961_8
                        if value_76 == 0.0:
                            value_77 = float('nan') if value_75 == 0.0 or math.isnan(value_75) else math.copysign(float('inf'), value_75 * math.copysign(1.0, value_76))
                        else:
                            value_77 = value_75 / value_76
                        local_t2p_l1130_1245eab668_77 = value_77
                        value_79 = local_t2p_l1129_24b8944fa4_69
                        value_80 = local_t2p_l1120_c39107b961_8
                        if value_80 == 0.0:
                            value_81 = float('nan')
                        else:
                            try:
                                value_81 = math.fmod(value_79, value_80)
                            except ValueError:
                                value_81 = float('nan')
                        local_t2p_l1127_4f25995696_50 = value_81
                        value_82 = local_t2p_l1126_0bb08889cf_49
                        if value_82 is None:
                            raise PortableFault(1, None)
                        value_83 = value_82._value if not value_82._state else value_82.get()
                        value_84 = len(value_83.cells)
                        value_85 = int(value_84) & ((1 << 64) - 1)
                        value_86 = float(value_85)
                        value_87 = value_86 > 0.0
                        value_88 = value_87
                        if not value_87:
                            value_89 = local_t2p_l1130_1245eab668_77
                            value_90 = value_89 != 0.0
                            value_88 = value_90
                        if value_88:
                            value_91 = local_t2p_l1126_0bb08889cf_49
                            if value_91 is None:
                                raise PortableFault(1, None)
                            value_92 = value_91._value if not value_91._state else value_91.get()
                            value_93 = local_t2p_l1130_1245eab668_77
                            value_94 = value_92.capacity
                            try:
                                value_92.cells.append(_Cell(value_93))
                                value_95 = len(value_92.cells)
                                value_92.capacity = value_94 if value_95 <= value_94 else max(value_95, max(1, value_94 * 2))
                                if value_92.capacity != value_94:
                                    value_92.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_96 = local_t2p_l1128_a1f5f07b7e_51
                        value_97 = value_96 + 1.0
                        local_t2p_l1128_a1f5f07b7e_51 = value_97
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_98 = local_t2p_l1124_23445257a5_43
                if value_98 is None:
                    raise PortableFault(1, None)
                value_99 = value_98._value if not value_98._state else value_98.get()
                value_100 = local_t2p_l1127_4f25995696_50
                value_101 = value_100 < 10.0
                if value_101:
                    value_103 = local_t2p_l1127_4f25995696_50
                    value_104 = 48.0 + value_103
                    value_102 = value_104
                else:
                    value_105 = local_t2p_l1127_4f25995696_50
                    value_106 = 87.0 + value_105
                    value_102 = value_106
                value_107 = value_99.capacity
                try:
                    value_99.cells.append(_Cell(value_102))
                    value_108 = len(value_99.cells)
                    value_99.capacity = value_107 if value_108 <= value_107 else max(value_108, max(1, value_107 * 2))
                    if value_99.capacity != value_107:
                        value_99.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_109 = local_t2p_l1126_0bb08889cf_49
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109._value if not value_109._state else value_109.get()
                value_111 = len(value_110.cells)
                value_112 = int(value_111) & ((1 << 64) - 1)
                value_113 = float(value_112)
                value_114 = value_113 == 0.0
                if value_114:
                    raise _Break()
                else:
                    pass
                value_115 = local_t2p_l1126_0bb08889cf_49
                local_t2p_l1122_b3c1f89f72_38._value = value_115
                local_t2p_l1122_b3c1f89f72_38._state = 0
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
        value_116 = _Vector([], 0)
        local_t2p_l1131_ecf8788dfa_116 = _Cell(value_116)
        value_118 = local_t2p_l1131_ecf8788dfa_116
        value_119 = value_118
        local_t2p_l1132_4570ac54ee_119 = value_119
        value_121 = local_t2p_l1118_aebb9bd0d5_4
        value_122 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintNegative_140163____3fdd2c1d11(state, value_121, True)
        if value_122:
            value_123 = local_t2p_l1132_4570ac54ee_119
            if value_123 is None:
                raise PortableFault(1, None)
            value_124 = value_123._value if not value_123._state else value_123.get()
            value_125 = value_124.capacity
            try:
                value_124.cells.append(_Cell(45.0))
                value_126 = len(value_124.cells)
                value_124.capacity = value_125 if value_126 <= value_125 else max(value_126, max(1, value_125 * 2))
                if value_124.capacity != value_125:
                    value_124.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_127 = local_t2p_l1124_23445257a5_43
        if value_127 is None:
            raise PortableFault(1, None)
        value_128 = value_127._value if not value_127._state else value_127.get()
        value_129 = len(value_128.cells)
        value_130 = int(value_129) & ((1 << 64) - 1)
        value_131 = float(value_130)
        value_132 = value_131 - 1.0
        local_t2p_l1133_0ef4a9882e_132 = value_132
        while True:
            value_134 = local_t2p_l1133_0ef4a9882e_132
            value_135 = value_134 >= 0.0
            value_136 = value_135
            if not value_136:
                break
            try:
                value_137 = local_t2p_l1132_4570ac54ee_119
                if value_137 is None:
                    raise PortableFault(1, None)
                value_138 = value_137._value if not value_137._state else value_137.get()
                value_139 = local_t2p_l1124_23445257a5_43
                if value_139 is None:
                    raise PortableFault(1, None)
                value_140 = value_139._value if not value_139._state else value_139.get()
                value_141 = local_t2p_l1133_0ef4a9882e_132
                value_142 = value_141
                if math.isnan(value_142):
                    value_142 = 0
                elif math.isinf(value_142):
                    value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                else:
                    value_142 = int(value_142)
                value_143 = int(value_142) & ((1 << 64) - 1)
                if value_143 < 0 or value_143 >= len(value_140.cells):
                    raise PortableFault(1, None)
                value_144 = value_140.cells[value_143]
                value_144 = value_144._value if not value_144._state else value_144.get()
                value_145 = value_138.capacity
                try:
                    value_138.cells.append(_Cell(value_144))
                    value_146 = len(value_138.cells)
                    value_138.capacity = value_145 if value_146 <= value_145 else max(value_146, max(1, value_145 * 2))
                    if value_138.capacity != value_145:
                        value_138.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_147 = local_t2p_l1133_0ef4a9882e_132
                value_148 = value_147 - 1.0
                local_t2p_l1133_0ef4a9882e_132 = value_148
            except _Continue:
                continue
            except _Break:
                break
        value_149 = local_t2p_l1132_4570ac54ee_119
        if value_149 is None:
            raise PortableFault(1, None)
        value_150 = value_149._value if not value_149._state else value_149.get()
        value_151 = 0.0
        if math.isnan(value_151):
            value_151 = 0
        elif math.isinf(value_151):
            value_151 = ((1 << 64) - 1) if value_151 > 0 else 0
        else:
            value_151 = int(value_151)
        value_152 = int(value_151) & ((1 << 64) - 1)
        value_153 = local_t2p_l1132_4570ac54ee_119
        if value_153 is None:
            raise PortableFault(1, None)
        value_154 = value_153._value if not value_153._state else value_153.get()
        value_155 = len(value_154.cells)
        value_156 = int(value_155) & ((1 << 64) - 1)
        value_157 = float(value_156)
        value_158 = value_157
        if math.isnan(value_158):
            value_158 = 0
        elif math.isinf(value_158):
            value_158 = ((1 << 64) - 1) if value_158 > 0 else 0
        else:
            value_158 = int(value_158)
        value_159 = int(value_158) & ((1 << 64) - 1)
        if value_152 < 0 or value_159 < value_152 or value_159 > len(value_150.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_160 = bytearray()
        for value_161 in range(value_152, value_159):
            value_162 = value_150.cells[value_161]
            value_162 = value_162._value if not value_162._state else value_162.get()
            if not (0 <= value_162 <= 65535) or int(value_162) != value_162:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_163 = int(value_162)
            value_160.append(value_163 & 255)
            value_160.append(value_163 >> 8)
        try:
            value_164 = value_160.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_165 = value_164
        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
        return value_166
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_digits64_149884____3f83515717 = False
def fn_t2p_rt_core_ts_digits64_149884____3f83515717(state, local_t2p_l1152_98e9b8f484_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_digits64_149884____3f83515717"
    if not _by_value:
        local_t2p_l1152_98e9b8f484_0 = local_t2p_l1152_98e9b8f484_0._value if not local_t2p_l1152_98e9b8f484_0._state else local_t2p_l1152_98e9b8f484_0.get()
    global _linked_fn_t2p_rt_core_ts_digits64_149884____3f83515717, unit_524762336638
    if not _linked_fn_t2p_rt_core_ts_digits64_149884____3f83515717:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        _linked_fn_t2p_rt_core_ts_digits64_149884____3f83515717 = True
    try:
        value_2 = local_t2p_l1152_98e9b8f484_0
        value_3 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magBitLength_565_d055cdd1d2(state, value_2, True)
        local_t2p_l1153_6cd3bb7472_3 = value_3
        value_5 = local_t2p_l1153_6cd3bb7472_3
        value_6 = value_5 + 63.0
        value_7 = local_t2p_l1153_6cd3bb7472_3
        value_8 = value_7 + 63.0
        if 64.0 == 0.0:
            value_9 = float('nan')
        else:
            try:
                value_9 = math.fmod(value_8, 64.0)
            except ValueError:
                value_9 = float('nan')
        value_10 = value_6 - value_9
        if 64.0 == 0.0:
            value_11 = float('nan') if value_10 == 0.0 or math.isnan(value_10) else math.copysign(float('inf'), value_10 * math.copysign(1.0, 64.0))
        else:
            value_11 = value_10 / 64.0
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsExponentiate_157871____8149450e97 = False
def fn_t2p_rt_core_ts_jsExponentiate_157871____8149450e97(state, local_t2p_l1220_2a7be5cfb2_0, local_t2p_l1221_e72ebc42ad_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsExponentiate_157871____8149450e97"
    if not _by_value:
        local_t2p_l1220_2a7be5cfb2_0 = local_t2p_l1220_2a7be5cfb2_0._value if not local_t2p_l1220_2a7be5cfb2_0._state else local_t2p_l1220_2a7be5cfb2_0.get()
        local_t2p_l1221_e72ebc42ad_1 = local_t2p_l1221_e72ebc42ad_1._value if not local_t2p_l1221_e72ebc42ad_1._state else local_t2p_l1221_e72ebc42ad_1.get()
    global _linked_fn_t2p_rt_core_ts_jsExponentiate_157871____8149450e97, unit_51fda80c043a, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsExponentiate_157871____8149450e97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsExponentiate_157871____8149450e97 = True
    try:
        value_3 = local_t2p_l1220_2a7be5cfb2_0
        value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_3, True)
        local_t2p_l1222_94c6521933_4 = value_4
        value_6 = local_t2p_l1221_e72ebc42ad_1
        value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_6, True)
        local_t2p_l1223_4ef665522d_7 = value_7
        value_9 = local_t2p_l1222_94c6521933_4
        value_10 = value_9.tag
        value_11 = value_10 == 8
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l1223_4ef665522d_7
            value_14 = value_13.tag
            value_15 = value_14 == 8
            value_12 = value_15
        if value_12:
            value_16 = local_t2p_l1222_94c6521933_4
            value_17 = local_t2p_l1223_4ef665522d_7
            value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e(state, "Exp", value_16, value_17, True)
            return value_18
        else:
            pass
        value_19 = local_t2p_l1222_94c6521933_4
        value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_19, True)
        value_21 = local_t2p_l1223_4ef665522d_7
        value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_21, True)
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_power_385957____87d4206a12(state, value_20, value_22, True)
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398 = False
def fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398(state, local_t2p_l1351_23c3010850_0, local_t2p_l1352_e7558644dc_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398"
    if not _by_value:
        local_t2p_l1351_23c3010850_0 = local_t2p_l1351_23c3010850_0._value if not local_t2p_l1351_23c3010850_0._state else local_t2p_l1351_23c3010850_0.get()
        local_t2p_l1352_e7558644dc_1 = local_t2p_l1352_e7558644dc_1._value if not local_t2p_l1352_e7558644dc_1._state else local_t2p_l1352_e7558644dc_1.get()
    global _linked_fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398 = True
    try:
        value_3 = local_t2p_l1351_23c3010850_0
        value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_3, "endsWith", True)
        local_t2p_l1353_bd557e7b70_4 = value_4
        value_6 = local_t2p_l1352_e7558644dc_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736(state, value_7, "endsWith", True)
        value_9 = local_t2p_l1352_e7558644dc_1
        value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_argUnits_163799____4650281b43(state, value_9, 0.0, True)
        local_t2p_l1354_a2d2b0bb8e_10 = value_10
        value_12 = local_t2p_l1352_e7558644dc_1
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 1.0, True)
        local_t2p_l1355_cc238665f7_13 = value_13
        value_15 = local_t2p_l1355_cc238665f7_13
        value_16 = value_15.tag
        value_17 = value_16 == 0
        if value_17:
            value_19 = local_t2p_l1353_bd557e7b70_4
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = len(value_20.cells)
            value_22 = int(value_21) & ((1 << 64) - 1)
            value_23 = float(value_22)
            value_18 = value_23
        else:
            value_24 = local_t2p_l1355_cc238665f7_13
            value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_24, True)
            value_26 = local_t2p_l1353_bd557e7b70_4
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = len(value_27.cells)
            value_29 = int(value_28) & ((1 << 64) - 1)
            value_30 = float(value_29)
            value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, value_25, 0.0, value_30, True)
            value_18 = value_31
        local_t2p_l1356_f950d85c5f_31 = value_18
        value_33 = local_t2p_l1353_bd557e7b70_4
        value_34 = local_t2p_l1354_a2d2b0bb8e_10
        value_35 = local_t2p_l1356_f950d85c5f_31
        value_36 = local_t2p_l1354_a2d2b0bb8e_10
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36._value if not value_36._state else value_36.get()
        value_38 = len(value_37.cells)
        value_39 = int(value_38) & ((1 << 64) - 1)
        value_40 = float(value_39)
        value_41 = value_35 - value_40
        value_42 = unit_232313f05355.fn_t2p_rt_core_ts_unitsMatchAt_165497____b50737925f(state, value_33, value_34, value_41, True)
        value_43 = value_42
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, local_t2p_l1375_ec670c2adc_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d"
    if not _by_value:
        local_t2p_l1375_ec670c2adc_0 = local_t2p_l1375_ec670c2adc_0._value if not local_t2p_l1375_ec670c2adc_0._state else local_t2p_l1375_ec670c2adc_0.get()
    try:
        value_2 = local_t2p_l1375_ec670c2adc_0
        value_3 = value_2 == 32.0
        value_4 = value_3
        if not value_3:
            value_5 = local_t2p_l1375_ec670c2adc_0
            value_6 = value_5 >= 9.0
            value_7 = value_6
            if value_6:
                value_8 = local_t2p_l1375_ec670c2adc_0
                value_9 = value_8 <= 13.0
                value_7 = value_9
            value_4 = value_7
        value_10 = value_4
        if not value_4:
            value_11 = local_t2p_l1375_ec670c2adc_0
            value_12 = value_11 == 160.0
            value_10 = value_12
        value_13 = value_10
        if not value_10:
            value_14 = local_t2p_l1375_ec670c2adc_0
            value_15 = value_14 == 65279.0
            value_13 = value_15
        if value_13:
            return True
        else:
            pass
        value_16 = local_t2p_l1375_ec670c2adc_0
        value_17 = value_16 < 5760.0
        if value_17:
            return False
        else:
            pass
        value_18 = local_t2p_l1375_ec670c2adc_0
        value_19 = value_18 == 5760.0
        value_20 = value_19
        if not value_19:
            value_21 = local_t2p_l1375_ec670c2adc_0
            value_22 = value_21 >= 8192.0
            value_23 = value_22
            if value_22:
                value_24 = local_t2p_l1375_ec670c2adc_0
                value_25 = value_24 <= 8202.0
                value_23 = value_25
            value_20 = value_23
        value_26 = value_20
        if not value_20:
            value_27 = local_t2p_l1375_ec670c2adc_0
            value_28 = value_27 == 8232.0
            value_26 = value_28
        value_29 = value_26
        if not value_26:
            value_30 = local_t2p_l1375_ec670c2adc_0
            value_31 = value_30 == 8233.0
            value_29 = value_31
        value_32 = value_29
        if not value_29:
            value_33 = local_t2p_l1375_ec670c2adc_0
            value_34 = value_33 == 8239.0
            value_32 = value_34
        value_35 = value_32
        if not value_32:
            value_36 = local_t2p_l1375_ec670c2adc_0
            value_37 = value_36 == 8287.0
            value_35 = value_37
        value_38 = value_35
        if not value_35:
            value_39 = local_t2p_l1375_ec670c2adc_0
            value_40 = value_39 == 12288.0
            value_38 = value_40
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_padUnits_171757____6931cfff10 = False
def fn_t2p_rt_core_ts_padUnits_171757____6931cfff10(state, local_t2p_l1389_9c7da1fcaa_0, local_t2p_l1390_68d6b882e2_1, local_t2p_l1391_81777cf70c_2, local_t2p_l1392_2607ed0ebc_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_padUnits_171757____6931cfff10"
    if not _by_value:
        local_t2p_l1389_9c7da1fcaa_0 = local_t2p_l1389_9c7da1fcaa_0._value if not local_t2p_l1389_9c7da1fcaa_0._state else local_t2p_l1389_9c7da1fcaa_0.get()
        local_t2p_l1390_68d6b882e2_1 = local_t2p_l1390_68d6b882e2_1._value if not local_t2p_l1390_68d6b882e2_1._state else local_t2p_l1390_68d6b882e2_1.get()
        local_t2p_l1391_81777cf70c_2 = local_t2p_l1391_81777cf70c_2._value if not local_t2p_l1391_81777cf70c_2._state else local_t2p_l1391_81777cf70c_2.get()
        local_t2p_l1392_2607ed0ebc_3 = local_t2p_l1392_2607ed0ebc_3._value if not local_t2p_l1392_2607ed0ebc_3._state else local_t2p_l1392_2607ed0ebc_3.get()
    global _linked_fn_t2p_rt_core_ts_padUnits_171757____6931cfff10, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_padUnits_171757____6931cfff10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_padUnits_171757____6931cfff10 = True
    try:
        value_5 = local_t2p_l1389_9c7da1fcaa_0
        value_6 = local_t2p_l1391_81777cf70c_2
        value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_5, value_6, True)
        local_t2p_l1393_f40d76a80a_7 = value_7
        value_9 = local_t2p_l1393_f40d76a80a_7
        value_10 = value_9.encode('utf-16-le')
        def value_11(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_12 = value_11(value_10)
        local_t2p_l1394_5457be2611_12 = _Cell(value_12)
        value_14 = local_t2p_l1394_5457be2611_12
        value_15 = value_14
        local_t2p_l1395_1bd7a035ca_15 = value_15
        value_17 = local_t2p_l1390_68d6b882e2_1
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_18, True)
        local_t2p_l1396_0bf571c5f2_19 = value_19
        value_21 = local_t2p_l1396_0bf571c5f2_19
        value_22 = local_t2p_l1395_1bd7a035ca_15
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = len(value_23.cells)
        value_25 = int(value_24) & ((1 << 64) - 1)
        value_26 = float(value_25)
        value_27 = value_21 <= value_26
        if value_27:
            value_28 = local_t2p_l1393_f40d76a80a_7
            value_29 = value_28
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
            return value_30
        else:
            pass
        value_31 = local_t2p_l1390_68d6b882e2_1
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_31, 1.0, True)
        local_t2p_l1397_5bbd5d7212_32 = value_32
        value_34 = local_t2p_l1397_5bbd5d7212_32
        value_35 = value_34.tag
        value_36 = value_35 == 0
        if value_36:
            value_38 = _Cell(32.0)
            value_39 = _Vector([value_38], 1)
            local_t2p_l1398_3ea74f2555_39 = _Cell(value_39)
            value_41 = local_t2p_l1398_3ea74f2555_39
            value_42 = value_41
            value_37 = value_42
        else:
            value_43 = local_t2p_l1397_5bbd5d7212_32
            value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_43, True)
            value_45 = value_44.encode('utf-16-le')
            def value_46(raw):
                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
            value_47 = value_46(value_45)
            local_t2p_l1399_366d1f1bdd_47 = _Cell(value_47)
            value_49 = local_t2p_l1399_366d1f1bdd_47
            value_50 = value_49
            value_37 = value_50
        local_t2p_l1400_13202c67ed_50 = value_37
        value_52 = local_t2p_l1400_13202c67ed_50
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = len(value_53.cells)
        value_55 = int(value_54) & ((1 << 64) - 1)
        value_56 = float(value_55)
        value_57 = value_56 == 0.0
        if value_57:
            value_58 = local_t2p_l1393_f40d76a80a_7
            value_59 = value_58
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
            return value_60
        else:
            pass
        value_61 = local_t2p_l1396_0bf571c5f2_19
        value_62 = value_61 > 536870888.0
        if value_62:
            value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            value_64 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_63, "Invalid string length", True)
            value_65 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_64, True)
            return value_65
        else:
            pass
        value_66 = _Vector([], 0)
        local_t2p_l1401_297f19986d_66 = _Cell(value_66)
        value_68 = local_t2p_l1401_297f19986d_66
        value_69 = value_68
        local_t2p_l1402_bacab908d2_69 = value_69
        value_71 = local_t2p_l1396_0bf571c5f2_19
        value_72 = local_t2p_l1395_1bd7a035ca_15
        if value_72 is None:
            raise PortableFault(1, None)
        value_73 = value_72._value if not value_72._state else value_72.get()
        value_74 = len(value_73.cells)
        value_75 = int(value_74) & ((1 << 64) - 1)
        value_76 = float(value_75)
        value_77 = value_71 - value_76
        local_t2p_l1403_a9d081a42f_77 = value_77
        value_79 = local_t2p_l1392_2607ed0ebc_3
        value_80 = not (value_79)
        if value_80:
            local_t2p_l1404_188807efad_80 = 0.0
            while True:
                value_82 = local_t2p_l1404_188807efad_80
                value_83 = local_t2p_l1395_1bd7a035ca_15
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83._value if not value_83._state else value_83.get()
                value_85 = len(value_84.cells)
                value_86 = int(value_85) & ((1 << 64) - 1)
                value_87 = float(value_86)
                value_88 = value_82 < value_87
                value_89 = value_88
                if not value_89:
                    break
                try:
                    value_90 = local_t2p_l1402_bacab908d2_69
                    if value_90 is None:
                        raise PortableFault(1, None)
                    value_91 = value_90._value if not value_90._state else value_90.get()
                    value_92 = local_t2p_l1395_1bd7a035ca_15
                    if value_92 is None:
                        raise PortableFault(1, None)
                    value_93 = value_92._value if not value_92._state else value_92.get()
                    value_94 = local_t2p_l1404_188807efad_80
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
                    value_97 = value_93.cells[value_96]
                    value_97 = value_97._value if not value_97._state else value_97.get()
                    value_98 = value_91.capacity
                    try:
                        value_91.cells.append(_Cell(value_97))
                        value_99 = len(value_91.cells)
                        value_91.capacity = value_98 if value_99 <= value_98 else max(value_99, max(1, value_98 * 2))
                        if value_91.capacity != value_98:
                            value_91.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_100 = local_t2p_l1404_188807efad_80
                    value_101 = value_100 + 1.0
                    local_t2p_l1404_188807efad_80 = value_101
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        local_t2p_l1405_b7bec9590d_101 = 0.0
        while True:
            value_103 = local_t2p_l1405_b7bec9590d_101
            value_104 = local_t2p_l1403_a9d081a42f_77
            value_105 = value_103 < value_104
            value_106 = value_105
            if not value_106:
                break
            try:
                value_107 = local_t2p_l1402_bacab908d2_69
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107._value if not value_107._state else value_107.get()
                value_109 = local_t2p_l1400_13202c67ed_50
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109._value if not value_109._state else value_109.get()
                value_111 = local_t2p_l1405_b7bec9590d_101
                value_112 = local_t2p_l1400_13202c67ed_50
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112._value if not value_112._state else value_112.get()
                value_114 = len(value_113.cells)
                value_115 = int(value_114) & ((1 << 64) - 1)
                value_116 = float(value_115)
                if value_116 == 0.0:
                    value_117 = float('nan')
                else:
                    try:
                        value_117 = math.fmod(value_111, value_116)
                    except ValueError:
                        value_117 = float('nan')
                value_118 = value_117
                if math.isnan(value_118):
                    value_118 = 0
                elif math.isinf(value_118):
                    value_118 = ((1 << 64) - 1) if value_118 > 0 else 0
                else:
                    value_118 = int(value_118)
                value_119 = int(value_118) & ((1 << 64) - 1)
                if value_119 < 0 or value_119 >= len(value_110.cells):
                    raise PortableFault(1, None)
                value_120 = value_110.cells[value_119]
                value_120 = value_120._value if not value_120._state else value_120.get()
                value_121 = value_108.capacity
                try:
                    value_108.cells.append(_Cell(value_120))
                    value_122 = len(value_108.cells)
                    value_108.capacity = value_121 if value_122 <= value_121 else max(value_122, max(1, value_121 * 2))
                    if value_108.capacity != value_121:
                        value_108.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_123 = local_t2p_l1405_b7bec9590d_101
                value_124 = value_123 + 1.0
                local_t2p_l1405_b7bec9590d_101 = value_124
            except _Continue:
                continue
            except _Break:
                break
        value_125 = local_t2p_l1392_2607ed0ebc_3
        if value_125:
            local_t2p_l1406_76b3f97177_125 = 0.0
            while True:
                value_127 = local_t2p_l1406_76b3f97177_125
                value_128 = local_t2p_l1395_1bd7a035ca_15
                if value_128 is None:
                    raise PortableFault(1, None)
                value_129 = value_128._value if not value_128._state else value_128.get()
                value_130 = len(value_129.cells)
                value_131 = int(value_130) & ((1 << 64) - 1)
                value_132 = float(value_131)
                value_133 = value_127 < value_132
                value_134 = value_133
                if not value_134:
                    break
                try:
                    value_135 = local_t2p_l1402_bacab908d2_69
                    if value_135 is None:
                        raise PortableFault(1, None)
                    value_136 = value_135._value if not value_135._state else value_135.get()
                    value_137 = local_t2p_l1395_1bd7a035ca_15
                    if value_137 is None:
                        raise PortableFault(1, None)
                    value_138 = value_137._value if not value_137._state else value_137.get()
                    value_139 = local_t2p_l1406_76b3f97177_125
                    value_140 = value_139
                    if math.isnan(value_140):
                        value_140 = 0
                    elif math.isinf(value_140):
                        value_140 = ((1 << 64) - 1) if value_140 > 0 else 0
                    else:
                        value_140 = int(value_140)
                    value_141 = int(value_140) & ((1 << 64) - 1)
                    if value_141 < 0 or value_141 >= len(value_138.cells):
                        raise PortableFault(1, None)
                    value_142 = value_138.cells[value_141]
                    value_142 = value_142._value if not value_142._state else value_142.get()
                    value_143 = value_136.capacity
                    try:
                        value_136.cells.append(_Cell(value_142))
                        value_144 = len(value_136.cells)
                        value_136.capacity = value_143 if value_144 <= value_143 else max(value_144, max(1, value_143 * 2))
                        if value_136.capacity != value_143:
                            value_136.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_145 = local_t2p_l1406_76b3f97177_125
                    value_146 = value_145 + 1.0
                    local_t2p_l1406_76b3f97177_125 = value_146
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_147 = local_t2p_l1402_bacab908d2_69
        value_148 = local_t2p_l1402_bacab908d2_69
        if value_148 is None:
            raise PortableFault(1, None)
        value_149 = value_148._value if not value_148._state else value_148.get()
        value_150 = len(value_149.cells)
        value_151 = int(value_150) & ((1 << 64) - 1)
        value_152 = float(value_151)
        value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_147, 0.0, value_152, True)
        return value_153
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_caseNotYet_183854____64df867a63(state, local_t2p_l1562_371ed14b4b_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_caseNotYet_183854____64df867a63"
    if not _by_value:
        local_t2p_l1562_371ed14b4b_0 = local_t2p_l1562_371ed14b4b_0._value if not local_t2p_l1562_371ed14b4b_0._state else local_t2p_l1562_371ed14b4b_0.get()
    try:
        value_2 = local_t2p_l1562_371ed14b4b_0
        value_3 = value_2 < 384.0
        if value_3:
            return False
        else:
            pass
        value_4 = local_t2p_l1562_371ed14b4b_0
        value_5 = value_4 <= 687.0
        if value_5:
            return True
        else:
            pass
        value_6 = local_t2p_l1562_371ed14b4b_0
        value_7 = value_6 == 837.0
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l1562_371ed14b4b_0
            value_10 = value_9 >= 880.0
            value_11 = value_10
            if value_10:
                value_12 = local_t2p_l1562_371ed14b4b_0
                value_13 = value_12 <= 901.0
                value_11 = value_13
            value_14 = value_11
            if value_11:
                value_15 = local_t2p_l1562_371ed14b4b_0
                value_16 = value_15 != 885.0
                value_14 = value_16
            value_17 = value_14
            if value_14:
                value_18 = local_t2p_l1562_371ed14b4b_0
                value_19 = value_18 != 894.0
                value_17 = value_19
            value_20 = value_17
            if value_17:
                value_21 = local_t2p_l1562_371ed14b4b_0
                value_22 = value_21 != 900.0
                value_20 = value_22
            value_23 = value_20
            if value_20:
                value_24 = local_t2p_l1562_371ed14b4b_0
                value_25 = value_24 != 901.0
                value_23 = value_25
            value_8 = value_23
        if value_8:
            return True
        else:
            pass
        value_26 = local_t2p_l1562_371ed14b4b_0
        value_27 = value_26 >= 975.0
        value_28 = value_27
        if value_27:
            value_29 = local_t2p_l1562_371ed14b4b_0
            value_30 = value_29 <= 1023.0
            value_28 = value_30
        if value_28:
            return True
        else:
            pass
        value_31 = local_t2p_l1562_371ed14b4b_0
        value_32 = value_31 >= 1328.0
        value_33 = value_32
        if value_32:
            value_34 = local_t2p_l1562_371ed14b4b_0
            value_35 = value_34 <= 1423.0
            value_33 = value_35
        if value_33:
            return True
        else:
            pass
        value_36 = local_t2p_l1562_371ed14b4b_0
        value_37 = value_36 >= 4256.0
        value_38 = value_37
        if value_37:
            value_39 = local_t2p_l1562_371ed14b4b_0
            value_40 = value_39 <= 4351.0
            value_38 = value_40
        if value_38:
            return True
        else:
            pass
        value_41 = local_t2p_l1562_371ed14b4b_0
        value_42 = value_41 >= 5024.0
        value_43 = value_42
        if value_42:
            value_44 = local_t2p_l1562_371ed14b4b_0
            value_45 = value_44 <= 5117.0
            value_43 = value_45
        if value_43:
            return True
        else:
            pass
        value_46 = local_t2p_l1562_371ed14b4b_0
        value_47 = value_46 >= 7296.0
        value_48 = value_47
        if value_47:
            value_49 = local_t2p_l1562_371ed14b4b_0
            value_50 = value_49 <= 7359.0
            value_48 = value_50
        if value_48:
            return True
        else:
            pass
        value_51 = local_t2p_l1562_371ed14b4b_0
        value_52 = value_51 >= 7424.0
        value_53 = value_52
        if value_52:
            value_54 = local_t2p_l1562_371ed14b4b_0
            value_55 = value_54 <= 8191.0
            value_53 = value_55
        if value_53:
            return True
        else:
            pass
        value_56 = local_t2p_l1562_371ed14b4b_0
        value_57 = value_56 >= 8486.0
        value_58 = value_57
        if value_57:
            value_59 = local_t2p_l1562_371ed14b4b_0
            value_60 = value_59 <= 8580.0
            value_58 = value_60
        value_61 = value_58
        if value_58:
            value_62 = local_t2p_l1562_371ed14b4b_0
            value_63 = value_62 <= 8499.0
            value_64 = value_63
            if not value_63:
                value_65 = local_t2p_l1562_371ed14b4b_0
                value_66 = value_65 == 8526.0
                value_64 = value_66
            value_67 = value_64
            if not value_64:
                value_68 = local_t2p_l1562_371ed14b4b_0
                value_69 = value_68 >= 8544.0
                value_67 = value_69
            value_61 = value_67
        if value_61:
            return True
        else:
            pass
        value_70 = local_t2p_l1562_371ed14b4b_0
        value_71 = value_70 >= 9398.0
        value_72 = value_71
        if value_71:
            value_73 = local_t2p_l1562_371ed14b4b_0
            value_74 = value_73 <= 9449.0
            value_72 = value_74
        if value_72:
            return True
        else:
            pass
        value_75 = local_t2p_l1562_371ed14b4b_0
        value_76 = value_75 >= 11264.0
        value_77 = value_76
        if value_76:
            value_78 = local_t2p_l1562_371ed14b4b_0
            value_79 = value_78 <= 11567.0
            value_77 = value_79
        if value_77:
            return True
        else:
            pass
        value_80 = local_t2p_l1562_371ed14b4b_0
        value_81 = value_80 >= 42560.0
        value_82 = value_81
        if value_81:
            value_83 = local_t2p_l1562_371ed14b4b_0
            value_84 = value_83 <= 42655.0
            value_82 = value_84
        if value_82:
            return True
        else:
            pass
        value_85 = local_t2p_l1562_371ed14b4b_0
        value_86 = value_85 >= 42786.0
        value_87 = value_86
        if value_86:
            value_88 = local_t2p_l1562_371ed14b4b_0
            value_89 = value_88 <= 43007.0
            value_87 = value_89
        if value_87:
            return True
        else:
            pass
        value_90 = local_t2p_l1562_371ed14b4b_0
        value_91 = value_90 >= 43824.0
        value_92 = value_91
        if value_91:
            value_93 = local_t2p_l1562_371ed14b4b_0
            value_94 = value_93 <= 43967.0
            value_92 = value_94
        if value_92:
            return True
        else:
            pass
        value_95 = local_t2p_l1562_371ed14b4b_0
        value_96 = value_95 >= 64256.0
        value_97 = value_96
        if value_96:
            value_98 = local_t2p_l1562_371ed14b4b_0
            value_99 = value_98 <= 64279.0
            value_97 = value_99
        if value_97:
            return True
        else:
            pass
        value_100 = local_t2p_l1562_371ed14b4b_0
        value_101 = value_100 >= 66560.0
        value_102 = value_101
        if value_101:
            value_103 = local_t2p_l1562_371ed14b4b_0
            value_104 = value_103 <= 66815.0
            value_102 = value_104
        if value_102:
            return True
        else:
            pass
        value_105 = local_t2p_l1562_371ed14b4b_0
        value_106 = value_105 >= 66928.0
        value_107 = value_106
        if value_106:
            value_108 = local_t2p_l1562_371ed14b4b_0
            value_109 = value_108 <= 67007.0
            value_107 = value_109
        if value_107:
            return True
        else:
            pass
        value_110 = local_t2p_l1562_371ed14b4b_0
        value_111 = value_110 >= 68736.0
        value_112 = value_111
        if value_111:
            value_113 = local_t2p_l1562_371ed14b4b_0
            value_114 = value_113 <= 68863.0
            value_112 = value_114
        if value_112:
            return True
        else:
            pass
        value_115 = local_t2p_l1562_371ed14b4b_0
        value_116 = value_115 >= 71840.0
        value_117 = value_116
        if value_116:
            value_118 = local_t2p_l1562_371ed14b4b_0
            value_119 = value_118 <= 71903.0
            value_117 = value_119
        if value_117:
            return True
        else:
            pass
        value_120 = local_t2p_l1562_371ed14b4b_0
        value_121 = value_120 >= 93760.0
        value_122 = value_121
        if value_121:
            value_123 = local_t2p_l1562_371ed14b4b_0
            value_124 = value_123 <= 93823.0
            value_122 = value_124
        if value_122:
            return True
        else:
            pass
        value_125 = local_t2p_l1562_371ed14b4b_0
        value_126 = value_125 >= 125184.0
        value_127 = value_126
        if value_126:
            value_128 = local_t2p_l1562_371ed14b4b_0
            value_129 = value_128 <= 125259.0
            value_127 = value_129
        return value_127
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1 = False
def fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1(state, local_t2p_l1632_02766829db_0, local_t2p_l1633_6d1d37446e_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1"
    if not _by_value:
        local_t2p_l1633_6d1d37446e_1 = local_t2p_l1633_6d1d37446e_1._value if not local_t2p_l1633_6d1d37446e_1._state else local_t2p_l1633_6d1d37446e_1.get()
    global _linked_fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1, unit_4d89f1d7a209, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1 = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l1634_7cf79ce4ca_3 = _Cell(value_3)
        value_5 = local_t2p_l1634_7cf79ce4ca_3
        value_6 = value_5
        local_t2p_l1635_2082b84d04_6 = value_6
        local_t2p_l1636_4c9d6a5726_7 = 0.0
        while True:
            value_9 = local_t2p_l1636_4c9d6a5726_7
            value_10 = local_t2p_l1633_6d1d37446e_1
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = len(value_11.cells)
            value_13 = int(value_12) & ((1 << 64) - 1)
            value_14 = float(value_13)
            value_15 = value_9 < value_14
            value_16 = value_15
            if not value_16:
                break
            try:
                value_17 = local_t2p_l1635_2082b84d04_6
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l1633_6d1d37446e_1
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l1636_4c9d6a5726_7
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
                value_24 = value_20.cells[value_23]
                value_24 = value_24._value if not value_24._state else value_24.get()
                value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_24, True)
                if 65536.0 == 0.0:
                    value_26 = float('nan')
                else:
                    try:
                        value_26 = math.fmod(value_25, 65536.0)
                    except ValueError:
                        value_26 = float('nan')
                value_27 = value_18.capacity
                try:
                    value_18.cells.append(_Cell(value_26))
                    value_28 = len(value_18.cells)
                    value_18.capacity = value_27 if value_28 <= value_27 else max(value_28, max(1, value_27 * 2))
                    if value_18.capacity != value_27:
                        value_18.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_29 = local_t2p_l1636_4c9d6a5726_7
                value_30 = value_29 + 1.0
                local_t2p_l1636_4c9d6a5726_7 = value_30
            except _Continue:
                continue
            except _Break:
                break
        value_31 = local_t2p_l1635_2082b84d04_6
        value_32 = local_t2p_l1635_2082b84d04_6
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = len(value_33.cells)
        value_35 = int(value_34) & ((1 << 64) - 1)
        value_36 = float(value_35)
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_31, 0.0, value_36, True)
        return value_37
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_missingArraySpeciesElemen_d6a630d534(state, local_t2p_l1710_9db5d9f9de_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_missingArraySpeciesElemen_d6a630d534"
    if not _by_value:
        local_t2p_l1710_9db5d9f9de_0 = local_t2p_l1710_9db5d9f9de_0._value if not local_t2p_l1710_9db5d9f9de_0._state else local_t2p_l1710_9db5d9f9de_0.get()
    try:
        value_2 = local_t2p_l1710_9db5d9f9de_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l1710_9db5d9f9de_0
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
            value_12 = None
            try:
                value_14 = local_t2p_l1710_9db5d9f9de_0
                if value_14.tag != 7:
                    raise PortableFault(1, None)
                value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[6].get() if value_16._addressed & (1 << 6) else value_16._fields[6])
                if value_17.tag != 3:
                    raise PortableFault(1, None)
                value_18 = (value_17._payload[2] if type(value_17._payload) is tuple else value_17._payload[2].get())
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_13 = value_19
            except PortableFault as value_20:
                value_12 = value_20
                value_13 = None
            if value_12 is not None:
                raise value_12
            value_13._cell(1).value = False
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_sortPower_227664____e7c1627241(state, local_t2p_l2043_6d6c4dfcc7_0, local_t2p_l2044_452e0118f2_1, local_t2p_l2045_ad1b40c91f_2, local_t2p_l2046_ee3d8f2565_3, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortPower_227664____e7c1627241"
    if not _by_value:
        local_t2p_l2043_6d6c4dfcc7_0 = local_t2p_l2043_6d6c4dfcc7_0._value if not local_t2p_l2043_6d6c4dfcc7_0._state else local_t2p_l2043_6d6c4dfcc7_0.get()
        local_t2p_l2044_452e0118f2_1 = local_t2p_l2044_452e0118f2_1._value if not local_t2p_l2044_452e0118f2_1._state else local_t2p_l2044_452e0118f2_1.get()
        local_t2p_l2045_ad1b40c91f_2 = local_t2p_l2045_ad1b40c91f_2._value if not local_t2p_l2045_ad1b40c91f_2._state else local_t2p_l2045_ad1b40c91f_2.get()
        local_t2p_l2046_ee3d8f2565_3 = local_t2p_l2046_ee3d8f2565_3._value if not local_t2p_l2046_ee3d8f2565_3._state else local_t2p_l2046_ee3d8f2565_3.get()
    try:
        value_5 = local_t2p_l2043_6d6c4dfcc7_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
        local_t2p_l2047_e24c85f04c_7 = value_7
        local_t2p_l2048_d7dbde51e2_8 = 0.0
        value_10 = local_t2p_l2044_452e0118f2_1
        value_11 = 2.0 * value_10
        value_12 = local_t2p_l2045_ad1b40c91f_2
        value_13 = value_11 + value_12
        local_t2p_l2049_64bdd6372b_13 = value_13
        value_15 = local_t2p_l2049_64bdd6372b_13
        value_16 = local_t2p_l2045_ad1b40c91f_2
        value_17 = value_15 + value_16
        value_18 = local_t2p_l2046_ee3d8f2565_3
        value_19 = value_17 + value_18
        local_t2p_l2050_4153e5699b_19 = value_19
        while True:
            value_21 = True
            if not value_21:
                break
            try:
                value_22 = local_t2p_l2048_d7dbde51e2_8
                value_23 = value_22 + 1.0
                local_t2p_l2048_d7dbde51e2_8 = value_23
                value_24 = local_t2p_l2049_64bdd6372b_13
                value_25 = local_t2p_l2047_e24c85f04c_7
                value_26 = value_24 >= value_25
                if value_26:
                    value_27 = local_t2p_l2049_64bdd6372b_13
                    value_28 = local_t2p_l2047_e24c85f04c_7
                    value_29 = value_27 - value_28
                    local_t2p_l2049_64bdd6372b_13 = value_29
                    value_30 = local_t2p_l2050_4153e5699b_19
                    value_31 = local_t2p_l2047_e24c85f04c_7
                    value_32 = value_30 - value_31
                    local_t2p_l2050_4153e5699b_19 = value_32
                else:
                    value_33 = local_t2p_l2050_4153e5699b_19
                    value_34 = local_t2p_l2047_e24c85f04c_7
                    value_35 = value_33 >= value_34
                    if value_35:
                        raise _Break()
                    else:
                        pass
                value_36 = local_t2p_l2049_64bdd6372b_13
                value_37 = value_36 * 2.0
                local_t2p_l2049_64bdd6372b_13 = value_37
                value_38 = local_t2p_l2050_4153e5699b_19
                value_39 = value_38 * 2.0
                local_t2p_l2050_4153e5699b_19 = value_39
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
        value_40 = local_t2p_l2048_d7dbde51e2_8
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arraySort_229668____5298785955 = False
def fn_t2p_rt_core_ts_arraySort_229668____5298785955(state, local_t2p_l2071_b6da5a1728_0, local_t2p_l2072_1a51a01082_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arraySort_229668____5298785955"
    if not _by_value:
        local_t2p_l2071_b6da5a1728_0 = local_t2p_l2071_b6da5a1728_0._value if not local_t2p_l2071_b6da5a1728_0._state else local_t2p_l2071_b6da5a1728_0.get()
        local_t2p_l2072_1a51a01082_1 = local_t2p_l2072_1a51a01082_1._value if not local_t2p_l2072_1a51a01082_1._state else local_t2p_l2072_1a51a01082_1.get()
    global _linked_fn_t2p_rt_core_ts_arraySort_229668____5298785955, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arraySort_229668____5298785955:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arraySort_229668____5298785955 = True
    try:
        value_3 = local_t2p_l2072_1a51a01082_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l2073_d9ae32f1cd_4 = value_4
        value_6 = local_t2p_l2073_d9ae32f1cd_4
        value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_sortRequireComparator_215_6b24083dcb(state, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l2071_b6da5a1728_0
        value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_10, True)
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l2074_aa09c032c7_13 = _Cell(value_13)
        value_15 = local_t2p_l2074_aa09c032c7_13
        value_16 = value_15
        value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_9, value_16, True)
        local_t2p_l2075_a1551d4a7a_17 = value_17
        value_19 = local_t2p_l2075_a1551d4a7a_17
        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a(state, value_19, True)
        local_t2p_l2076_9111a9729a_20 = value_20
        value_22 = local_t2p_l2076_9111a9729a_20
        value_23 = value_22 < 2.0
        if value_23:
            value_24 = local_t2p_l2075_a1551d4a7a_17
            return value_24
        else:
            pass
        value_25 = _Vector([], 0)
        local_t2p_l2077_098d73c45b_25 = _Cell(value_25)
        value_27 = local_t2p_l2077_098d73c45b_25
        value_28 = value_27
        local_t2p_l2078_8b5896a18e_28 = value_28
        local_t2p_l2079_8512047026_29 = 0.0
        local_t2p_l2080_34b6c3a29c_30 = 0.0
        while True:
            value_32 = local_t2p_l2080_34b6c3a29c_30
            value_33 = local_t2p_l2076_9111a9729a_20
            value_34 = value_32 < value_33
            value_35 = value_34
            if not value_35:
                break
            try:
                value_36 = local_t2p_l2080_34b6c3a29c_30
                local_t2p_l2081_91e746e817_36 = value_36
                value_38 = local_t2p_l2081_91e746e817_36
                value_39 = value_38 == 0.0
                if value_39:
                    value_40 = "0"
                else:
                    value_41 = local_t2p_l2081_91e746e817_36
                    value_42 = _t2p_float_text(value_41, 64, "Decimal")
                    value_40 = value_42
                value_43 = value_40
                value_44 = "" + value_43
                value_45 = value_44
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                local_t2p_l2082_b133ec412f_46 = value_46
                value_48 = local_t2p_l2075_a1551d4a7a_17
                value_49 = local_t2p_l2082_b133ec412f_46
                value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_48, value_49, True)
                if value_50:
                    value_51 = local_t2p_l2075_a1551d4a7a_17
                    value_52 = local_t2p_l2082_b133ec412f_46
                    value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_51, value_52, True)
                    local_t2p_l2083_eb28528119_53 = value_53
                    value_55 = local_t2p_l2083_eb28528119_53
                    value_56 = value_55.tag
                    value_57 = value_56 == 0
                    if value_57:
                        value_58 = local_t2p_l2079_8512047026_29
                        value_59 = value_58 + 1.0
                        local_t2p_l2079_8512047026_29 = value_59
                    else:
                        value_60 = local_t2p_l2078_8b5896a18e_28
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60._value if not value_60._state else value_60.get()
                        value_62 = local_t2p_l2083_eb28528119_53
                        value_63 = value_61.capacity
                        try:
                            value_61.cells.append(_Cell(value_62))
                            value_64 = len(value_61.cells)
                            value_61.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                            if value_61.capacity != value_63:
                                value_61.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_65 = local_t2p_l2080_34b6c3a29c_30
                value_66 = value_65 + 1.0
                local_t2p_l2080_34b6c3a29c_30 = value_66
            except _Continue:
                continue
            except _Break:
                break
        value_67 = local_t2p_l2078_8b5896a18e_28
        value_68 = local_t2p_l2073_d9ae32f1cd_4
        value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_sortWork_228014____a0c8607360(state, value_67, value_68, True)
        value_70 = local_t2p_l2078_8b5896a18e_28
        if value_70 is None:
            raise PortableFault(1, None)
        value_71 = value_70._value if not value_70._state else value_70.get()
        value_72 = len(value_71.cells)
        value_73 = int(value_72) & ((1 << 64) - 1)
        value_74 = float(value_73)
        local_t2p_l2084_d8c24e59da_74 = value_74
        local_t2p_l2085_1636a98ccb_75 = 0.0
        while True:
            value_77 = local_t2p_l2085_1636a98ccb_75
            value_78 = local_t2p_l2084_d8c24e59da_74
            value_79 = value_77 < value_78
            value_80 = value_79
            if not value_80:
                break
            try:
                value_81 = local_t2p_l2075_a1551d4a7a_17
                value_82 = local_t2p_l2085_1636a98ccb_75
                local_t2p_l2086_1afdb1e639_82 = value_82
                value_84 = local_t2p_l2086_1afdb1e639_82
                value_85 = value_84 == 0.0
                if value_85:
                    value_86 = "0"
                else:
                    value_87 = local_t2p_l2086_1afdb1e639_82
                    value_88 = _t2p_float_text(value_87, 64, "Decimal")
                    value_86 = value_88
                value_89 = value_86
                value_90 = "" + value_89
                value_91 = value_90
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                value_93 = local_t2p_l2078_8b5896a18e_28
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93._value if not value_93._state else value_93.get()
                value_95 = local_t2p_l2085_1636a98ccb_75
                value_96 = value_95
                if math.isnan(value_96):
                    value_96 = 0
                elif math.isinf(value_96):
                    value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                else:
                    value_96 = int(value_96)
                value_97 = int(value_96) & ((1 << 64) - 1)
                if value_97 < 0 or value_97 >= len(value_94.cells):
                    raise PortableFault(1, None)
                value_98 = value_94.cells[value_97]
                value_98 = value_98._value if not value_98._state else value_98.get()
                value_99 = fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, value_81, value_92, value_98, True, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_100 = local_t2p_l2085_1636a98ccb_75
                value_101 = value_100 + 1.0
                local_t2p_l2085_1636a98ccb_75 = value_101
            except _Continue:
                continue
            except _Break:
                break
        value_102 = local_t2p_l2084_d8c24e59da_74
        local_t2p_l2087_7ab6240dc0_102 = value_102
        while True:
            value_104 = local_t2p_l2087_7ab6240dc0_102
            value_105 = local_t2p_l2084_d8c24e59da_74
            value_106 = local_t2p_l2079_8512047026_29
            value_107 = value_105 + value_106
            value_108 = value_104 < value_107
            value_109 = value_108
            if not value_109:
                break
            try:
                value_110 = local_t2p_l2075_a1551d4a7a_17
                value_111 = local_t2p_l2087_7ab6240dc0_102
                local_t2p_l2088_c9c74dd12a_111 = value_111
                value_113 = local_t2p_l2088_c9c74dd12a_111
                value_114 = value_113 == 0.0
                if value_114:
                    value_115 = "0"
                else:
                    value_116 = local_t2p_l2088_c9c74dd12a_111
                    value_117 = _t2p_float_text(value_116, 64, "Decimal")
                    value_115 = value_117
                value_118 = value_115
                value_119 = "" + value_118
                value_120 = value_119
                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_123 = fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, value_110, value_121, value_122, True, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_124 = local_t2p_l2087_7ab6240dc0_102
                value_125 = value_124 + 1.0
                local_t2p_l2087_7ab6240dc0_102 = value_125
            except _Continue:
                continue
            except _Break:
                break
        value_126 = local_t2p_l2084_d8c24e59da_74
        value_127 = local_t2p_l2079_8512047026_29
        value_128 = value_126 + value_127
        local_t2p_l2089_45b0b1a2e8_128 = value_128
        while True:
            value_130 = local_t2p_l2089_45b0b1a2e8_128
            value_131 = local_t2p_l2076_9111a9729a_20
            value_132 = value_130 < value_131
            value_133 = value_132
            if not value_133:
                break
            try:
                value_134 = local_t2p_l2075_a1551d4a7a_17
                value_135 = local_t2p_l2089_45b0b1a2e8_128
                local_t2p_l2090_40d09093cb_135 = value_135
                value_137 = local_t2p_l2090_40d09093cb_135
                value_138 = value_137 == 0.0
                if value_138:
                    value_139 = "0"
                else:
                    value_140 = local_t2p_l2090_40d09093cb_135
                    value_141 = _t2p_float_text(value_140, 64, "Decimal")
                    value_139 = value_141
                value_142 = value_139
                value_143 = "" + value_142
                value_144 = value_143
                value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
                value_146 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, value_134, value_145, True, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_147 = local_t2p_l2089_45b0b1a2e8_128
                value_148 = value_147 + 1.0
                local_t2p_l2089_45b0b1a2e8_128 = value_148
            except _Continue:
                continue
            except _Break:
                break
        value_149 = local_t2p_l2075_a1551d4a7a_17
        return value_149
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b = False
def fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b(state, local_t2p_l2113_72e716c4eb_0, local_t2p_l2114_3c49b0c4ba_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b"
    if not _by_value:
        local_t2p_l2113_72e716c4eb_0 = local_t2p_l2113_72e716c4eb_0._value if not local_t2p_l2113_72e716c4eb_0._state else local_t2p_l2113_72e716c4eb_0.get()
    global _linked_fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b, unit_8bbb157562b1, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b = True
    try:
        value_3 = local_t2p_l2113_72e716c4eb_0
        value_4 = value_3.tag
        value_5 = value_4 == 0
        if value_5:
            value_6 = "[object Undefined]"
            value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
            return value_7
        else:
            pass
        value_8 = local_t2p_l2113_72e716c4eb_0
        value_9 = value_8.tag
        value_10 = value_9 == 1
        if value_10:
            value_11 = "[object Null]"
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
            return value_12
        else:
            pass
        local_t2p_l2115_20f3613a15_12 = "Object"
        value_14 = local_t2p_l2113_72e716c4eb_0
        value_15 = value_14.tag
        value_16 = value_15 == 4
        if value_16:
            local_t2p_l2115_20f3613a15_12 = "String"
        else:
            pass
        value_17 = local_t2p_l2113_72e716c4eb_0
        value_18 = value_17.tag
        value_19 = value_18 == 3
        if value_19:
            local_t2p_l2115_20f3613a15_12 = "Number"
        else:
            pass
        value_20 = local_t2p_l2113_72e716c4eb_0
        value_21 = value_20.tag
        value_22 = value_21 == 2
        if value_22:
            local_t2p_l2115_20f3613a15_12 = "Boolean"
        else:
            pass
        value_23 = local_t2p_l2113_72e716c4eb_0
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_23, True)
        if value_24:
            local_t2p_l2115_20f3613a15_12 = "Array"
        else:
            pass
        value_25 = local_t2p_l2113_72e716c4eb_0
        value_26 = value_25.tag
        value_27 = value_26 == 7
        if value_27:
            value_28 = local_t2p_l2113_72e716c4eb_0
            if value_28.tag != 7:
                raise PortableFault(1, None)
            value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = (value_30._fields[6].get() if value_30._addressed & (1 << 6) else value_30._fields[6])
            value_32 = _storage._copy_f170232bf178d6(value_31, False)
            local_t2p_l2116_a66c5806b9_32 = value_32
            value_34 = local_t2p_l2113_72e716c4eb_0
            value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_34, True)
            if value_35:
                local_t2p_l2115_20f3613a15_12 = "Function"
            else:
                pass
            value_36 = local_t2p_l2116_a66c5806b9_32
            value_37 = _storage._read_tag_f170232bf178d6(value_36, None)
            value_38 = value_37 == 22
            if value_38:
                local_t2p_l2115_20f3613a15_12 = "RegExp"
            else:
                pass
            value_39 = local_t2p_l2116_a66c5806b9_32
            value_40 = _storage._read_tag_f170232bf178d6(value_39, None)
            value_41 = value_40 == 2
            if value_41:
                local_t2p_l2115_20f3613a15_12 = "Date"
            else:
                pass
            value_42 = local_t2p_l2116_a66c5806b9_32
            value_43 = _storage._read_tag_f170232bf178d6(value_42, None)
            value_44 = value_43 == 12
            value_45 = value_44
            if not value_44:
                value_46 = local_t2p_l2116_a66c5806b9_32
                value_47 = _storage._read_tag_f170232bf178d6(value_46, None)
                value_48 = value_47 == 32
                value_49 = value_48
                if value_48:
                    value_50 = local_t2p_l2113_72e716c4eb_0
                    if value_50.tag != 7:
                        raise PortableFault(1, None)
                    value_51 = (value_50._payload[0] if type(value_50._payload) is tuple else value_50._payload[0].get())
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_53 = (value_52._fields[8].get() if value_52._addressed & (1 << 8) else value_52._fields[8])
                    value_54 = value_53 == "Error"
                    value_49 = value_54
                value_45 = value_49
            if value_45:
                local_t2p_l2115_20f3613a15_12 = "Error"
            else:
                pass
            value_55 = local_t2p_l2116_a66c5806b9_32
            value_56 = _storage._read_tag_f170232bf178d6(value_55, None)
            value_57 = value_56 == 31
            if value_57:
                local_t2p_l2115_20f3613a15_12 = "Arguments"
            else:
                pass
            value_58 = local_t2p_l2116_a66c5806b9_32
            value_59 = _storage._read_tag_f170232bf178d6(value_58, None)
            value_60 = value_59 == 21
            if value_60:
                value_61 = local_t2p_l2116_a66c5806b9_32
                if value_61.tag != 21:
                    raise PortableFault(1, None)
                value_62 = (value_61._payload[0] if type(value_61._payload) is tuple else value_61._payload[0].get())
                value_63 = value_62.tag
                value_64 = value_63 == 4
                if value_64:
                    local_t2p_l2115_20f3613a15_12 = "String"
                else:
                    pass
                value_65 = local_t2p_l2116_a66c5806b9_32
                if value_65.tag != 21:
                    raise PortableFault(1, None)
                value_66 = (value_65._payload[0] if type(value_65._payload) is tuple else value_65._payload[0].get())
                value_67 = value_66.tag
                value_68 = value_67 == 3
                if value_68:
                    local_t2p_l2115_20f3613a15_12 = "Number"
                else:
                    pass
                value_69 = local_t2p_l2116_a66c5806b9_32
                if value_69.tag != 21:
                    raise PortableFault(1, None)
                value_70 = (value_69._payload[0] if type(value_69._payload) is tuple else value_69._payload[0].get())
                value_71 = value_70.tag
                value_72 = value_71 == 2
                if value_72:
                    local_t2p_l2115_20f3613a15_12 = "Boolean"
                else:
                    pass
            else:
                pass
        else:
            pass
        value_73 = local_t2p_l2113_72e716c4eb_0
        value_74 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        value_75 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_73, value_74, True)
        local_t2p_l2117_42f2b061dc_75 = value_75
        value_77 = local_t2p_l2117_42f2b061dc_75
        value_78 = value_77.tag
        value_79 = value_78 == 4
        if value_79:
            value_80 = local_t2p_l2117_42f2b061dc_75
            if value_80.tag != 4:
                raise PortableFault(1, None)
            value_81 = (value_80._payload[0] if type(value_80._payload) is tuple else value_80._payload[0].get())
            local_t2p_l2115_20f3613a15_12 = value_81
        else:
            pass
        value_82 = local_t2p_l2115_20f3613a15_12
        value_83 = "[object " + value_82
        value_84 = value_83 + "]"
        value_85 = value_84
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
        return value_86
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4 = False
def fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4(state, local_t2p_l2182_0f3b409b9e_0, local_t2p_l2183_8bc93859a1_1, local_t2p_l2184_9f42a4bd69_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4"
    if not _by_value:
        local_t2p_l2182_0f3b409b9e_0 = local_t2p_l2182_0f3b409b9e_0._value if not local_t2p_l2182_0f3b409b9e_0._state else local_t2p_l2182_0f3b409b9e_0.get()
        local_t2p_l2183_8bc93859a1_1 = local_t2p_l2183_8bc93859a1_1._value if not local_t2p_l2183_8bc93859a1_1._state else local_t2p_l2183_8bc93859a1_1.get()
        local_t2p_l2184_9f42a4bd69_2 = local_t2p_l2184_9f42a4bd69_2._value if not local_t2p_l2184_9f42a4bd69_2._state else local_t2p_l2184_9f42a4bd69_2.get()
    global _linked_fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4 = True
    try:
        value_4 = local_t2p_l2182_0f3b409b9e_0
        value_5 = value_4.tag
        value_6 = value_5 == 0
        if value_6:
            value_7 = local_t2p_l2184_9f42a4bd69_2
            return value_7
        else:
            pass
        value_8 = local_t2p_l2182_0f3b409b9e_0
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "configurable", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            return True
        else:
            pass
        value_11 = local_t2p_l2183_8bc93859a1_1
        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_11, "configurable", True)
        value_13 = value_12
        if value_12:
            value_14 = local_t2p_l2183_8bc93859a1_1
            value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "configurable", True)
            value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
            value_13 = value_16
        if value_13:
            return False
        else:
            pass
        value_17 = local_t2p_l2183_8bc93859a1_1
        value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_17, "enumerable", True)
        value_19 = value_18
        if value_18:
            value_20 = local_t2p_l2183_8bc93859a1_1
            value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "enumerable", True)
            value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
            value_23 = local_t2p_l2182_0f3b409b9e_0
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "enumerable", True)
            value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
            value_26 = value_22 != value_25
            value_19 = value_26
        if value_19:
            return False
        else:
            pass
        value_27 = local_t2p_l2182_0f3b409b9e_0
        value_28 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_27, "get", True)
        value_29 = value_28
        if not value_28:
            value_30 = local_t2p_l2182_0f3b409b9e_0
            value_31 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_30, "set", True)
            value_29 = value_31
        local_t2p_l2185_58c475bb7c_31 = value_29
        value_33 = local_t2p_l2183_8bc93859a1_1
        value_34 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_33, "get", True)
        value_35 = value_34
        if not value_34:
            value_36 = local_t2p_l2183_8bc93859a1_1
            value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_36, "set", True)
            value_35 = value_37
        local_t2p_l2186_5ac137252b_37 = value_35
        value_39 = local_t2p_l2183_8bc93859a1_1
        value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_39, "value", True)
        value_41 = value_40
        if not value_40:
            value_42 = local_t2p_l2183_8bc93859a1_1
            value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_42, "writable", True)
            value_41 = value_43
        local_t2p_l2187_98a3ab2c70_43 = value_41
        value_45 = local_t2p_l2186_5ac137252b_37
        value_46 = value_45
        if not value_45:
            value_47 = local_t2p_l2187_98a3ab2c70_43
            value_46 = value_47
        value_48 = value_46
        if value_46:
            value_49 = local_t2p_l2186_5ac137252b_37
            value_50 = local_t2p_l2185_58c475bb7c_31
            value_51 = value_49 != value_50
            value_48 = value_51
        if value_48:
            return False
        else:
            pass
        value_52 = local_t2p_l2185_58c475bb7c_31
        if value_52:
            value_53 = local_t2p_l2183_8bc93859a1_1
            value_54 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_53, "get", True)
            value_55 = value_54
            if value_54:
                value_56 = local_t2p_l2183_8bc93859a1_1
                value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "get", True)
                value_58 = local_t2p_l2182_0f3b409b9e_0
                value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "get", True)
                value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_57, value_59, True)
                value_61 = not (value_60)
                value_55 = value_61
            if value_55:
                return False
            else:
                pass
            value_62 = local_t2p_l2183_8bc93859a1_1
            value_63 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_62, "set", True)
            value_64 = value_63
            if value_63:
                value_65 = local_t2p_l2183_8bc93859a1_1
                value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "set", True)
                value_67 = local_t2p_l2182_0f3b409b9e_0
                value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "set", True)
                value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_66, value_68, True)
                value_70 = not (value_69)
                value_64 = value_70
            if value_64:
                return False
            else:
                pass
        else:
            value_71 = local_t2p_l2182_0f3b409b9e_0
            value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "writable", True)
            value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_72, True)
            value_74 = not (value_73)
            if value_74:
                value_75 = local_t2p_l2183_8bc93859a1_1
                value_76 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_75, "writable", True)
                value_77 = value_76
                if value_76:
                    value_78 = local_t2p_l2183_8bc93859a1_1
                    value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, "writable", True)
                    value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_79, True)
                    value_77 = value_80
                if value_77:
                    return False
                else:
                    pass
                value_81 = local_t2p_l2183_8bc93859a1_1
                value_82 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_81, "value", True)
                value_83 = value_82
                if value_82:
                    value_84 = local_t2p_l2183_8bc93859a1_1
                    value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_84, "value", True)
                    value_86 = local_t2p_l2182_0f3b409b9e_0
                    value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_86, "value", True)
                    value_88 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_85, value_87, True)
                    value_89 = not (value_88)
                    value_83 = value_89
                if value_83:
                    return False
                else:
                    pass
            else:
                pass
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb = False
def fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb(state, local_t2p_l2211_88f19e068a_0, local_t2p_l2212_cbd54913f3_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb"
    if not _by_value:
        local_t2p_l2212_cbd54913f3_1 = local_t2p_l2212_cbd54913f3_1._value if not local_t2p_l2212_cbd54913f3_1._state else local_t2p_l2212_cbd54913f3_1.get()
    global _linked_fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb, unit_51fda80c043a, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb = True
    try:
        value_3 = local_t2p_l2212_cbd54913f3_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l2213_3f617efb4d_4 = value_4
        value_6 = local_t2p_l2213_3f617efb4d_4
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Reflect.set called on non-object", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l2212_cbd54913f3_1
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_11, True)
        local_t2p_l2214_f5d40c78d1_12 = value_12
        value_14 = local_t2p_l2213_3f617efb4d_4
        value_15 = local_t2p_l2214_f5d40c78d1_12
        value_16 = local_t2p_l2212_cbd54913f3_1
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 2.0, True)
        value_18 = local_t2p_l2212_cbd54913f3_1
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = len(value_19.cells)
        value_21 = int(value_20) & ((1 << 64) - 1)
        value_22 = float(value_21)
        value_23 = value_22 < 4.0
        if value_23:
            value_25 = local_t2p_l2213_3f617efb4d_4
            value_24 = value_25
        else:
            value_26 = local_t2p_l2212_cbd54913f3_1
            value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_26, 3.0, True)
            value_24 = value_27
        value_28 = unit_eb829ee37b31.fn_t2p_rt_core_ts_setWithReceiver_242575____96695f781e(state, value_14, value_15, value_17, value_24, True)
        value_29 = value_28
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de = False
def fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de(state, local_t2p_l2222_483c1c1ad0_0, local_t2p_l2223_9cfcc964e7_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de"
    if not _by_value:
        local_t2p_l2222_483c1c1ad0_0 = local_t2p_l2222_483c1c1ad0_0._value if not local_t2p_l2222_483c1c1ad0_0._state else local_t2p_l2222_483c1c1ad0_0.get()
        local_t2p_l2223_9cfcc964e7_1 = local_t2p_l2223_9cfcc964e7_1._value if not local_t2p_l2223_9cfcc964e7_1._state else local_t2p_l2223_9cfcc964e7_1.get()
    global _linked_fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de, unit_51fda80c043a, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de = True
    try:
        value_3 = local_t2p_l2223_9cfcc964e7_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Reflect.getOwnPropertyDescriptor called on non-object", True)
            return value_7
        else:
            pass
        value_8 = local_t2p_l2222_483c1c1ad0_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l2223_9cfcc964e7_1
        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_9, value_10, True)
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyArgumentArray_252091_712734e6c4 = False
def fn_t2p_rt_core_ts_proxyArgumentArray_252091_712734e6c4(state, local_t2p_l2284_7efd6eda57_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_proxyArgumentArray_252091_712734e6c4"
    if not _by_value:
        local_t2p_l2284_7efd6eda57_0 = local_t2p_l2284_7efd6eda57_0._value if not local_t2p_l2284_7efd6eda57_0._state else local_t2p_l2284_7efd6eda57_0.get()
    global _linked_fn_t2p_rt_core_ts_proxyArgumentArray_252091_712734e6c4, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_proxyArgumentArray_252091_712734e6c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_proxyArgumentArray_252091_712734e6c4 = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l2285_cb2d10ff71_2 = _Cell(value_2)
        value_4 = local_t2p_l2285_cb2d10ff71_2
        value_5 = value_4
        local_t2p_l2286_8007a5bccd_5 = value_5
        local_t2p_l2287_275f1999bb_6 = 0.0
        while True:
            value_8 = local_t2p_l2287_275f1999bb_6
            value_9 = local_t2p_l2284_7efd6eda57_0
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
                value_16 = local_t2p_l2286_8007a5bccd_5
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l2284_7efd6eda57_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l2287_275f1999bb_6
                value_21 = value_20
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                if value_22 < 0 or value_22 >= len(value_19.cells):
                    raise PortableFault(1, None)
                value_23 = value_19.cells[value_22]
                value_23 = value_23._value if not value_23._state else value_23.get()
                value_24 = value_17.capacity
                try:
                    value_17.cells.append(_Cell(value_23))
                    value_25 = len(value_17.cells)
                    value_17.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
                    if value_17.capacity != value_24:
                        value_17.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_26 = local_t2p_l2287_275f1999bb_6
                value_27 = value_26 + 1.0
                local_t2p_l2287_275f1999bb_6 = value_27
            except _Continue:
                continue
            except _Break:
                break
        value_28 = local_t2p_l2286_8007a5bccd_5
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_28, True)
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyPreventExtensions_26_8cc69613a3 = False
def fn_t2p_rt_core_ts_proxyPreventExtensions_26_8cc69613a3(state, local_t2p_l2384_b454300488_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyPreventExtensions_26_8cc69613a3"
    if not _by_value:
        local_t2p_l2384_b454300488_0 = local_t2p_l2384_b454300488_0._value if not local_t2p_l2384_b454300488_0._state else local_t2p_l2384_b454300488_0.get()
    global _linked_fn_t2p_rt_core_ts_proxyPreventExtensions_26_8cc69613a3, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_proxyPreventExtensions_26_8cc69613a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_proxyPreventExtensions_26_8cc69613a3 = True
    try:
        value_2 = local_t2p_l2384_b454300488_0
        value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_2, "preventExtensions", True)
        local_t2p_l2385_29702a686e_3 = value_3
        value_5 = local_t2p_l2385_29702a686e_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        local_t2p_l2386_da0dc383be_7 = value_7
        value_9 = local_t2p_l2385_29702a686e_3
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
        local_t2p_l2387_6edb331aa4_11 = value_11
        value_13 = local_t2p_l2387_6edb331aa4_11
        value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_13, "preventExtensions", True)
        local_t2p_l2388_ad22449c8c_14 = value_14
        value_16 = local_t2p_l2388_ad22449c8c_14
        value_17 = value_16.tag
        value_18 = value_17 == 0
        if value_18:
            value_19 = local_t2p_l2386_da0dc383be_7
            value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7(state, value_19, True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l2388_ad22449c8c_14
        value_22 = local_t2p_l2387_6edb331aa4_11
        value_23 = local_t2p_l2386_da0dc383be_7
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l2389_f3d10a2b0c_25 = _Cell(value_25)
        value_27 = local_t2p_l2389_f3d10a2b0c_25
        value_28 = value_27
        value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_21, value_22, value_28, True)
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_29, True)
        value_31 = not (value_30)
        if value_31:
            return False
        else:
            pass
        value_32 = local_t2p_l2386_da0dc383be_7
        value_33 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_32, True)
        if value_33:
            value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "'preventExtensions' on proxy: trap returned truish but the proxy target is extensible", True)
        else:
            pass
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272612____52a37f41b4 = False
def fn_t2p_rt_core_ts_t2p_top_272612____52a37f41b4(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272612____52a37f41b4"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272612____52a37f41b4, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272612____52a37f41b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272612____52a37f41b4 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "pop", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273070____bd61417261 = False
def fn_t2p_rt_core_ts_t2p_top_273070____bd61417261(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273070____bd61417261"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273070____bd61417261, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273070____bd61417261:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_273070____bd61417261 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "forEach", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74 = False
def fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayLastIndexOf_207397___8373cbdaf5(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayLastIndexOf_207397___8373cbdaf5, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayLastIndexOf_207397___8373cbdaf5), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "lastIndexOf", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273523____3db4fd1202 = False
def fn_t2p_rt_core_ts_t2p_top_273523____3db4fd1202(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273523____3db4fd1202"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273523____3db4fd1202, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273523____3db4fd1202:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273523____3db4fd1202 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayIndexOf_206991____107d0a7243(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayIndexOf_206991____107d0a7243, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayIndexOf_206991____107d0a7243), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "indexOf", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274558____c8f9a84337 = False
def fn_t2p_rt_core_ts_t2p_top_274558____c8f9a84337(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274558____c8f9a84337"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274558____c8f9a84337, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274558____c8f9a84337:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274558____c8f9a84337 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringSlice_169547____502d977c1b(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringSlice_169547____502d977c1b, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringSlice_169547____502d977c1b), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "slice", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274754____c143ea388e = False
def fn_t2p_rt_core_ts_t2p_top_274754____c143ea388e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274754____c143ea388e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274754____c143ea388e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274754____c143ea388e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_274754____c143ea388e = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "trimStart", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275167____c00513037d = False
def fn_t2p_rt_core_ts_t2p_top_275167____c00513037d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275167____c00513037d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275167____c00513037d, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275167____c00513037d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_275167____c00513037d = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_eb829ee37b31.fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "split", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275214____048357f636 = False
def fn_t2p_rt_core_ts_t2p_top_275214____048357f636(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275214____048357f636"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275214____048357f636, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275214____048357f636:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275214____048357f636 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "replace", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayEntries_278172____a736349e5b = False
def fn_t2p_rt_core_ts_arrayEntries_278172____a736349e5b(state, local_t2p_l2453_b3eef3dbe4_0, local_t2p_l2454_9eb3b13c12_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayEntries_278172____a736349e5b"
    if not _by_value:
        local_t2p_l2453_b3eef3dbe4_0 = local_t2p_l2453_b3eef3dbe4_0._value if not local_t2p_l2453_b3eef3dbe4_0._state else local_t2p_l2453_b3eef3dbe4_0.get()
    global _linked_fn_t2p_rt_core_ts_arrayEntries_278172____a736349e5b, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_arrayEntries_278172____a736349e5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_arrayEntries_278172____a736349e5b = True
    try:
        value_3 = local_t2p_l2453_b3eef3dbe4_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b(state, value_3, True)
        value_5 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_b5f8a815a8
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_4, "array-entries", value_5, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb = False
def fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb(state, local_t2p_l2505_1c3aa28386_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb"
    if not _by_value:
        local_t2p_l2505_1c3aa28386_0 = local_t2p_l2505_1c3aa28386_0._value if not local_t2p_l2505_1c3aa28386_0._state else local_t2p_l2505_1c3aa28386_0.get()
    global _linked_fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb, unit_51fda80c043a, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb = True
    try:
        value_2 = local_t2p_l2505_1c3aa28386_0
        value_3 = value_2.tag
        value_4 = value_3 != 6
        if value_4:
            value_5 = local_t2p_l2505_1c3aa28386_0
            value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_5, True)
            return value_6
        else:
            pass
        value_7 = local_t2p_l2505_1c3aa28386_0
        if value_7.tag != 6:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
        local_t2p_l2506_34ed1a4d15_10 = value_10
        value_12 = local_t2p_l2506_34ed1a4d15_10
        value_13 = len(value_12.encode('utf-16-le')) // 2
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        value_16 = value_15 <= 128.0
        if value_16:
            value_17 = local_t2p_l2505_1c3aa28386_0
            if value_17.tag != 6:
                raise PortableFault(1, None)
            value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
            value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_18, True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l2506_34ed1a4d15_10
        value_21 = value_20.encode('utf-16-le')
        def value_22(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_23 = value_22(value_21)
        local_t2p_l2507_bb95c5d350_23 = _Cell(value_23)
        value_25 = local_t2p_l2507_bb95c5d350_23
        value_26 = value_25
        local_t2p_l2508_dd3d0ef52f_26 = value_26
        value_28 = local_t2p_l2508_dd3d0ef52f_26
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = 55.0
        if math.isnan(value_30):
            value_30 = 0
        elif math.isinf(value_30):
            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
        else:
            value_30 = int(value_30)
        value_31 = int(value_30) & ((1 << 64) - 1)
        if value_31 < 0 or value_31 >= len(value_29.cells):
            raise PortableFault(1, None)
        value_32 = value_29.cells[value_31]
        value_32 = value_32._value if not value_32._state else value_32.get()
        local_t2p_l2509_1ef07e09bb_32 = value_32
        value_34 = local_t2p_l2508_dd3d0ef52f_26
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = local_t2p_l2508_dd3d0ef52f_26
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36._value if not value_36._state else value_36.get()
        value_38 = len(value_37.cells)
        value_39 = int(value_38) & ((1 << 64) - 1)
        value_40 = float(value_39)
        value_41 = value_40 - 56.0
        value_42 = value_41
        if math.isnan(value_42):
            value_42 = 0
        elif math.isinf(value_42):
            value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
        else:
            value_42 = int(value_42)
        value_43 = int(value_42) & ((1 << 64) - 1)
        if value_43 < 0 or value_43 >= len(value_35.cells):
            raise PortableFault(1, None)
        value_44 = value_35.cells[value_43]
        value_44 = value_44._value if not value_44._state else value_44.get()
        local_t2p_l2510_bf52f78d02_44 = value_44
        value_46 = local_t2p_l2509_1ef07e09bb_32
        value_47 = value_46 >= 55296.0
        value_48 = value_47
        if value_47:
            value_49 = local_t2p_l2509_1ef07e09bb_32
            value_50 = value_49 <= 56319.0
            value_48 = value_50
        value_51 = value_48
        if not value_48:
            value_52 = local_t2p_l2510_bf52f78d02_44
            value_53 = value_52 >= 56320.0
            value_54 = value_53
            if value_53:
                value_55 = local_t2p_l2510_bf52f78d02_44
                value_56 = value_55 <= 57343.0
                value_54 = value_56
            value_51 = value_54
        if value_51:
            value_57 = local_t2p_l2505_1c3aa28386_0
            if value_57.tag != 6:
                raise PortableFault(1, None)
            value_58 = (value_57._payload[0] if type(value_57._payload) is tuple else value_57._payload[0].get())
            value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_58, True)
            return value_59
        else:
            pass
        value_60 = local_t2p_l2508_dd3d0ef52f_26
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = 0.0
        if math.isnan(value_62):
            value_62 = 0
        elif math.isinf(value_62):
            value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
        else:
            value_62 = int(value_62)
        value_63 = int(value_62) & ((1 << 64) - 1)
        value_64 = 56.0
        if math.isnan(value_64):
            value_64 = 0
        elif math.isinf(value_64):
            value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
        else:
            value_64 = int(value_64)
        value_65 = int(value_64) & ((1 << 64) - 1)
        if value_63 < 0 or value_65 < value_63 or value_65 > len(value_61.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_66 = bytearray()
        for value_67 in range(value_63, value_65):
            value_68 = value_61.cells[value_67]
            value_68 = value_68._value if not value_68._state else value_68.get()
            if not (0 <= value_68 <= 65535) or int(value_68) != value_68:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_69 = int(value_68)
            value_66.append(value_69 & 255)
            value_66.append(value_69 >> 8)
        try:
            value_70 = value_66.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_71 = "Symbol(" + value_70
        value_72 = value_71 + "...<omitted>..."
        value_73 = local_t2p_l2508_dd3d0ef52f_26
        if value_73 is None:
            raise PortableFault(1, None)
        value_74 = value_73._value if not value_73._state else value_73.get()
        value_75 = local_t2p_l2508_dd3d0ef52f_26
        if value_75 is None:
            raise PortableFault(1, None)
        value_76 = value_75._value if not value_75._state else value_75.get()
        value_77 = len(value_76.cells)
        value_78 = int(value_77) & ((1 << 64) - 1)
        value_79 = float(value_78)
        value_80 = value_79 - 56.0
        value_81 = value_80
        if math.isnan(value_81):
            value_81 = 0
        elif math.isinf(value_81):
            value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
        else:
            value_81 = int(value_81)
        value_82 = int(value_81) & ((1 << 64) - 1)
        value_83 = local_t2p_l2508_dd3d0ef52f_26
        if value_83 is None:
            raise PortableFault(1, None)
        value_84 = value_83._value if not value_83._state else value_83.get()
        value_85 = len(value_84.cells)
        value_86 = int(value_85) & ((1 << 64) - 1)
        value_87 = float(value_86)
        value_88 = value_87
        if math.isnan(value_88):
            value_88 = 0
        elif math.isinf(value_88):
            value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
        else:
            value_88 = int(value_88)
        value_89 = int(value_88) & ((1 << 64) - 1)
        if value_82 < 0 or value_89 < value_82 or value_89 > len(value_74.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_90 = bytearray()
        for value_91 in range(value_82, value_89):
            value_92 = value_74.cells[value_91]
            value_92 = value_92._value if not value_92._state else value_92.get()
            if not (0 <= value_92 <= 65535) or int(value_92) != value_92:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_93 = int(value_92)
            value_90.append(value_93 & 255)
            value_90.append(value_93 >> 8)
        try:
            value_94 = value_90.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_95 = value_72 + value_94
        value_96 = value_95 + ")"
        return value_96
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setData_288620____17f18fa49d = False
def fn_t2p_rt_core_ts_setData_288620____17f18fa49d(state, local_t2p_l2525_1a196fdb1e_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_setData_288620____17f18fa49d"
    if not _by_value:
        local_t2p_l2525_1a196fdb1e_0 = local_t2p_l2525_1a196fdb1e_0._value if not local_t2p_l2525_1a196fdb1e_0._state else local_t2p_l2525_1a196fdb1e_0.get()
    global _linked_fn_t2p_rt_core_ts_setData_288620____17f18fa49d, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_setData_288620____17f18fa49d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_setData_288620____17f18fa49d = True
    try:
        value_2 = local_t2p_l2525_1a196fdb1e_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        if value_4:
            value_5 = local_t2p_l2525_1a196fdb1e_0
            if value_5.tag != 7:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
            value_9 = _storage._copy_f170232bf178d6(value_8, False)
            local_t2p_l2526_f13d5c309f_9 = value_9
            value_11 = local_t2p_l2526_f13d5c309f_9
            value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
            value_13 = value_12 == 18
            if value_13:
                value_14 = local_t2p_l2526_f13d5c309f_9
                if value_14.tag != 18:
                    raise PortableFault(1, None)
                value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
                return value_15
            else:
                pass
            value_16 = local_t2p_l2526_f13d5c309f_9
            value_17 = _storage._read_tag_f170232bf178d6(value_16, None)
            value_18 = value_17 == 17
            if value_18:
                value_19 = local_t2p_l2526_f13d5c309f_9
                if value_19.tag != 17:
                    raise PortableFault(1, None)
                value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
                return value_20
            else:
                pass
        else:
            pass
        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "not a Map or Set", True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_newEntries_303749____42251fbd17(state)
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b = False
def fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, local_t2p_l2544_88d7b321d3_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b"
    if not _by_value:
        local_t2p_l2544_88d7b321d3_0 = local_t2p_l2544_88d7b321d3_0._value if not local_t2p_l2544_88d7b321d3_0._state else local_t2p_l2544_88d7b321d3_0.get()
    global _linked_fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b = True
    try:
        value_2 = local_t2p_l2544_88d7b321d3_0
        value_3 = value_2.tag
        value_4 = value_3 == 6
        if value_4:
            value_5 = local_t2p_l2544_88d7b321d3_0
            if value_5.tag != 6:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_6, True)
            return value_7
        else:
            pass
        value_8 = local_t2p_l2544_88d7b321d3_0
        value_9 = value_8.tag
        value_10 = value_9 != 7
        if value_10:
            value_11 = local_t2p_l2544_88d7b321d3_0
            value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_11, True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l2544_88d7b321d3_0
        if value_13.tag != 7:
            raise PortableFault(1, None)
        value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
        value_17 = _storage._copy_f170232bf178d6(value_16, False)
        local_t2p_l2545_8807af011f_17 = value_17
        value_19 = local_t2p_l2545_8807af011f_17
        value_20 = _storage._read_tag_f170232bf178d6(value_19, None)
        value_21 = value_20 == 3
        if value_21:
            return "[object Array]"
        else:
            pass
        value_22 = local_t2p_l2545_8807af011f_17
        value_23 = _storage._read_tag_f170232bf178d6(value_22, None)
        value_24 = value_23 == 19
        if value_24:
            return "#<WeakMap>"
        else:
            pass
        value_25 = local_t2p_l2545_8807af011f_17
        value_26 = _storage._read_tag_f170232bf178d6(value_25, None)
        value_27 = value_26 == 20
        if value_27:
            return "#<WeakSet>"
        else:
            pass
        value_28 = local_t2p_l2545_8807af011f_17
        value_29 = _storage._read_tag_f170232bf178d6(value_28, None)
        value_30 = value_29 == 17
        if value_30:
            return "#<Map>"
        else:
            pass
        value_31 = local_t2p_l2545_8807af011f_17
        value_32 = _storage._read_tag_f170232bf178d6(value_31, None)
        value_33 = value_32 == 18
        if value_33:
            return "#<Set>"
        else:
            pass
        value_34 = local_t2p_l2545_8807af011f_17
        value_35 = _storage._read_tag_f170232bf178d6(value_34, None)
        value_36 = value_35 == 5
        value_37 = value_36
        if value_36:
            value_38 = local_t2p_l2545_8807af011f_17
            if value_38.tag != 5:
                raise PortableFault(1, None)
            value_39 = (value_38._payload[3] if type(value_38._payload) is tuple else value_38._payload[3].get())
            value_40 = len(value_39.encode('utf-16-le')) // 2
            value_41 = int(value_40) & ((1 << 64) - 1)
            value_42 = float(value_41)
            value_43 = value_42 <= 100.0
            value_37 = value_43
        if value_37:
            value_44 = local_t2p_l2545_8807af011f_17
            if value_44.tag != 5:
                raise PortableFault(1, None)
            value_45 = (value_44._payload[3] if type(value_44._payload) is tuple else value_44._payload[3].get())
            return value_45
        else:
            pass
        value_46 = local_t2p_l2545_8807af011f_17
        value_47 = _storage._read_tag_f170232bf178d6(value_46, None)
        value_48 = value_47 == 9
        if value_48:
            value_49 = local_t2p_l2545_8807af011f_17
            if value_49.tag != 9:
                raise PortableFault(1, None)
            value_50 = (value_49._payload[0] if type(value_49._payload) is tuple else value_49._payload[0].get())
            value_51 = value_50 + "() { [native code] }"
            value_52 = "function " + value_51
            return value_52
        else:
            pass
        value_53 = local_t2p_l2545_8807af011f_17
        value_54 = _storage._read_tag_f170232bf178d6(value_53, None)
        value_55 = value_54 == 10
        if value_55:
            value_56 = local_t2p_l2545_8807af011f_17
            if value_56.tag != 10:
                raise PortableFault(1, None)
            value_57 = (value_56._payload[0] if type(value_56._payload) is tuple else value_56._payload[0].get())
            value_58 = value_57 + "() { [native code] }"
            value_59 = "function " + value_58
            return value_59
        else:
            pass
        value_60 = local_t2p_l2545_8807af011f_17
        value_61 = _storage._read_tag_f170232bf178d6(value_60, None)
        value_62 = value_61 == 0
        if value_62:
            value_63 = local_t2p_l2544_88d7b321d3_0
            if value_63.tag != 7:
                raise PortableFault(1, None)
            value_64 = (value_63._payload[0] if type(value_63._payload) is tuple else value_63._payload[0].get())
            if value_64 is None:
                raise PortableFault(1, None)
            value_65 = value_64._value if not value_64._state else value_64.get()
            value_66 = (value_65._fields[8].get() if value_65._addressed & (1 << 8) else value_65._fields[8])
            value_67 = value_66 == "WeakMap"
            value_68 = value_67
            if not value_67:
                value_69 = local_t2p_l2544_88d7b321d3_0
                if value_69.tag != 7:
                    raise PortableFault(1, None)
                value_70 = (value_69._payload[0] if type(value_69._payload) is tuple else value_69._payload[0].get())
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70._value if not value_70._state else value_70.get()
                value_72 = (value_71._fields[8].get() if value_71._addressed & (1 << 8) else value_71._fields[8])
                value_73 = value_72 == "WeakSet"
                value_68 = value_73
            if value_68:
                value_74 = local_t2p_l2544_88d7b321d3_0
                if value_74.tag != 7:
                    raise PortableFault(1, None)
                value_75 = (value_74._payload[0] if type(value_74._payload) is tuple else value_74._payload[0].get())
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75._value if not value_75._state else value_75.get()
                value_77 = (value_76._fields[8].get() if value_76._addressed & (1 << 8) else value_76._fields[8])
                value_78 = "#<" + value_77
                value_79 = value_78 + ">"
                return value_79
            else:
                pass
            value_80 = local_t2p_l2544_88d7b321d3_0
            if value_80.tag != 7:
                raise PortableFault(1, None)
            value_81 = (value_80._payload[0] if type(value_80._payload) is tuple else value_80._payload[0].get())
            value_82 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_81, "toString", True)
            value_83 = value_82 >= 0.0
            value_84 = value_83
            if not value_83:
                value_85 = local_t2p_l2544_88d7b321d3_0
                if value_85.tag != 7:
                    raise PortableFault(1, None)
                value_86 = (value_85._payload[0] if type(value_85._payload) is tuple else value_85._payload[0].get())
                value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_86, True)
                value_88 = value_87.tag
                value_89 = value_88 == 1
                value_84 = value_89
            if value_84:
                return "[object Object]"
            else:
                pass
            value_90 = local_t2p_l2544_88d7b321d3_0
            if value_90.tag != 7:
                raise PortableFault(1, None)
            value_91 = (value_90._payload[0] if type(value_90._payload) is tuple else value_90._payload[0].get())
            value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_91, True)
            value_93 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
            value_93 = value_93._value if not value_93._state else value_93.get()
            value_94 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_93, True)
            value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_92, value_94, True)
            if value_95:
                return "#<Object>"
            else:
                pass
        else:
            pass
        value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: weak collection diagnostics need side-effect-free inspection for this object kind", True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30 = False
def fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30(state, local_t2p_l2558_a8d147778b_0, local_t2p_l2559_02f5992d46_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30"
    if not _by_value:
        local_t2p_l2558_a8d147778b_0 = local_t2p_l2558_a8d147778b_0._value if not local_t2p_l2558_a8d147778b_0._state else local_t2p_l2558_a8d147778b_0.get()
    global _linked_fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30 = True
    try:
        value_3 = local_t2p_l2558_a8d147778b_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        value_6 = value_5
        if not value_5:
            value_7 = state.global_t2p_rt_core_ts_weakRefTargets_294036____7059116e4b
            value_7 = value_7._value if not value_7._state else value_7.get()
            value_8 = local_t2p_l2558_a8d147778b_0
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
            value_12 = local_t2p_l2558_a8d147778b_0
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6(state, "WeakRef", "deref", value_12, True)
            return value_13
        else:
            pass
        value_14 = state.global_t2p_rt_core_ts_weakRefTargets_294036____7059116e4b
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = local_t2p_l2558_a8d147778b_0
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
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_collectionNext_298068____86bf5ffff3 = False
def fn_t2p_rt_core_ts_collectionNext_298068____86bf5ffff3(state, local_t2p_l2594_ea5c1a321f_0, local_t2p_l2595_59b0245e7d_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_collectionNext_298068____86bf5ffff3"
    if not _by_value:
        local_t2p_l2594_ea5c1a321f_0 = local_t2p_l2594_ea5c1a321f_0._value if not local_t2p_l2594_ea5c1a321f_0._state else local_t2p_l2594_ea5c1a321f_0.get()
        local_t2p_l2595_59b0245e7d_1 = local_t2p_l2595_59b0245e7d_1._value if not local_t2p_l2595_59b0245e7d_1._state else local_t2p_l2595_59b0245e7d_1.get()
    global _linked_fn_t2p_rt_core_ts_collectionNext_298068____86bf5ffff3, unit_4d89f1d7a209, unit_8bbb157562b1, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_collectionNext_298068____86bf5ffff3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_collectionNext_298068____86bf5ffff3 = True
    try:
        value_3 = local_t2p_l2594_ea5c1a321f_0
        value_4 = value_3.tag
        value_5 = value_4 == 7
        if value_5:
            value_6 = local_t2p_l2594_ea5c1a321f_0
            if value_6.tag != 7:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
            value_10 = _storage._copy_f170232bf178d6(value_9, False)
            local_t2p_l2596_227c040324_10 = value_10
            value_12 = local_t2p_l2596_227c040324_10
            value_13 = _storage._read_tag_f170232bf178d6(value_12, None)
            value_14 = value_13 == 26
            value_15 = value_14
            if value_14:
                value_16 = local_t2p_l2596_227c040324_10
                if value_16.tag != 26:
                    raise PortableFault(1, None)
                value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_19, True)
                value_21 = not (value_20)
                value_15 = value_21
            if value_15:
                value_22 = local_t2p_l2596_227c040324_10
                if value_22.tag != 26:
                    raise PortableFault(1, None)
                value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                local_t2p_l2597_9d3a32059e_25 = value_25
                value_27 = None
                try:
                    value_29 = local_t2p_l2596_227c040324_10
                    if value_29.tag != 26:
                        raise PortableFault(1, None)
                    value_30 = (value_29._payload[0] if type(value_29._payload) is tuple else value_29._payload[0].get())
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_28 = value_31
                except PortableFault as value_32:
                    value_27 = value_32
                    value_28 = None
                if value_27 is not None:
                    raise value_27
                value_28._cell(3).value = True
                value_33 = local_t2p_l2597_9d3a32059e_25
                value_34 = value_33.tag
                value_35 = value_34 == 3
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l2597_9d3a32059e_25
                    value_38 = value_37.tag
                    value_39 = value_38 == 2
                    value_36 = value_39
                value_40 = value_36
                if not value_36:
                    value_41 = local_t2p_l2597_9d3a32059e_25
                    value_42 = value_41.tag
                    value_43 = value_42 == 4
                    value_40 = value_43
                if value_40:
                    value_45 = local_t2p_l2597_9d3a32059e_25
                    value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_45, True)
                    value_47 = value_46 + " "
                    value_48 = local_t2p_l2597_9d3a32059e_25
                    value_49 = fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_48, True)
                    value_50 = value_47 + value_49
                    value_44 = value_50
                else:
                    value_51 = local_t2p_l2597_9d3a32059e_25
                    value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_51, True)
                    value_44 = value_52
                local_t2p_l2598_5110a52ad7_52 = value_44
                value_54 = local_t2p_l2598_5110a52ad7_52
                value_55 = value_54 + " is not a function"
                value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_55, True)
                value_57 = -(1.0)
                return value_57
            else:
                pass
        else:
            pass
        value_58 = local_t2p_l2594_ea5c1a321f_0
        value_59 = local_t2p_l2595_59b0245e7d_1
        value_60 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_58, value_59, True)
        return value_60
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f = False
def fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f(state, local_t2p_l2609_de61bbf02c_0, local_t2p_l2610_fca7191765_1, local_t2p_l2611_006dd8deff_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f"
    if not _by_value:
        local_t2p_l2609_de61bbf02c_0 = local_t2p_l2609_de61bbf02c_0._value if not local_t2p_l2609_de61bbf02c_0._state else local_t2p_l2609_de61bbf02c_0.get()
        local_t2p_l2610_fca7191765_1 = local_t2p_l2610_fca7191765_1._value if not local_t2p_l2610_fca7191765_1._state else local_t2p_l2610_fca7191765_1.get()
        local_t2p_l2611_006dd8deff_2 = local_t2p_l2611_006dd8deff_2._value if not local_t2p_l2611_006dd8deff_2._state else local_t2p_l2611_006dd8deff_2.get()
    global _linked_fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f = True
    try:
        value_4 = local_t2p_l2610_fca7191765_1
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, 0.0, True)
        local_t2p_l2612_d68874409b_5 = value_5
        value_7 = local_t2p_l2612_d68874409b_5
        value_8 = value_7.tag
        value_9 = value_8 == 0
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l2612_d68874409b_5
            value_12 = value_11.tag
            value_13 = value_12 == 1
            value_10 = value_13
        if value_10:
            value_14 = local_t2p_l2609_de61bbf02c_0
            raise _Return(value_14)
        else:
            pass
        value_15 = local_t2p_l2611_006dd8deff_2
        if value_15:
            value_16 = "add"
        else:
            value_16 = "set"
        local_t2p_l2613_c60f8bb757_16 = value_16
        value_18 = local_t2p_l2609_de61bbf02c_0
        value_19 = local_t2p_l2613_c60f8bb757_16
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, value_19, True)
        local_t2p_l2614_64b6db43fa_20 = value_20
        value_22 = local_t2p_l2614_64b6db43fa_20
        value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_22, True)
        value_24 = not (value_23)
        if value_24:
            value_25 = local_t2p_l2614_64b6db43fa_20
            value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_collectionAdderDiagnostic_0dc2c8bab2(state, value_25, True)
            value_27 = value_26 + "' returned for property '"
            value_28 = "'" + value_27
            value_29 = local_t2p_l2613_c60f8bb757_16
            value_30 = value_29 + "' of object '"
            value_31 = local_t2p_l2609_de61bbf02c_0
            value_32 = fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_31, True)
            value_33 = value_32 + "' is not a function"
            value_34 = value_30 + value_33
            value_35 = value_28 + value_34
            value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_35, True)
            raise _Return(value_36)
        else:
            pass
        value_37 = local_t2p_l2612_d68874409b_5
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_collectionIteration_29762_3d0a5832c4(state, value_37, True)
        local_t2p_l2615_2f658c6c21_38 = value_38
        value_40 = None
        try:
            try:
                value_42 = local_t2p_l2615_2f658c6c21_38
                value_43 = fn_t2p_rt_core_ts_collectionNext_298068____86bf5ffff3(state, value_42, 0.0, True)
                local_t2p_l2616_97124c5666_43 = value_43
                while True:
                    value_45 = local_t2p_l2616_97124c5666_43
                    value_46 = value_45 >= 0.0
                    value_47 = value_46
                    if not value_47:
                        break
                    try:
                        value_48 = local_t2p_l2615_2f658c6c21_38
                        value_49 = local_t2p_l2616_97124c5666_43
                        value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_48, value_49, True)
                        local_t2p_l2617_1742403929_50 = value_50
                        value_52 = local_t2p_l2611_006dd8deff_2
                        if value_52:
                            def value_53():
                                nonlocal local_t2p_l2609_de61bbf02c_0, local_t2p_l2610_fca7191765_1, local_t2p_l2611_006dd8deff_2, local_t2p_l2613_c60f8bb757_16, local_t2p_l2616_97124c5666_43
                                value_54 = local_t2p_l2614_64b6db43fa_20
                                value_55 = local_t2p_l2609_de61bbf02c_0
                                value_56 = local_t2p_l2617_1742403929_50
                                value_57 = _Cell(value_56)
                                value_58 = _Vector([value_57], 1)
                                local_t2p_l2618_c3eb5c4157_58 = _Cell(value_58)
                                value_60 = local_t2p_l2618_c3eb5c4157_58
                                value_61 = value_60
                                value_62 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_54, value_55, value_61, True)
                            value_53()
                        else:
                            def value_63():
                                nonlocal local_t2p_l2609_de61bbf02c_0, local_t2p_l2610_fca7191765_1, local_t2p_l2611_006dd8deff_2, local_t2p_l2613_c60f8bb757_16, local_t2p_l2616_97124c5666_43
                                value_64 = local_t2p_l2617_1742403929_50
                                value_65 = value_64.tag
                                value_66 = value_65 != 7
                                if value_66:
                                    value_67 = local_t2p_l2617_1742403929_50
                                    value_68 = fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_67, True)
                                    value_69 = value_68 + " is not an entry object"
                                    value_70 = "Iterator value " + value_69
                                    value_71 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_70, True)
                                    raise _Return(value_71)
                                else:
                                    pass
                                value_72 = local_t2p_l2617_1742403929_50
                                value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, "0", True)
                                local_t2p_l2619_66cc41cc57_73 = value_73
                                value_75 = local_t2p_l2617_1742403929_50
                                value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_75, "1", True)
                                local_t2p_l2620_8127273fb5_76 = value_76
                                value_78 = local_t2p_l2614_64b6db43fa_20
                                value_79 = local_t2p_l2609_de61bbf02c_0
                                value_80 = local_t2p_l2619_66cc41cc57_73
                                value_81 = _Cell(value_80)
                                value_82 = local_t2p_l2620_8127273fb5_76
                                value_83 = _Cell(value_82)
                                value_84 = _Vector([value_81, value_83], 2)
                                local_t2p_l2621_c967de8961_84 = _Cell(value_84)
                                value_86 = local_t2p_l2621_c967de8961_84
                                value_87 = value_86
                                value_88 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_78, value_79, value_87, True)
                            value_63()
                        value_89 = local_t2p_l2615_2f658c6c21_38
                        value_90 = local_t2p_l2616_97124c5666_43
                        value_91 = value_90 + 1.0
                        value_92 = fn_t2p_rt_core_ts_collectionNext_298068____86bf5ffff3(state, value_89, value_91, True)
                        local_t2p_l2616_97124c5666_43 = value_92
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
            except _Thrown as value_41:
                if value_41.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l2622_3b5bba7ef5_92 = _Cell(value_41.value)
                    value_94 = None
                    try:
                        try:
                            def value_96():
                                nonlocal local_t2p_l2609_de61bbf02c_0, local_t2p_l2610_fca7191765_1, local_t2p_l2611_006dd8deff_2, local_t2p_l2613_c60f8bb757_16
                                value_97 = local_t2p_l2615_2f658c6c21_38
                                value_98 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_97, True)
                            value_96()
                        except _Thrown as value_95:
                            if value_95.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l2623_4d66d539eb_98 = _Cell(value_95.value)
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
                    value_100 = local_t2p_l2622_3b5bba7ef5_92._value if not local_t2p_l2622_3b5bba7ef5_92._state else local_t2p_l2622_3b5bba7ef5_92.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_100, True)
                else:
                    raise
        except BaseException as value_41:
            value_40 = value_41
        if not isinstance(value_40, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_40):
                    pass
            except BaseException as value_41:
                value_40 = value_41
        if value_40 is not None:
            raise value_40
        value_101 = local_t2p_l2609_de61bbf02c_0
        raise _Return(value_101)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsContinuationFrameHas_30_68a6b4a727 = False
def fn_t2p_rt_core_ts_jsContinuationFrameHas_30_68a6b4a727(state, local_t2p_l2687_833913b5b0_0, local_t2p_l2688_9dd6769180_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsContinuationFrameHas_30_68a6b4a727"
    if not _by_value:
        local_t2p_l2687_833913b5b0_0 = local_t2p_l2687_833913b5b0_0._value if not local_t2p_l2687_833913b5b0_0._state else local_t2p_l2687_833913b5b0_0.get()
        local_t2p_l2688_9dd6769180_1 = local_t2p_l2688_9dd6769180_1._value if not local_t2p_l2688_9dd6769180_1._state else local_t2p_l2688_9dd6769180_1.get()
    global _linked_fn_t2p_rt_core_ts_jsContinuationFrameHas_30_68a6b4a727, unit_73e301235121, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsContinuationFrameHas_30_68a6b4a727:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsContinuationFrameHas_30_68a6b4a727 = True
    try:
        value_3 = local_t2p_l2687_833913b5b0_0
        value_4 = value_3.tag
        value_5 = value_4 != 0
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l2687_833913b5b0_0
            value_8 = unit_73e301235121.fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5(state, value_7, True)
            value_9 = local_t2p_l2688_9dd6769180_1
            value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898(state, value_8, value_9, True)
            value_11 = value_10 >= 0.0
            value_6 = value_11
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mapGet_309866____156d056575 = False
def fn_t2p_rt_core_ts_mapGet_309866____156d056575(state, local_t2p_l2701_0416e5801a_0, local_t2p_l2702_74a5f46753_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mapGet_309866____156d056575"
    if not _by_value:
        local_t2p_l2701_0416e5801a_0 = local_t2p_l2701_0416e5801a_0._value if not local_t2p_l2701_0416e5801a_0._state else local_t2p_l2701_0416e5801a_0.get()
        local_t2p_l2702_74a5f46753_1 = local_t2p_l2702_74a5f46753_1._value if not local_t2p_l2702_74a5f46753_1._state else local_t2p_l2702_74a5f46753_1.get()
    global _linked_fn_t2p_rt_core_ts_mapGet_309866____156d056575, unit_51fda80c043a, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapGet_309866____156d056575:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapGet_309866____156d056575 = True
    try:
        value_3 = local_t2p_l2701_0416e5801a_0
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_3, "get", True)
        local_t2p_l2703_35e1611b86_4 = value_4
        value_6 = local_t2p_l2703_35e1611b86_4
        value_7 = local_t2p_l2702_74a5f46753_1
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898(state, value_6, value_8, True)
        local_t2p_l2704_e3d5486f4a_9 = value_9
        value_11 = local_t2p_l2704_e3d5486f4a_9
        value_12 = value_11 >= 0.0
        if value_12:
            value_14 = local_t2p_l2703_35e1611b86_4
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = local_t2p_l2704_e3d5486f4a_9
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
            value_13 = value_21
        else:
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_13 = value_22
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_enumerationSeen_318782____6dc0732319(state, local_t2p_l2786_55dffeaa26_0, local_t2p_l2787_f079a6e465_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_enumerationSeen_318782____6dc0732319"
    if not _by_value:
        local_t2p_l2786_55dffeaa26_0 = local_t2p_l2786_55dffeaa26_0._value if not local_t2p_l2786_55dffeaa26_0._state else local_t2p_l2786_55dffeaa26_0.get()
        local_t2p_l2787_f079a6e465_1 = local_t2p_l2787_f079a6e465_1._value if not local_t2p_l2787_f079a6e465_1._state else local_t2p_l2787_f079a6e465_1.get()
    try:
        local_t2p_l2788_78c6117885_2 = 0.0
        while True:
            value_4 = local_t2p_l2788_78c6117885_2
            value_5 = local_t2p_l2786_55dffeaa26_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = len(value_6.cells)
            value_8 = int(value_7) & ((1 << 64) - 1)
            value_9 = float(value_8)
            value_10 = value_4 < value_9
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l2786_55dffeaa26_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = local_t2p_l2788_78c6117885_2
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
                value_17 = value_13.cells[value_16]
                value_17 = value_17._value if not value_17._state else value_17.get()
                value_18 = local_t2p_l2787_f079a6e465_1
                value_19 = value_17 == value_18
                if value_19:
                    return True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_20 = local_t2p_l2788_78c6117885_2
                value_21 = value_20 + 1.0
                local_t2p_l2788_78c6117885_2 = value_21
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917 = False
def fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917(state, local_t2p_l2848_528ff7f745_0, local_t2p_l2849_08d6962231_1, local_t2p_l2850_d0c9530586_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917"
    if not _by_value:
        local_t2p_l2848_528ff7f745_0 = local_t2p_l2848_528ff7f745_0._value if not local_t2p_l2848_528ff7f745_0._state else local_t2p_l2848_528ff7f745_0.get()
        local_t2p_l2849_08d6962231_1 = local_t2p_l2849_08d6962231_1._value if not local_t2p_l2849_08d6962231_1._state else local_t2p_l2849_08d6962231_1.get()
        local_t2p_l2850_d0c9530586_2 = local_t2p_l2850_d0c9530586_2._value if not local_t2p_l2850_d0c9530586_2._state else local_t2p_l2850_d0c9530586_2.get()
    global _linked_fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917 = True
    try:
        value_4 = local_t2p_l2848_528ff7f745_0
        value_5 = local_t2p_l2849_08d6962231_1
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = local_t2p_l2850_d0c9530586_2
        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f(state, value_4, value_7, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsUpdateKeyMode_359356____134833bd6c = False
def fn_t2p_rt_core_ts_jsUpdateKeyMode_359356____134833bd6c(state, local_t2p_l3140_e1b1d42ad3_0, local_t2p_l3141_d6bdd36336_1, local_t2p_l3142_26e6b42e41_2, local_t2p_l3143_0c6658a7c8_3, local_t2p_l3144_61af49c519_4, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsUpdateKeyMode_359356____134833bd6c"
    if not _by_value:
        local_t2p_l3140_e1b1d42ad3_0 = local_t2p_l3140_e1b1d42ad3_0._value if not local_t2p_l3140_e1b1d42ad3_0._state else local_t2p_l3140_e1b1d42ad3_0.get()
        local_t2p_l3141_d6bdd36336_1 = local_t2p_l3141_d6bdd36336_1._value if not local_t2p_l3141_d6bdd36336_1._state else local_t2p_l3141_d6bdd36336_1.get()
        local_t2p_l3142_26e6b42e41_2 = local_t2p_l3142_26e6b42e41_2._value if not local_t2p_l3142_26e6b42e41_2._state else local_t2p_l3142_26e6b42e41_2.get()
        local_t2p_l3143_0c6658a7c8_3 = local_t2p_l3143_0c6658a7c8_3._value if not local_t2p_l3143_0c6658a7c8_3._state else local_t2p_l3143_0c6658a7c8_3.get()
        local_t2p_l3144_61af49c519_4 = local_t2p_l3144_61af49c519_4._value if not local_t2p_l3144_61af49c519_4._state else local_t2p_l3144_61af49c519_4.get()
    global _linked_fn_t2p_rt_core_ts_jsUpdateKeyMode_359356____134833bd6c, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsUpdateKeyMode_359356____134833bd6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsUpdateKeyMode_359356____134833bd6c = True
    try:
        value_6 = local_t2p_l3140_e1b1d42ad3_0
        value_7 = local_t2p_l3141_d6bdd36336_1
        value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_6, value_7, True)
        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_8, True)
        local_t2p_l3145_8fe8ab4370_9 = value_9
        value_11 = local_t2p_l3145_8fe8ab4370_9
        value_12 = value_11.tag
        value_13 = value_12 == 8
        if value_13:
            value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: ++/-- of a BigInt property through this update form is not translated yet", True)
        else:
            pass
        value_15 = local_t2p_l3145_8fe8ab4370_9
        value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_15, True)
        local_t2p_l3146_dd96ffb509_16 = value_16
        value_18 = local_t2p_l3146_dd96ffb509_16
        value_19 = local_t2p_l3142_26e6b42e41_2
        value_20 = value_18 + value_19
        local_t2p_l3147_4b245c88ca_20 = value_20
        value_22 = local_t2p_l3140_e1b1d42ad3_0
        value_23 = local_t2p_l3141_d6bdd36336_1
        value_24 = local_t2p_l3147_4b245c88ca_20
        value_25 = value_24
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
        value_27 = local_t2p_l3144_61af49c519_4
        value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_22, value_23, value_26, value_27, True)
        value_29 = local_t2p_l3143_0c6658a7c8_3
        if value_29:
            value_31 = local_t2p_l3146_dd96ffb509_16
            value_30 = value_31
        else:
            value_32 = local_t2p_l3147_4b245c88ca_20
            value_30 = value_32
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00 = False
def fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00(state, local_t2p_l3224_f2e56703c3_0, local_t2p_l3225_46a14e70c9_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00"
    if not _by_value:
        local_t2p_l3224_f2e56703c3_0 = local_t2p_l3224_f2e56703c3_0._value if not local_t2p_l3224_f2e56703c3_0._state else local_t2p_l3224_f2e56703c3_0.get()
        local_t2p_l3225_46a14e70c9_1 = local_t2p_l3225_46a14e70c9_1._value if not local_t2p_l3225_46a14e70c9_1._state else local_t2p_l3225_46a14e70c9_1.get()
    global _linked_fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00 = True
    try:
        value_3 = local_t2p_l3224_f2e56703c3_0
        value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, value_3, True)
        value_5 = not (value_4)
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l3225_46a14e70c9_1
            value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, value_7, True)
            value_9 = not (value_8)
            value_6 = value_9
        if value_6:
            value_10 = local_t2p_l3224_f2e56703c3_0
            value_11 = local_t2p_l3225_46a14e70c9_1
            value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698(state, "Rem", value_10, value_11, True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l3224_f2e56703c3_0
        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_13, True)
        value_15 = local_t2p_l3225_46a14e70c9_1
        value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_15, True)
        if value_16 == 0.0:
            value_17 = float('nan')
        else:
            try:
                value_17 = math.fmod(value_14, value_16)
            except ValueError:
                value_17 = float('nan')
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_isDecimalLiteral_373266___0686f03ad5 = False
def fn_t2p_rt_core_ts_isDecimalLiteral_373266___0686f03ad5(state, local_t2p_l3242_1bd6788164_0, local_t2p_l3243_a3f2d213e8_1, local_t2p_l3244_26532435f3_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isDecimalLiteral_373266___0686f03ad5"
    if not _by_value:
        local_t2p_l3242_1bd6788164_0 = local_t2p_l3242_1bd6788164_0._value if not local_t2p_l3242_1bd6788164_0._state else local_t2p_l3242_1bd6788164_0.get()
        local_t2p_l3243_a3f2d213e8_1 = local_t2p_l3243_a3f2d213e8_1._value if not local_t2p_l3243_a3f2d213e8_1._state else local_t2p_l3243_a3f2d213e8_1.get()
        local_t2p_l3244_26532435f3_2 = local_t2p_l3244_26532435f3_2._value if not local_t2p_l3244_26532435f3_2._state else local_t2p_l3244_26532435f3_2.get()
    global _linked_fn_t2p_rt_core_ts_isDecimalLiteral_373266___0686f03ad5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_isDecimalLiteral_373266___0686f03ad5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_isDecimalLiteral_373266___0686f03ad5 = True
    try:
        value_4 = local_t2p_l3243_a3f2d213e8_1
        local_t2p_l3245_dbf40dde5a_4 = value_4
        value_6 = local_t2p_l3245_dbf40dde5a_4
        value_7 = local_t2p_l3244_26532435f3_2
        value_8 = value_6 < value_7
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l3242_1bd6788164_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = local_t2p_l3245_dbf40dde5a_4
            value_13 = value_12
            if math.isnan(value_13):
                value_13 = 0
            elif math.isinf(value_13):
                value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
            else:
                value_13 = int(value_13)
            value_14 = int(value_13) & ((1 << 64) - 1)
            if value_14 < 0 or value_14 >= len(value_11.cells):
                raise PortableFault(1, None)
            value_15 = value_11.cells[value_14]
            value_15 = value_15._value if not value_15._state else value_15.get()
            value_16 = value_15 == 43.0
            value_17 = value_16
            if not value_16:
                value_18 = local_t2p_l3242_1bd6788164_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l3245_dbf40dde5a_4
                value_21 = value_20
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                if value_22 < 0 or value_22 >= len(value_19.cells):
                    raise PortableFault(1, None)
                value_23 = value_19.cells[value_22]
                value_23 = value_23._value if not value_23._state else value_23.get()
                value_24 = value_23 == 45.0
                value_17 = value_24
            value_9 = value_17
        if value_9:
            value_25 = local_t2p_l3245_dbf40dde5a_4
            value_26 = value_25 + 1.0
            local_t2p_l3245_dbf40dde5a_4 = value_26
        else:
            pass
        value_27 = local_t2p_l3245_dbf40dde5a_4
        local_t2p_l3246_930081bc08_27 = value_27
        while True:
            value_29 = local_t2p_l3245_dbf40dde5a_4
            value_30 = local_t2p_l3244_26532435f3_2
            value_31 = value_29 < value_30
            value_32 = value_31
            if value_31:
                value_33 = local_t2p_l3242_1bd6788164_0
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = local_t2p_l3245_dbf40dde5a_4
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
                value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_isDigitUnit_373929____0ece5d431c(state, value_38, True)
                value_32 = value_39
            value_40 = value_32
            if not value_40:
                break
            try:
                value_41 = local_t2p_l3245_dbf40dde5a_4
                value_42 = value_41 + 1.0
                local_t2p_l3245_dbf40dde5a_4 = value_42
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
        value_43 = local_t2p_l3245_dbf40dde5a_4
        value_44 = local_t2p_l3246_930081bc08_27
        value_45 = value_43 > value_44
        local_t2p_l3247_7657c92deb_45 = value_45
        local_t2p_l3248_bc24b03d78_46 = False
        value_48 = local_t2p_l3245_dbf40dde5a_4
        value_49 = local_t2p_l3244_26532435f3_2
        value_50 = value_48 < value_49
        value_51 = value_50
        if value_50:
            value_52 = local_t2p_l3242_1bd6788164_0
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52._value if not value_52._state else value_52.get()
            value_54 = local_t2p_l3245_dbf40dde5a_4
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
            value_58 = value_57 == 46.0
            value_51 = value_58
        if value_51:
            value_59 = local_t2p_l3245_dbf40dde5a_4
            value_60 = value_59 + 1.0
            local_t2p_l3245_dbf40dde5a_4 = value_60
            value_61 = local_t2p_l3245_dbf40dde5a_4
            local_t2p_l3249_def8bdce5f_61 = value_61
            while True:
                value_63 = local_t2p_l3245_dbf40dde5a_4
                value_64 = local_t2p_l3244_26532435f3_2
                value_65 = value_63 < value_64
                value_66 = value_65
                if value_65:
                    value_67 = local_t2p_l3242_1bd6788164_0
                    if value_67 is None:
                        raise PortableFault(1, None)
                    value_68 = value_67._value if not value_67._state else value_67.get()
                    value_69 = local_t2p_l3245_dbf40dde5a_4
                    value_70 = value_69
                    if math.isnan(value_70):
                        value_70 = 0
                    elif math.isinf(value_70):
                        value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                    else:
                        value_70 = int(value_70)
                    value_71 = int(value_70) & ((1 << 64) - 1)
                    if value_71 < 0 or value_71 >= len(value_68.cells):
                        raise PortableFault(1, None)
                    value_72 = value_68.cells[value_71]
                    value_72 = value_72._value if not value_72._state else value_72.get()
                    value_73 = unit_de618a50001c.fn_t2p_rt_core_ts_isDigitUnit_373929____0ece5d431c(state, value_72, True)
                    value_66 = value_73
                value_74 = value_66
                if not value_74:
                    break
                try:
                    value_75 = local_t2p_l3245_dbf40dde5a_4
                    value_76 = value_75 + 1.0
                    local_t2p_l3245_dbf40dde5a_4 = value_76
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
            value_77 = local_t2p_l3245_dbf40dde5a_4
            value_78 = local_t2p_l3249_def8bdce5f_61
            value_79 = value_77 > value_78
            local_t2p_l3248_bc24b03d78_46 = value_79
        else:
            pass
        value_80 = local_t2p_l3247_7657c92deb_45
        value_81 = not (value_80)
        value_82 = value_81
        if value_81:
            value_83 = local_t2p_l3248_bc24b03d78_46
            value_84 = not (value_83)
            value_82 = value_84
        if value_82:
            return False
        else:
            pass
        value_85 = local_t2p_l3245_dbf40dde5a_4
        value_86 = local_t2p_l3244_26532435f3_2
        value_87 = value_85 < value_86
        value_88 = value_87
        if value_87:
            value_89 = local_t2p_l3242_1bd6788164_0
            if value_89 is None:
                raise PortableFault(1, None)
            value_90 = value_89._value if not value_89._state else value_89.get()
            value_91 = local_t2p_l3245_dbf40dde5a_4
            value_92 = value_91
            if math.isnan(value_92):
                value_92 = 0
            elif math.isinf(value_92):
                value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
            else:
                value_92 = int(value_92)
            value_93 = int(value_92) & ((1 << 64) - 1)
            if value_93 < 0 or value_93 >= len(value_90.cells):
                raise PortableFault(1, None)
            value_94 = value_90.cells[value_93]
            value_94 = value_94._value if not value_94._state else value_94.get()
            value_95 = value_94 == 101.0
            value_96 = value_95
            if not value_95:
                value_97 = local_t2p_l3242_1bd6788164_0
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97._value if not value_97._state else value_97.get()
                value_99 = local_t2p_l3245_dbf40dde5a_4
                value_100 = value_99
                if math.isnan(value_100):
                    value_100 = 0
                elif math.isinf(value_100):
                    value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                else:
                    value_100 = int(value_100)
                value_101 = int(value_100) & ((1 << 64) - 1)
                if value_101 < 0 or value_101 >= len(value_98.cells):
                    raise PortableFault(1, None)
                value_102 = value_98.cells[value_101]
                value_102 = value_102._value if not value_102._state else value_102.get()
                value_103 = value_102 == 69.0
                value_96 = value_103
            value_88 = value_96
        if value_88:
            value_104 = local_t2p_l3245_dbf40dde5a_4
            value_105 = value_104 + 1.0
            local_t2p_l3245_dbf40dde5a_4 = value_105
            value_106 = local_t2p_l3245_dbf40dde5a_4
            value_107 = local_t2p_l3244_26532435f3_2
            value_108 = value_106 < value_107
            value_109 = value_108
            if value_108:
                value_110 = local_t2p_l3242_1bd6788164_0
                if value_110 is None:
                    raise PortableFault(1, None)
                value_111 = value_110._value if not value_110._state else value_110.get()
                value_112 = local_t2p_l3245_dbf40dde5a_4
                value_113 = value_112
                if math.isnan(value_113):
                    value_113 = 0
                elif math.isinf(value_113):
                    value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                else:
                    value_113 = int(value_113)
                value_114 = int(value_113) & ((1 << 64) - 1)
                if value_114 < 0 or value_114 >= len(value_111.cells):
                    raise PortableFault(1, None)
                value_115 = value_111.cells[value_114]
                value_115 = value_115._value if not value_115._state else value_115.get()
                value_116 = value_115 == 43.0
                value_117 = value_116
                if not value_116:
                    value_118 = local_t2p_l3242_1bd6788164_0
                    if value_118 is None:
                        raise PortableFault(1, None)
                    value_119 = value_118._value if not value_118._state else value_118.get()
                    value_120 = local_t2p_l3245_dbf40dde5a_4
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
                    value_124 = value_123 == 45.0
                    value_117 = value_124
                value_109 = value_117
            if value_109:
                value_125 = local_t2p_l3245_dbf40dde5a_4
                value_126 = value_125 + 1.0
                local_t2p_l3245_dbf40dde5a_4 = value_126
            else:
                pass
            value_127 = local_t2p_l3245_dbf40dde5a_4
            local_t2p_l3250_07b3ddc1e1_127 = value_127
            while True:
                value_129 = local_t2p_l3245_dbf40dde5a_4
                value_130 = local_t2p_l3244_26532435f3_2
                value_131 = value_129 < value_130
                value_132 = value_131
                if value_131:
                    value_133 = local_t2p_l3242_1bd6788164_0
                    if value_133 is None:
                        raise PortableFault(1, None)
                    value_134 = value_133._value if not value_133._state else value_133.get()
                    value_135 = local_t2p_l3245_dbf40dde5a_4
                    value_136 = value_135
                    if math.isnan(value_136):
                        value_136 = 0
                    elif math.isinf(value_136):
                        value_136 = ((1 << 64) - 1) if value_136 > 0 else 0
                    else:
                        value_136 = int(value_136)
                    value_137 = int(value_136) & ((1 << 64) - 1)
                    if value_137 < 0 or value_137 >= len(value_134.cells):
                        raise PortableFault(1, None)
                    value_138 = value_134.cells[value_137]
                    value_138 = value_138._value if not value_138._state else value_138.get()
                    value_139 = unit_de618a50001c.fn_t2p_rt_core_ts_isDigitUnit_373929____0ece5d431c(state, value_138, True)
                    value_132 = value_139
                value_140 = value_132
                if not value_140:
                    break
                try:
                    value_141 = local_t2p_l3245_dbf40dde5a_4
                    value_142 = value_141 + 1.0
                    local_t2p_l3245_dbf40dde5a_4 = value_142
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
            value_143 = local_t2p_l3245_dbf40dde5a_4
            value_144 = local_t2p_l3250_07b3ddc1e1_127
            value_145 = value_143 == value_144
            if value_145:
                return False
            else:
                pass
        else:
            pass
        value_146 = local_t2p_l3245_dbf40dde5a_4
        value_147 = local_t2p_l3244_26532435f3_2
        value_148 = value_146 == value_147
        return value_148
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf = False
def fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf(state, local_t2p_l3269_da3862c4f4_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf"
    if not _by_value:
        local_t2p_l3269_da3862c4f4_0 = local_t2p_l3269_da3862c4f4_0._value if not local_t2p_l3269_da3862c4f4_0._state else local_t2p_l3269_da3862c4f4_0.get()
    global _linked_fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf, unit_4d89f1d7a209, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf = True
    try:
        value_2 = local_t2p_l3269_da3862c4f4_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l3270_edac18ac07_5 = _Cell(value_5)
        value_7 = local_t2p_l3270_edac18ac07_5
        value_8 = value_7
        local_t2p_l3271_64631f0be1_8 = value_8
        local_t2p_l3272_6e70aa32de_9 = 0.0
        value_11 = local_t2p_l3271_64631f0be1_8
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = len(value_12.cells)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        local_t2p_l3273_93467d3db2_15 = value_15
        while True:
            value_17 = local_t2p_l3272_6e70aa32de_9
            value_18 = local_t2p_l3273_93467d3db2_15
            value_19 = value_17 < value_18
            value_20 = value_19
            if value_19:
                value_21 = local_t2p_l3271_64631f0be1_8
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l3272_6e70aa32de_9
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
                value_26 = value_22.cells[value_25]
                value_26 = value_26._value if not value_26._state else value_26.get()
                value_27 = fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_26, True)
                value_20 = value_27
            value_28 = value_20
            if not value_28:
                break
            try:
                value_29 = local_t2p_l3272_6e70aa32de_9
                value_30 = value_29 + 1.0
                local_t2p_l3272_6e70aa32de_9 = value_30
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
            value_31 = local_t2p_l3273_93467d3db2_15
            value_32 = local_t2p_l3272_6e70aa32de_9
            value_33 = value_31 > value_32
            value_34 = value_33
            if value_33:
                value_35 = local_t2p_l3271_64631f0be1_8
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = local_t2p_l3273_93467d3db2_15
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
                value_42 = fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_41, True)
                value_34 = value_42
            value_43 = value_34
            if not value_43:
                break
            try:
                value_44 = local_t2p_l3273_93467d3db2_15
                value_45 = value_44 - 1.0
                local_t2p_l3273_93467d3db2_15 = value_45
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
        value_46 = local_t2p_l3272_6e70aa32de_9
        value_47 = local_t2p_l3273_93467d3db2_15
        value_48 = value_46 == value_47
        if value_48:
            return 0.0
        else:
            pass
        value_49 = local_t2p_l3273_93467d3db2_15
        value_50 = local_t2p_l3272_6e70aa32de_9
        value_51 = value_49 - value_50
        value_52 = value_51 > 2.0
        value_53 = value_52
        if value_52:
            value_54 = local_t2p_l3271_64631f0be1_8
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = local_t2p_l3272_6e70aa32de_9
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
            value_59 = value_55.cells[value_58]
            value_59 = value_59._value if not value_59._state else value_59.get()
            value_60 = value_59 == 48.0
            value_53 = value_60
        if value_53:
            value_61 = local_t2p_l3271_64631f0be1_8
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = local_t2p_l3272_6e70aa32de_9
            value_64 = value_63 + 1.0
            value_65 = value_64
            if math.isnan(value_65):
                value_65 = 0
            elif math.isinf(value_65):
                value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
            else:
                value_65 = int(value_65)
            value_66 = int(value_65) & ((1 << 64) - 1)
            if value_66 < 0 or value_66 >= len(value_62.cells):
                raise PortableFault(1, None)
            value_67 = value_62.cells[value_66]
            value_67 = value_67._value if not value_67._state else value_67.get()
            local_t2p_l3274_746213927d_67 = value_67
            value_69 = local_t2p_l3274_746213927d_67
            value_70 = value_69 == 120.0
            value_71 = value_70
            if not value_70:
                value_72 = local_t2p_l3274_746213927d_67
                value_73 = value_72 == 88.0
                value_71 = value_73
            if value_71:
                value_74 = local_t2p_l3271_64631f0be1_8
                value_75 = local_t2p_l3272_6e70aa32de_9
                value_76 = value_75 + 2.0
                value_77 = local_t2p_l3273_93467d3db2_15
                value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc(state, value_74, value_76, value_77, 16.0, True)
                return value_78
            else:
                pass
            value_79 = local_t2p_l3274_746213927d_67
            value_80 = value_79 == 111.0
            value_81 = value_80
            if not value_80:
                value_82 = local_t2p_l3274_746213927d_67
                value_83 = value_82 == 79.0
                value_81 = value_83
            if value_81:
                value_84 = local_t2p_l3271_64631f0be1_8
                value_85 = local_t2p_l3272_6e70aa32de_9
                value_86 = value_85 + 2.0
                value_87 = local_t2p_l3273_93467d3db2_15
                value_88 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc(state, value_84, value_86, value_87, 8.0, True)
                return value_88
            else:
                pass
            value_89 = local_t2p_l3274_746213927d_67
            value_90 = value_89 == 98.0
            value_91 = value_90
            if not value_90:
                value_92 = local_t2p_l3274_746213927d_67
                value_93 = value_92 == 66.0
                value_91 = value_93
            if value_91:
                value_94 = local_t2p_l3271_64631f0be1_8
                value_95 = local_t2p_l3272_6e70aa32de_9
                value_96 = value_95 + 2.0
                value_97 = local_t2p_l3273_93467d3db2_15
                value_98 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc(state, value_94, value_96, value_97, 2.0, True)
                return value_98
            else:
                pass
        else:
            pass
        value_99 = local_t2p_l3271_64631f0be1_8
        value_100 = local_t2p_l3272_6e70aa32de_9
        value_101 = local_t2p_l3273_93467d3db2_15
        value_102 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsAre_374371____0c26f310e9(state, value_99, value_100, value_101, "Infinity", True)
        value_103 = value_102
        if not value_102:
            value_104 = local_t2p_l3271_64631f0be1_8
            value_105 = local_t2p_l3272_6e70aa32de_9
            value_106 = local_t2p_l3273_93467d3db2_15
            value_107 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsAre_374371____0c26f310e9(state, value_104, value_105, value_106, "+Infinity", True)
            value_103 = value_107
        if value_103:
            if 0.0 == 0.0:
                value_108 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
            else:
                value_108 = 1.0 / 0.0
            return value_108
        else:
            pass
        value_109 = local_t2p_l3271_64631f0be1_8
        value_110 = local_t2p_l3272_6e70aa32de_9
        value_111 = local_t2p_l3273_93467d3db2_15
        value_112 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsAre_374371____0c26f310e9(state, value_109, value_110, value_111, "-Infinity", True)
        if value_112:
            value_113 = -(1.0)
            if 0.0 == 0.0:
                value_114 = float('nan') if value_113 == 0.0 or math.isnan(value_113) else math.copysign(float('inf'), value_113 * math.copysign(1.0, 0.0))
            else:
                value_114 = value_113 / 0.0
            return value_114
        else:
            pass
        value_115 = local_t2p_l3271_64631f0be1_8
        value_116 = local_t2p_l3272_6e70aa32de_9
        value_117 = local_t2p_l3273_93467d3db2_15
        value_118 = fn_t2p_rt_core_ts_isDecimalLiteral_373266___0686f03ad5(state, value_115, value_116, value_117, True)
        value_119 = not (value_118)
        if value_119:
            if 0.0 == 0.0:
                value_120 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_120 = 0.0 / 0.0
            return value_120
        else:
            pass
        value_121 = local_t2p_l3271_64631f0be1_8
        if value_121 is None:
            raise PortableFault(1, None)
        value_122 = value_121._value if not value_121._state else value_121.get()
        value_123 = local_t2p_l3272_6e70aa32de_9
        value_124 = value_123
        if math.isnan(value_124):
            value_124 = 0
        elif math.isinf(value_124):
            value_124 = ((1 << 64) - 1) if value_124 > 0 else 0
        else:
            value_124 = int(value_124)
        value_125 = int(value_124) & ((1 << 64) - 1)
        value_126 = local_t2p_l3273_93467d3db2_15
        value_127 = value_126
        if math.isnan(value_127):
            value_127 = 0
        elif math.isinf(value_127):
            value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
        else:
            value_127 = int(value_127)
        value_128 = int(value_127) & ((1 << 64) - 1)
        if value_125 < 0 or value_128 < value_125 or value_128 > len(value_122.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_129 = bytearray()
        for value_130 in range(value_125, value_128):
            value_131 = value_122.cells[value_130]
            value_131 = value_131._value if not value_131._state else value_131.get()
            if not (0 <= value_131 <= 65535) or int(value_131) != value_131:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_132 = int(value_131)
            value_129.append(value_132 & 255)
            value_129.append(value_132 >> 8)
        try:
            value_133 = value_129.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        if not _t2p_decimal_literal(value_133):
            raise PortableFault(1, "t2p: internal: not a decimal literal")
        value_134 = float(value_133)
        return value_134
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsParseFloat_376081____b14e76e4eb = False
def fn_t2p_rt_core_ts_jsParseFloat_376081____b14e76e4eb(state, local_t2p_l3275_c15127d773_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsParseFloat_376081____b14e76e4eb"
    if not _by_value:
        local_t2p_l3275_c15127d773_0 = local_t2p_l3275_c15127d773_0._value if not local_t2p_l3275_c15127d773_0._state else local_t2p_l3275_c15127d773_0.get()
    global _linked_fn_t2p_rt_core_ts_jsParseFloat_376081____b14e76e4eb, unit_4d89f1d7a209, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsParseFloat_376081____b14e76e4eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsParseFloat_376081____b14e76e4eb = True
    try:
        value_2 = local_t2p_l3275_c15127d773_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l3276_4568ea5a5a_5 = _Cell(value_5)
        value_7 = local_t2p_l3276_4568ea5a5a_5
        value_8 = value_7
        local_t2p_l3277_bf08cdcc57_8 = value_8
        local_t2p_l3278_16953aae1f_9 = 0.0
        while True:
            value_11 = local_t2p_l3278_16953aae1f_9
            value_12 = local_t2p_l3277_bf08cdcc57_8
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_11 < value_16
            value_18 = value_17
            if value_17:
                value_19 = local_t2p_l3277_bf08cdcc57_8
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l3278_16953aae1f_9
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
                value_24 = value_20.cells[value_23]
                value_24 = value_24._value if not value_24._state else value_24.get()
                value_25 = fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_24, True)
                value_18 = value_25
            value_26 = value_18
            if not value_26:
                break
            try:
                value_27 = local_t2p_l3278_16953aae1f_9
                value_28 = value_27 + 1.0
                local_t2p_l3278_16953aae1f_9 = value_28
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
        value_29 = local_t2p_l3278_16953aae1f_9
        local_t2p_l3279_c11c739f4f_29 = value_29
        value_31 = local_t2p_l3279_c11c739f4f_29
        value_32 = local_t2p_l3277_bf08cdcc57_8
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = len(value_33.cells)
        value_35 = int(value_34) & ((1 << 64) - 1)
        value_36 = float(value_35)
        value_37 = value_31 < value_36
        value_38 = value_37
        if value_37:
            value_39 = local_t2p_l3277_bf08cdcc57_8
            if value_39 is None:
                raise PortableFault(1, None)
            value_40 = value_39._value if not value_39._state else value_39.get()
            value_41 = local_t2p_l3279_c11c739f4f_29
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
            value_44 = value_40.cells[value_43]
            value_44 = value_44._value if not value_44._state else value_44.get()
            value_45 = value_44 == 43.0
            value_46 = value_45
            if not value_45:
                value_47 = local_t2p_l3277_bf08cdcc57_8
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = local_t2p_l3279_c11c739f4f_29
                value_50 = value_49
                if math.isnan(value_50):
                    value_50 = 0
                elif math.isinf(value_50):
                    value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                else:
                    value_50 = int(value_50)
                value_51 = int(value_50) & ((1 << 64) - 1)
                if value_51 < 0 or value_51 >= len(value_48.cells):
                    raise PortableFault(1, None)
                value_52 = value_48.cells[value_51]
                value_52 = value_52._value if not value_52._state else value_52.get()
                value_53 = value_52 == 45.0
                value_46 = value_53
            value_38 = value_46
        if value_38:
            value_54 = local_t2p_l3279_c11c739f4f_29
            value_55 = value_54 + 1.0
            local_t2p_l3279_c11c739f4f_29 = value_55
        else:
            pass
        value_56 = local_t2p_l3277_bf08cdcc57_8
        value_57 = local_t2p_l3279_c11c739f4f_29
        value_58 = local_t2p_l3279_c11c739f4f_29
        value_59 = value_58 + 8.0
        value_60 = local_t2p_l3277_bf08cdcc57_8
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = len(value_61.cells)
        value_63 = int(value_62) & ((1 << 64) - 1)
        value_64 = float(value_63)
        value_65 = value_59 <= value_64
        if value_65:
            value_67 = local_t2p_l3279_c11c739f4f_29
            value_68 = value_67 + 8.0
            value_66 = value_68
        else:
            value_69 = local_t2p_l3277_bf08cdcc57_8
            if value_69 is None:
                raise PortableFault(1, None)
            value_70 = value_69._value if not value_69._state else value_69.get()
            value_71 = len(value_70.cells)
            value_72 = int(value_71) & ((1 << 64) - 1)
            value_73 = float(value_72)
            value_66 = value_73
        value_74 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsAre_374371____0c26f310e9(state, value_56, value_57, value_66, "Infinity", True)
        if value_74:
            value_75 = local_t2p_l3277_bf08cdcc57_8
            if value_75 is None:
                raise PortableFault(1, None)
            value_76 = value_75._value if not value_75._state else value_75.get()
            value_77 = local_t2p_l3278_16953aae1f_9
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
            value_81 = value_80 == 45.0
            if value_81:
                value_83 = -(1.0)
                if 0.0 == 0.0:
                    value_84 = float('nan') if value_83 == 0.0 or math.isnan(value_83) else math.copysign(float('inf'), value_83 * math.copysign(1.0, 0.0))
                else:
                    value_84 = value_83 / 0.0
                value_82 = value_84
            else:
                if 0.0 == 0.0:
                    value_85 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_85 = 1.0 / 0.0
                value_82 = value_85
            return value_82
        else:
            pass
        value_86 = local_t2p_l3279_c11c739f4f_29
        local_t2p_l3280_fcac4ce013_86 = value_86
        while True:
            value_88 = local_t2p_l3279_c11c739f4f_29
            value_89 = local_t2p_l3277_bf08cdcc57_8
            if value_89 is None:
                raise PortableFault(1, None)
            value_90 = value_89._value if not value_89._state else value_89.get()
            value_91 = len(value_90.cells)
            value_92 = int(value_91) & ((1 << 64) - 1)
            value_93 = float(value_92)
            value_94 = value_88 < value_93
            value_95 = value_94
            if value_94:
                value_96 = local_t2p_l3277_bf08cdcc57_8
                if value_96 is None:
                    raise PortableFault(1, None)
                value_97 = value_96._value if not value_96._state else value_96.get()
                value_98 = local_t2p_l3279_c11c739f4f_29
                value_99 = value_98
                if math.isnan(value_99):
                    value_99 = 0
                elif math.isinf(value_99):
                    value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
                else:
                    value_99 = int(value_99)
                value_100 = int(value_99) & ((1 << 64) - 1)
                if value_100 < 0 or value_100 >= len(value_97.cells):
                    raise PortableFault(1, None)
                value_101 = value_97.cells[value_100]
                value_101 = value_101._value if not value_101._state else value_101.get()
                value_102 = unit_de618a50001c.fn_t2p_rt_core_ts_isDigitUnit_373929____0ece5d431c(state, value_101, True)
                value_95 = value_102
            value_103 = value_95
            if not value_103:
                break
            try:
                value_104 = local_t2p_l3279_c11c739f4f_29
                value_105 = value_104 + 1.0
                local_t2p_l3279_c11c739f4f_29 = value_105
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
        value_106 = local_t2p_l3279_c11c739f4f_29
        local_t2p_l3281_6ef702e8f3_106 = value_106
        value_108 = local_t2p_l3279_c11c739f4f_29
        value_109 = local_t2p_l3277_bf08cdcc57_8
        if value_109 is None:
            raise PortableFault(1, None)
        value_110 = value_109._value if not value_109._state else value_109.get()
        value_111 = len(value_110.cells)
        value_112 = int(value_111) & ((1 << 64) - 1)
        value_113 = float(value_112)
        value_114 = value_108 < value_113
        value_115 = value_114
        if value_114:
            value_116 = local_t2p_l3277_bf08cdcc57_8
            if value_116 is None:
                raise PortableFault(1, None)
            value_117 = value_116._value if not value_116._state else value_116.get()
            value_118 = local_t2p_l3279_c11c739f4f_29
            value_119 = value_118
            if math.isnan(value_119):
                value_119 = 0
            elif math.isinf(value_119):
                value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
            else:
                value_119 = int(value_119)
            value_120 = int(value_119) & ((1 << 64) - 1)
            if value_120 < 0 or value_120 >= len(value_117.cells):
                raise PortableFault(1, None)
            value_121 = value_117.cells[value_120]
            value_121 = value_121._value if not value_121._state else value_121.get()
            value_122 = value_121 == 46.0
            value_115 = value_122
        if value_115:
            value_123 = local_t2p_l3279_c11c739f4f_29
            value_124 = value_123 + 1.0
            local_t2p_l3279_c11c739f4f_29 = value_124
            while True:
                value_125 = local_t2p_l3279_c11c739f4f_29
                value_126 = local_t2p_l3277_bf08cdcc57_8
                if value_126 is None:
                    raise PortableFault(1, None)
                value_127 = value_126._value if not value_126._state else value_126.get()
                value_128 = len(value_127.cells)
                value_129 = int(value_128) & ((1 << 64) - 1)
                value_130 = float(value_129)
                value_131 = value_125 < value_130
                value_132 = value_131
                if value_131:
                    value_133 = local_t2p_l3277_bf08cdcc57_8
                    if value_133 is None:
                        raise PortableFault(1, None)
                    value_134 = value_133._value if not value_133._state else value_133.get()
                    value_135 = local_t2p_l3279_c11c739f4f_29
                    value_136 = value_135
                    if math.isnan(value_136):
                        value_136 = 0
                    elif math.isinf(value_136):
                        value_136 = ((1 << 64) - 1) if value_136 > 0 else 0
                    else:
                        value_136 = int(value_136)
                    value_137 = int(value_136) & ((1 << 64) - 1)
                    if value_137 < 0 or value_137 >= len(value_134.cells):
                        raise PortableFault(1, None)
                    value_138 = value_134.cells[value_137]
                    value_138 = value_138._value if not value_138._state else value_138.get()
                    value_139 = unit_de618a50001c.fn_t2p_rt_core_ts_isDigitUnit_373929____0ece5d431c(state, value_138, True)
                    value_132 = value_139
                value_140 = value_132
                if not value_140:
                    break
                try:
                    value_141 = local_t2p_l3279_c11c739f4f_29
                    value_142 = value_141 + 1.0
                    local_t2p_l3279_c11c739f4f_29 = value_142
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
            value_143 = local_t2p_l3279_c11c739f4f_29
            value_144 = local_t2p_l3280_fcac4ce013_86
            value_145 = value_144 + 1.0
            value_146 = value_143 > value_145
            value_147 = value_146
            if not value_146:
                value_148 = local_t2p_l3281_6ef702e8f3_106
                value_149 = local_t2p_l3280_fcac4ce013_86
                value_150 = value_148 > value_149
                value_147 = value_150
            if value_147:
                value_151 = local_t2p_l3279_c11c739f4f_29
                local_t2p_l3281_6ef702e8f3_106 = value_151
            else:
                pass
        else:
            pass
        value_152 = local_t2p_l3281_6ef702e8f3_106
        value_153 = local_t2p_l3280_fcac4ce013_86
        value_154 = value_152 == value_153
        value_155 = value_154
        if not value_154:
            value_156 = local_t2p_l3281_6ef702e8f3_106
            value_157 = local_t2p_l3280_fcac4ce013_86
            value_158 = value_157 + 1.0
            value_159 = value_156 == value_158
            value_160 = value_159
            if value_159:
                value_161 = local_t2p_l3277_bf08cdcc57_8
                if value_161 is None:
                    raise PortableFault(1, None)
                value_162 = value_161._value if not value_161._state else value_161.get()
                value_163 = local_t2p_l3280_fcac4ce013_86
                value_164 = value_163
                if math.isnan(value_164):
                    value_164 = 0
                elif math.isinf(value_164):
                    value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                else:
                    value_164 = int(value_164)
                value_165 = int(value_164) & ((1 << 64) - 1)
                if value_165 < 0 or value_165 >= len(value_162.cells):
                    raise PortableFault(1, None)
                value_166 = value_162.cells[value_165]
                value_166 = value_166._value if not value_166._state else value_166.get()
                value_167 = value_166 == 46.0
                value_160 = value_167
            value_155 = value_160
        if value_155:
            if 0.0 == 0.0:
                value_168 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_168 = 0.0 / 0.0
            return value_168
        else:
            pass
        value_169 = local_t2p_l3281_6ef702e8f3_106
        value_170 = local_t2p_l3277_bf08cdcc57_8
        if value_170 is None:
            raise PortableFault(1, None)
        value_171 = value_170._value if not value_170._state else value_170.get()
        value_172 = len(value_171.cells)
        value_173 = int(value_172) & ((1 << 64) - 1)
        value_174 = float(value_173)
        value_175 = value_169 < value_174
        value_176 = value_175
        if value_175:
            value_177 = local_t2p_l3277_bf08cdcc57_8
            if value_177 is None:
                raise PortableFault(1, None)
            value_178 = value_177._value if not value_177._state else value_177.get()
            value_179 = local_t2p_l3281_6ef702e8f3_106
            value_180 = value_179
            if math.isnan(value_180):
                value_180 = 0
            elif math.isinf(value_180):
                value_180 = ((1 << 64) - 1) if value_180 > 0 else 0
            else:
                value_180 = int(value_180)
            value_181 = int(value_180) & ((1 << 64) - 1)
            if value_181 < 0 or value_181 >= len(value_178.cells):
                raise PortableFault(1, None)
            value_182 = value_178.cells[value_181]
            value_182 = value_182._value if not value_182._state else value_182.get()
            value_183 = value_182 == 101.0
            value_184 = value_183
            if not value_183:
                value_185 = local_t2p_l3277_bf08cdcc57_8
                if value_185 is None:
                    raise PortableFault(1, None)
                value_186 = value_185._value if not value_185._state else value_185.get()
                value_187 = local_t2p_l3281_6ef702e8f3_106
                value_188 = value_187
                if math.isnan(value_188):
                    value_188 = 0
                elif math.isinf(value_188):
                    value_188 = ((1 << 64) - 1) if value_188 > 0 else 0
                else:
                    value_188 = int(value_188)
                value_189 = int(value_188) & ((1 << 64) - 1)
                if value_189 < 0 or value_189 >= len(value_186.cells):
                    raise PortableFault(1, None)
                value_190 = value_186.cells[value_189]
                value_190 = value_190._value if not value_190._state else value_190.get()
                value_191 = value_190 == 69.0
                value_184 = value_191
            value_176 = value_184
        if value_176:
            value_192 = local_t2p_l3281_6ef702e8f3_106
            value_193 = value_192 + 1.0
            local_t2p_l3282_35d285cc9b_193 = value_193
            value_195 = local_t2p_l3282_35d285cc9b_193
            value_196 = local_t2p_l3277_bf08cdcc57_8
            if value_196 is None:
                raise PortableFault(1, None)
            value_197 = value_196._value if not value_196._state else value_196.get()
            value_198 = len(value_197.cells)
            value_199 = int(value_198) & ((1 << 64) - 1)
            value_200 = float(value_199)
            value_201 = value_195 < value_200
            value_202 = value_201
            if value_201:
                value_203 = local_t2p_l3277_bf08cdcc57_8
                if value_203 is None:
                    raise PortableFault(1, None)
                value_204 = value_203._value if not value_203._state else value_203.get()
                value_205 = local_t2p_l3282_35d285cc9b_193
                value_206 = value_205
                if math.isnan(value_206):
                    value_206 = 0
                elif math.isinf(value_206):
                    value_206 = ((1 << 64) - 1) if value_206 > 0 else 0
                else:
                    value_206 = int(value_206)
                value_207 = int(value_206) & ((1 << 64) - 1)
                if value_207 < 0 or value_207 >= len(value_204.cells):
                    raise PortableFault(1, None)
                value_208 = value_204.cells[value_207]
                value_208 = value_208._value if not value_208._state else value_208.get()
                value_209 = value_208 == 43.0
                value_210 = value_209
                if not value_209:
                    value_211 = local_t2p_l3277_bf08cdcc57_8
                    if value_211 is None:
                        raise PortableFault(1, None)
                    value_212 = value_211._value if not value_211._state else value_211.get()
                    value_213 = local_t2p_l3282_35d285cc9b_193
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
                    value_217 = value_216 == 45.0
                    value_210 = value_217
                value_202 = value_210
            if value_202:
                value_218 = local_t2p_l3282_35d285cc9b_193
                value_219 = value_218 + 1.0
                local_t2p_l3282_35d285cc9b_193 = value_219
            else:
                pass
            value_220 = local_t2p_l3282_35d285cc9b_193
            local_t2p_l3283_e4e2975c1a_220 = value_220
            while True:
                value_222 = local_t2p_l3282_35d285cc9b_193
                value_223 = local_t2p_l3277_bf08cdcc57_8
                if value_223 is None:
                    raise PortableFault(1, None)
                value_224 = value_223._value if not value_223._state else value_223.get()
                value_225 = len(value_224.cells)
                value_226 = int(value_225) & ((1 << 64) - 1)
                value_227 = float(value_226)
                value_228 = value_222 < value_227
                value_229 = value_228
                if value_228:
                    value_230 = local_t2p_l3277_bf08cdcc57_8
                    if value_230 is None:
                        raise PortableFault(1, None)
                    value_231 = value_230._value if not value_230._state else value_230.get()
                    value_232 = local_t2p_l3282_35d285cc9b_193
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
                    value_235 = value_231.cells[value_234]
                    value_235 = value_235._value if not value_235._state else value_235.get()
                    value_236 = unit_de618a50001c.fn_t2p_rt_core_ts_isDigitUnit_373929____0ece5d431c(state, value_235, True)
                    value_229 = value_236
                value_237 = value_229
                if not value_237:
                    break
                try:
                    value_238 = local_t2p_l3282_35d285cc9b_193
                    value_239 = value_238 + 1.0
                    local_t2p_l3282_35d285cc9b_193 = value_239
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
            value_240 = local_t2p_l3282_35d285cc9b_193
            value_241 = local_t2p_l3283_e4e2975c1a_220
            value_242 = value_240 > value_241
            if value_242:
                value_243 = local_t2p_l3282_35d285cc9b_193
                local_t2p_l3281_6ef702e8f3_106 = value_243
            else:
                pass
        else:
            pass
        value_244 = local_t2p_l3277_bf08cdcc57_8
        if value_244 is None:
            raise PortableFault(1, None)
        value_245 = value_244._value if not value_244._state else value_244.get()
        value_246 = local_t2p_l3278_16953aae1f_9
        value_247 = value_246
        if math.isnan(value_247):
            value_247 = 0
        elif math.isinf(value_247):
            value_247 = ((1 << 64) - 1) if value_247 > 0 else 0
        else:
            value_247 = int(value_247)
        value_248 = int(value_247) & ((1 << 64) - 1)
        value_249 = local_t2p_l3281_6ef702e8f3_106
        value_250 = value_249
        if math.isnan(value_250):
            value_250 = 0
        elif math.isinf(value_250):
            value_250 = ((1 << 64) - 1) if value_250 > 0 else 0
        else:
            value_250 = int(value_250)
        value_251 = int(value_250) & ((1 << 64) - 1)
        if value_248 < 0 or value_251 < value_248 or value_251 > len(value_245.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_252 = bytearray()
        for value_253 in range(value_248, value_251):
            value_254 = value_245.cells[value_253]
            value_254 = value_254._value if not value_254._state else value_254.get()
            if not (0 <= value_254 <= 65535) or int(value_254) != value_254:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_255 = int(value_254)
            value_252.append(value_255 & 255)
            value_252.append(value_255 >> 8)
        try:
            value_256 = value_252.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        if not _t2p_decimal_literal(value_256):
            raise PortableFault(1, "t2p: internal: not a decimal literal")
        value_257 = float(value_256)
        return value_257
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1 = False
def fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1(state, local_t2p_l3308_b3a8b36d9a_0, local_t2p_l3309_9f67228dee_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1"
    if not _by_value:
        local_t2p_l3309_9f67228dee_1 = local_t2p_l3309_9f67228dee_1._value if not local_t2p_l3309_9f67228dee_1._state else local_t2p_l3309_9f67228dee_1.get()
    global _linked_fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1, unit_4d89f1d7a209, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1 = True
    try:
        value_3 = local_t2p_l3309_9f67228dee_1
        value_4 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberArg_379037____9d289b7155(state, value_3, 0.0, True)
        value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_ceilNumber_378577____469dcdf141(state, value_4, True)
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_6,))
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33 = False
def fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33(state, local_t2p_l3349_21a39c7a33_0, local_t2p_l3350_cb4a3d49c2_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33"
    if not _by_value:
        local_t2p_l3349_21a39c7a33_0 = local_t2p_l3349_21a39c7a33_0._value if not local_t2p_l3349_21a39c7a33_0._state else local_t2p_l3349_21a39c7a33_0.get()
        local_t2p_l3350_cb4a3d49c2_1 = local_t2p_l3350_cb4a3d49c2_1._value if not local_t2p_l3350_cb4a3d49c2_1._state else local_t2p_l3350_cb4a3d49c2_1.get()
    global _linked_fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33 = True
    try:
        value_3 = local_t2p_l3349_21a39c7a33_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l3350_cb4a3d49c2_1
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa(state, value_5, value_8, True)
        local_t2p_l3351_37a63b0dd7_9 = value_9
        value_11 = local_t2p_l3351_37a63b0dd7_9
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
        value_14 = local_t2p_l3351_37a63b0dd7_9
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
        value_17 = local_t2p_l3349_21a39c7a33_0
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
        value_20 = local_t2p_l3350_cb4a3d49c2_1
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
        value_23 = value_19 + value_22
        value_24 = value_16 + value_23
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa(state, value_13, value_24, True)
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsInstallJobFinalizer_405_1681f70dec = False
def fn_t2p_rt_core_ts_jsInstallJobFinalizer_405_1681f70dec(state, local_t2p_l3550_609913fe4d_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallJobFinalizer_405_1681f70dec"
    if not _by_value:
        local_t2p_l3550_609913fe4d_0 = local_t2p_l3550_609913fe4d_0._value if not local_t2p_l3550_609913fe4d_0._state else local_t2p_l3550_609913fe4d_0.get()
    global _linked_fn_t2p_rt_core_ts_jsInstallJobFinalizer_405_1681f70dec, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallJobFinalizer_405_1681f70dec:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallJobFinalizer_405_1681f70dec = True
    try:
        value_2 = state.global_t2p_rt_core_ts_realmJobFinalizers_404650_f745d10765
        value_2 = value_2._value if not value_2._state else value_2.get()
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = local_t2p_l3550_609913fe4d_0
        value_5 = value_3.capacity
        try:
            value_3.cells.append(_Cell(value_4))
            value_6 = len(value_3.cells)
            value_3.capacity = value_5 if value_6 <= value_5 else max(value_6, max(1, value_5 * 2))
            if value_3.capacity != value_5:
                value_3.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a = False
def fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a"
    global _linked_fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a = True
    try:
        value_1 = state.global_t2p_rt_core_ts_realmJobsRunning_404619___47a73396ed
        value_1 = value_1._value if not value_1._state else value_1.get()
        if value_1:
            raise _Return(None)
        else:
            pass
        state.global_t2p_rt_core_ts_realmJobsRunning_404619___47a73396ed.value = True
        value_2 = None
        try:
            try:
                while True:
                    value_4 = state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb
                    value_4 = value_4._value if not value_4._state else value_4.get()
                    value_5 = state.global_t2p_rt_core_ts_realmJobs_404568____41d463a9a7
                    value_5 = value_5._value if not value_5._state else value_5.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5._value if not value_5._state else value_5.get()
                    value_7 = len(value_6.cells)
                    value_8 = int(value_7) & ((1 << 64) - 1)
                    value_9 = float(value_8)
                    value_10 = value_4 < value_9
                    value_11 = value_10
                    if not value_11:
                        break
                    try:
                        value_12 = state.global_t2p_rt_core_ts_realmJobs_404568____41d463a9a7
                        value_12 = value_12._value if not value_12._state else value_12.get()
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12._value if not value_12._state else value_12.get()
                        value_14 = state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb
                        value_14 = value_14._value if not value_14._state else value_14.get()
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
                        value_17 = value_13.cells[value_16]
                        value_17 = value_17._value if not value_17._state else value_17.get()
                        local_t2p_l3558_f02ceb81fd_17 = value_17
                        value_19 = None
                        try:
                            value_21 = state.global_t2p_rt_core_ts_realmJobs_404568____41d463a9a7
                            value_21 = value_21._value if not value_21._state else value_21.get()
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21._value if not value_21._state else value_21.get()
                            value_20 = value_22
                        except PortableFault as value_23:
                            value_19 = value_23
                            value_20 = None
                        value_24 = state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb
                        value_24 = value_24._value if not value_24._state else value_24.get()
                        value_25 = value_24
                        if math.isnan(value_25):
                            value_25 = 0
                        elif math.isinf(value_25):
                            value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                        else:
                            value_25 = int(value_25)
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        def value_27():
                            def invoke():
                                return unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de(state)
                            def clone():
                                return value_27()
                            return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de), (state, ))
                        value_28 = value_27()
                        if value_19 is not None:
                            raise value_19
                        if value_26 < 0 or value_26 >= len(value_20.cells):
                            raise PortableFault(1, None)
                        value_20.cells[value_26].value = value_28
                        value_29 = state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb
                        value_29 = value_29._value if not value_29._state else value_29.get()
                        value_30 = value_29 + 1.0
                        state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb.value = value_30
                        value_31 = local_t2p_l3558_f02ceb81fd_17
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.invoke()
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
            except _Thrown as value_3:
                raise
        except BaseException as value_3:
            value_2 = value_3
        if not isinstance(value_2, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_2):
                    value_33 = state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb
                    value_33 = value_33._value if not value_33._state else value_33.get()
                    value_34 = state.global_t2p_rt_core_ts_realmJobs_404568____41d463a9a7
                    value_34 = value_34._value if not value_34._state else value_34.get()
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = len(value_35.cells)
                    value_37 = int(value_36) & ((1 << 64) - 1)
                    value_38 = float(value_37)
                    value_39 = value_33 == value_38
                    if value_39:
                        def value_40():
                            value_41 = _Vector([], 0)
                            local_t2p_l3559_ac8d23812e_41 = _Cell(value_41)
                            value_43 = local_t2p_l3559_ac8d23812e_41
                            value_44 = value_43
                            return value_44
                        value_45 = value_40()
                        state.global_t2p_rt_core_ts_realmJobs_404568____41d463a9a7.value = value_45
                        state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb.value = 0.0
                    else:
                        pass
                    state.global_t2p_rt_core_ts_realmJobsRunning_404619___47a73396ed.value = False
            except BaseException as value_3:
                value_2 = value_3
        if value_2 is not None:
            raise value_2
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408730____aa27e3c4a5 = False
def fn_t2p_rt_core_ts_t2p_top_408730____aa27e3c4a5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408730____aa27e3c4a5"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408730____aa27e3c4a5, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408730____aa27e3c4a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_408730____aa27e3c4a5 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_1, "String.prototype", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_409289____8b4df09689 = False
def fn_t2p_rt_core_ts_t2p_top_409289____8b4df09689(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409289____8b4df09689"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409289____8b4df09689, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409289____8b4df09689:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_409289____8b4df09689 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSymbolGlobal_122939____db22e16a66(state)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mathGlobalCache_15117___i_9074ca24ef = False
def fn_t2p_rt_core_ts_mathGlobalCache_15117___i_9074ca24ef(state):
    "Generated function: fn_t2p_rt_core_ts_mathGlobalCache_15117___i_9074ca24ef"
    global _linked_fn_t2p_rt_core_ts_mathGlobalCache_15117___i_9074ca24ef, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathGlobalCache_15117___i_9074ca24ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathGlobalCache_15117___i_9074ca24ef = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_isFiniteCache_15488___ini_e2ec41dcbe = False
def fn_t2p_rt_core_ts_isFiniteCache_15488___ini_e2ec41dcbe(state):
    "Generated function: fn_t2p_rt_core_ts_isFiniteCache_15488___ini_e2ec41dcbe"
    global _linked_fn_t2p_rt_core_ts_isFiniteCache_15488___ini_e2ec41dcbe, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_isFiniteCache_15488___ini_e2ec41dcbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_isFiniteCache_15488___ini_e2ec41dcbe = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_asyncFunctionConstructorC_ca6e2e78b1 = False
def fn_t2p_rt_core_ts_asyncFunctionConstructorC_ca6e2e78b1(state):
    "Generated function: fn_t2p_rt_core_ts_asyncFunctionConstructorC_ca6e2e78b1"
    global _linked_fn_t2p_rt_core_ts_asyncFunctionConstructorC_ca6e2e78b1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_asyncFunctionConstructorC_ca6e2e78b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_asyncFunctionConstructorC_ca6e2e78b1 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_asyncFunctionPrototype_66_ac9d1c9f72 = False
def fn_t2p_rt_core_ts_asyncFunctionPrototype_66_ac9d1c9f72(state):
    "Generated function: fn_t2p_rt_core_ts_asyncFunctionPrototype_66_ac9d1c9f72"
    global _linked_fn_t2p_rt_core_ts_asyncFunctionPrototype_66_ac9d1c9f72, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_asyncFunctionPrototype_66_ac9d1c9f72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_asyncFunctionPrototype_66_ac9d1c9f72 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_iteratorPrototype_66970___2b0e132aff = False
def fn_t2p_rt_core_ts_iteratorPrototype_66970___2b0e132aff(state):
    "Generated function: fn_t2p_rt_core_ts_iteratorPrototype_66970___2b0e132aff"
    global _linked_fn_t2p_rt_core_ts_iteratorPrototype_66970___2b0e132aff, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_iteratorPrototype_66970___2b0e132aff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_iteratorPrototype_66970___2b0e132aff = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_sourceDerivedClasses_8620_7798f92004(state):
    "Generated function: fn_t2p_rt_core_ts_sourceDerivedClasses_8620_7798f92004"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_symbolRegistry_116243___i_735f440b03(state):
    "Generated function: fn_t2p_rt_core_ts_symbolRegistry_116243___i_735f440b03"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l14_1e0578a88a_1 = _Cell(value_1)
        value_3 = local_t2p_l14_1e0578a88a_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_indexedUnits_162180___ini_58daf0c713(state):
    "Generated function: fn_t2p_rt_core_ts_indexedUnits_162180___ini_58daf0c713"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l16_0ee134e0ea_1 = _Cell(value_1)
        value_3 = local_t2p_l16_0ee134e0ea_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsObjectToStringMethod_27_7a7eeeaaf2 = False
def fn_t2p_rt_core_ts_jsObjectToStringMethod_27_7a7eeeaaf2(state):
    "Generated function: fn_t2p_rt_core_ts_jsObjectToStringMethod_27_7a7eeeaaf2"
    global _linked_fn_t2p_rt_core_ts_jsObjectToStringMethod_27_7a7eeeaaf2, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_jsObjectToStringMethod_27_7a7eeeaaf2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_jsObjectToStringMethod_27_7a7eeeaaf2 = True
    try:
        def value_1():
            def invoke(argument0, argument1):
                return fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_1()
            return _Function(fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b, invoke, clone, state._function_code(fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b), (state, ))
        value_2 = value_1()
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "toString", 0.0, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272180_done___ini_dd94d4b422 = False
def fn_t2p_rt_core_ts_t2p_top_272180_done___ini_dd94d4b422(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272180_done___ini_dd94d4b422"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272180_done___ini_dd94d4b422, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272180_done___ini_dd94d4b422:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_272180_done___ini_dd94d4b422 = True
    try:
        value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_272180____aff95481b0(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272653_done___ini_51e5660c3b = False
def fn_t2p_rt_core_ts_t2p_top_272653_done___ini_51e5660c3b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272653_done___ini_51e5660c3b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272653_done___ini_51e5660c3b, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272653_done___ini_51e5660c3b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_272653_done___ini_51e5660c3b = True
    try:
        value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_272653____2dcb35274a(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273021_done___ini_b6258db298 = False
def fn_t2p_rt_core_ts_t2p_top_273021_done___ini_b6258db298(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273021_done___ini_b6258db298"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273021_done___ini_b6258db298, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273021_done___ini_b6258db298:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_273021_done___ini_b6258db298 = True
    try:
        value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_273021____8b11b2fd7f(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274660_done___ini_1d91b99b43 = False
def fn_t2p_rt_core_ts_t2p_top_274660_done___ini_1d91b99b43(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274660_done___ini_1d91b99b43"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274660_done___ini_1d91b99b43, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274660_done___ini_1d91b99b43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_top_274660_done___ini_1d91b99b43 = True
    try:
        value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_274660____bc07410614(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_realmJobFinalizers_404650_51b8e44f86(state):
    "Generated function: fn_t2p_rt_core_ts_realmJobFinalizers_404650_51b8e44f86"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l25_e68f9c066f_1 = _Cell(value_1)
        value_3 = local_t2p_l25_e68f9c066f_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_t2p_top_408730_done___ini_406a7538be(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408730_done___ini_406a7538be"
    try:
        value_1 = fn_t2p_rt_core_ts_t2p_top_408730____aa27e3c4a5(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
