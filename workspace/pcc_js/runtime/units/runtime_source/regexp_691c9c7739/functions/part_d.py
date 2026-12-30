# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29 = False
def fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, local_t2p_l21_5df930dc86_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29"
    if not _by_value:
        local_t2p_l21_5df930dc86_0 = local_t2p_l21_5df930dc86_0._value if not local_t2p_l21_5df930dc86_0._state else local_t2p_l21_5df930dc86_0.get()
    global _linked_fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29, unit_4fb770ef35bb
    if not _linked_fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        _linked_fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29 = True
    try:
        value_2 = local_t2p_l21_5df930dc86_0
        value_3 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, value_2, True)
        value_4 = value_3
        if not value_3:
            value_5 = local_t2p_l21_5df930dc86_0
            value_6 = value_5 >= 97.0
            value_7 = value_6
            if value_6:
                value_8 = local_t2p_l21_5df930dc86_0
                value_9 = value_8 <= 102.0
                value_7 = value_9
            value_4 = value_7
        value_10 = value_4
        if not value_4:
            value_11 = local_t2p_l21_5df930dc86_0
            value_12 = value_11 >= 65.0
            value_13 = value_12
            if value_12:
                value_14 = local_t2p_l21_5df930dc86_0
                value_15 = value_14 <= 70.0
                value_13 = value_15
            value_10 = value_13
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_sourceCodePoint_11200___6f8857ed5e(state, local_t2p_l83_8862fa430a_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_sourceCodePoint_11200___6f8857ed5e"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
    try:
        value_2 = local_t2p_l83_8862fa430a_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = local_t2p_l83_8862fa430a_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = value_8
        if math.isnan(value_9):
            value_9 = 0
        elif math.isinf(value_9):
            value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
        else:
            value_9 = int(value_9)
        value_10 = int(value_9) & ((1 << 64) - 1)
        if value_10 < 0 or value_10 >= len(value_5.cells):
            raise PortableFault(1, None)
        value_11 = value_5.cells[value_10]
        value_11 = value_11._value if not value_11._state else value_11.get()
        local_t2p_l84_b80febd6a6_11 = value_11
        value_13 = None
        try:
            value_15 = local_t2p_l83_8862fa430a_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        value_18 = local_t2p_l83_8862fa430a_0
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
        value_21 = value_20 + 1.0
        if value_13 is not None:
            raise value_13
        value_14._cell(1).value = value_21
        value_22 = local_t2p_l83_8862fa430a_0
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
        value_25 = value_24
        if value_24:
            value_26 = local_t2p_l84_b80febd6a6_11
            value_27 = value_26 >= 55296.0
            value_25 = value_27
        value_28 = value_25
        if value_25:
            value_29 = local_t2p_l84_b80febd6a6_11
            value_30 = value_29 <= 56319.0
            value_28 = value_30
        value_31 = value_28
        if value_28:
            value_32 = local_t2p_l83_8862fa430a_0
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
            value_35 = local_t2p_l83_8862fa430a_0
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = len(value_38.cells)
            value_40 = int(value_39) & ((1 << 64) - 1)
            value_41 = float(value_40)
            value_42 = value_34 < value_41
            value_31 = value_42
        if value_31:
            value_43 = local_t2p_l83_8862fa430a_0
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
            if value_45 is None:
                raise PortableFault(1, None)
            value_46 = value_45._value if not value_45._state else value_45.get()
            value_47 = local_t2p_l83_8862fa430a_0
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
            value_50 = value_49
            if math.isnan(value_50):
                value_50 = 0
            elif math.isinf(value_50):
                value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
            else:
                value_50 = int(value_50)
            value_51 = int(value_50) & ((1 << 64) - 1)
            if value_51 < 0 or value_51 >= len(value_46.cells):
                raise PortableFault(1, None)
            value_52 = value_46.cells[value_51]
            value_52 = value_52._value if not value_52._state else value_52.get()
            local_t2p_l85_d19e62c43f_52 = value_52
            value_54 = local_t2p_l85_d19e62c43f_52
            value_55 = value_54 >= 56320.0
            value_56 = value_55
            if value_55:
                value_57 = local_t2p_l85_d19e62c43f_52
                value_58 = value_57 <= 57343.0
                value_56 = value_58
            if value_56:
                value_59 = None
                try:
                    value_61 = local_t2p_l83_8862fa430a_0
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61._value if not value_61._state else value_61.get()
                    value_60 = value_62
                except PortableFault as value_63:
                    value_59 = value_63
                    value_60 = None
                value_64 = local_t2p_l83_8862fa430a_0
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                value_67 = value_66 + 1.0
                if value_59 is not None:
                    raise value_59
                value_60._cell(1).value = value_67
                value_68 = local_t2p_l84_b80febd6a6_11
                value_69 = value_68 - 55296.0
                value_70 = value_69 * 1024.0
                value_71 = local_t2p_l85_d19e62c43f_52
                value_72 = value_71 - 56320.0
                value_73 = value_70 + value_72
                value_74 = value_73 + 65536.0
                return value_74
            else:
                pass
        else:
            pass
        value_75 = local_t2p_l84_b80febd6a6_11
        return value_75
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c = False
def fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c"
    if not _by_value:
        local_t2p_l121_e79894b9e9_1 = local_t2p_l121_e79894b9e9_1._value if not local_t2p_l121_e79894b9e9_1._state else local_t2p_l121_e79894b9e9_1.get()
    global _linked_fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c = True
    try:
        value_3 = local_t2p_l121_e79894b9e9_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 > 1000000.0
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: regular expression compiled instruction budget exceeded", True)
            value_10 = _Vector([], 0)
            local_t2p_l122_6062ad4e09_10 = _Cell(value_10)
            value_12 = local_t2p_l122_6062ad4e09_10
            value_13 = value_12
            return value_13
        else:
            pass
        value_14 = local_t2p_l121_e79894b9e9_1
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_hasNames_25824____7873aeebf6(state, local_t2p_l216_8c17a7d239_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_hasNames_25824____7873aeebf6"
    if not _by_value:
        local_t2p_l216_8c17a7d239_0 = local_t2p_l216_8c17a7d239_0._value if not local_t2p_l216_8c17a7d239_0._state else local_t2p_l216_8c17a7d239_0.get()
    try:
        local_t2p_l217_b4ca42f6f8_1 = 1.0
        while True:
            value_3 = local_t2p_l217_b4ca42f6f8_1
            value_4 = local_t2p_l216_8c17a7d239_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_6 = (value_5._fields[8].get() if value_5._addressed & (1 << 8) else value_5._fields[8])
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = len(value_7.cells)
            value_9 = int(value_8) & ((1 << 64) - 1)
            value_10 = float(value_9)
            value_11 = value_3 < value_10
            value_12 = value_11
            if not value_12:
                break
            try:
                value_13 = local_t2p_l216_8c17a7d239_0
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = (value_14._fields[8].get() if value_14._addressed & (1 << 8) else value_14._fields[8])
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = local_t2p_l217_b4ca42f6f8_1
                value_18 = value_17
                if math.isnan(value_18):
                    value_18 = 0
                elif math.isinf(value_18):
                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                else:
                    value_18 = int(value_18)
                value_19 = int(value_18) & ((1 << 64) - 1)
                if value_19 < 0 or value_19 >= len(value_16.cells):
                    raise PortableFault(1, None)
                value_20 = value_16.cells[value_19]
                value_20 = value_20._value if not value_20._state else value_20.get()
                value_21 = value_20 != ""
                if value_21:
                    return True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_22 = local_t2p_l217_b4ca42f6f8_1
                value_23 = value_22 + 1.0
                local_t2p_l217_b4ca42f6f8_1 = value_23
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6 = False
def fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6(state, local_t2p_l333_c4a0bbdee7_0, local_t2p_l334_b526001ead_1, local_t2p_l335_a902c26e78_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6"
    if not _by_value:
        local_t2p_l333_c4a0bbdee7_0 = local_t2p_l333_c4a0bbdee7_0._value if not local_t2p_l333_c4a0bbdee7_0._state else local_t2p_l333_c4a0bbdee7_0.get()
        local_t2p_l334_b526001ead_1 = local_t2p_l334_b526001ead_1._value if not local_t2p_l334_b526001ead_1._state else local_t2p_l334_b526001ead_1.get()
        local_t2p_l335_a902c26e78_2 = local_t2p_l335_a902c26e78_2._value if not local_t2p_l335_a902c26e78_2._state else local_t2p_l335_a902c26e78_2.get()
    global _linked_fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6, unit_881de94e997a
    if not _linked_fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        _linked_fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6 = True
    try:
        value_4 = local_t2p_l333_c4a0bbdee7_0
        value_5 = local_t2p_l334_b526001ead_1
        value_6 = local_t2p_l335_a902c26e78_2
        value_7 = unit_881de94e997a.fn_t2p_rt_regexp_ts_charAt_36497____6fb9f9aa6a(state, value_4, value_5, value_6, True)
        value_8 = value_7 > 65535.0
        if value_8:
            value_9 = 2.0
        else:
            value_9 = 1.0
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_flagsOf_46815____deffcf9333(state, local_t2p_l419_2e543eb58d_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_flagsOf_46815____deffcf9333"
    if not _by_value:
        local_t2p_l419_2e543eb58d_0 = local_t2p_l419_2e543eb58d_0._value if not local_t2p_l419_2e543eb58d_0._state else local_t2p_l419_2e543eb58d_0.get()
    try:
        value_2 = local_t2p_l419_2e543eb58d_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        if value_4:
            value_5 = local_t2p_l419_2e543eb58d_0
            if value_5.tag != 7:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
            value_9 = _storage._copy_f170232bf178d6(value_8, False)
            local_t2p_l420_2323411c5e_9 = value_9
            value_11 = local_t2p_l420_2323411c5e_9
            value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
            value_13 = value_12 == 22
            if value_13:
                value_14 = local_t2p_l420_2323411c5e_9
                if value_14.tag != 22:
                    raise PortableFault(1, None)
                value_15 = (value_14._payload[1] if type(value_14._payload) is tuple else value_14._payload[1].get())
                return value_15
            else:
                pass
        else:
            pass
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_advance_53543____e09be18354(state, local_t2p_l503_ed16e6bea3_0, local_t2p_l504_6040cb87d3_1, local_t2p_l505_c54c4e8bce_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_advance_53543____e09be18354"
    if not _by_value:
        local_t2p_l503_ed16e6bea3_0 = local_t2p_l503_ed16e6bea3_0._value if not local_t2p_l503_ed16e6bea3_0._state else local_t2p_l503_ed16e6bea3_0.get()
        local_t2p_l504_6040cb87d3_1 = local_t2p_l504_6040cb87d3_1._value if not local_t2p_l504_6040cb87d3_1._state else local_t2p_l504_6040cb87d3_1.get()
        local_t2p_l505_c54c4e8bce_2 = local_t2p_l505_c54c4e8bce_2._value if not local_t2p_l505_c54c4e8bce_2._state else local_t2p_l505_c54c4e8bce_2.get()
    try:
        value_4 = local_t2p_l504_6040cb87d3_1
        value_5 = local_t2p_l503_ed16e6bea3_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = len(value_6.cells)
        value_8 = int(value_7) & ((1 << 64) - 1)
        value_9 = float(value_8)
        value_10 = value_4 < value_9
        value_11 = value_10
        if value_10:
            value_12 = local_t2p_l505_c54c4e8bce_2
            value_11 = value_12
        if value_11:
            value_14 = local_t2p_l504_6040cb87d3_1
            value_15 = local_t2p_l503_ed16e6bea3_0
            value_16 = local_t2p_l504_6040cb87d3_1
            value_17 = fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6(state, value_15, value_16, True, True)
            value_18 = value_14 + value_17
            value_13 = value_18
        else:
            value_19 = local_t2p_l504_6040cb87d3_1
            value_20 = value_19 + 1.0
            value_13 = value_20
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_iterationResult_55249___13c0ed1c2b = False
def fn_t2p_rt_regexp_ts_iterationResult_55249___13c0ed1c2b(state, local_t2p_l523_dc52ff6926_0, local_t2p_l524_fe15ee999e_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_iterationResult_55249___13c0ed1c2b"
    if not _by_value:
        local_t2p_l523_dc52ff6926_0 = local_t2p_l523_dc52ff6926_0._value if not local_t2p_l523_dc52ff6926_0._state else local_t2p_l523_dc52ff6926_0.get()
        local_t2p_l524_fe15ee999e_1 = local_t2p_l524_fe15ee999e_1._value if not local_t2p_l524_fe15ee999e_1._state else local_t2p_l524_fe15ee999e_1.get()
    global _linked_fn_t2p_rt_regexp_ts_iterationResult_55249___13c0ed1c2b, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_iterationResult_55249___13c0ed1c2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_iterationResult_55249___13c0ed1c2b = True
    try:
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l525_a3d70e171d_3 = value_3
        value_5 = local_t2p_l525_a3d70e171d_3
        value_6 = local_t2p_l523_dc52ff6926_0
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_5, "value", value_6, True)
        value_8 = local_t2p_l525_a3d70e171d_3
        value_9 = local_t2p_l524_fe15ee999e_1
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_8, "done", value_11, True)
        value_13 = local_t2p_l525_a3d70e171d_3
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_substitute_58168____faffd6efa2 = False
def fn_t2p_rt_regexp_ts_substitute_58168____faffd6efa2(state, local_t2p_l545_923cc8f8e1_0, local_t2p_l546_a6850d7b55_1, local_t2p_l547_9596fa1b52_2, local_t2p_l548_ea772ff224_3, local_t2p_l549_ee579b0f4e_4, local_t2p_l550_f2642d36b1_5, local_t2p_l551_4aa9d21e64_6, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_substitute_58168____faffd6efa2"
    if not _by_value:
        local_t2p_l545_923cc8f8e1_0 = local_t2p_l545_923cc8f8e1_0._value if not local_t2p_l545_923cc8f8e1_0._state else local_t2p_l545_923cc8f8e1_0.get()
        local_t2p_l546_a6850d7b55_1 = local_t2p_l546_a6850d7b55_1._value if not local_t2p_l546_a6850d7b55_1._state else local_t2p_l546_a6850d7b55_1.get()
        local_t2p_l547_9596fa1b52_2 = local_t2p_l547_9596fa1b52_2._value if not local_t2p_l547_9596fa1b52_2._state else local_t2p_l547_9596fa1b52_2.get()
        local_t2p_l548_ea772ff224_3 = local_t2p_l548_ea772ff224_3._value if not local_t2p_l548_ea772ff224_3._state else local_t2p_l548_ea772ff224_3.get()
        local_t2p_l549_ee579b0f4e_4 = local_t2p_l549_ee579b0f4e_4._value if not local_t2p_l549_ee579b0f4e_4._state else local_t2p_l549_ee579b0f4e_4.get()
        local_t2p_l550_f2642d36b1_5 = local_t2p_l550_f2642d36b1_5._value if not local_t2p_l550_f2642d36b1_5._state else local_t2p_l550_f2642d36b1_5.get()
        local_t2p_l551_4aa9d21e64_6 = local_t2p_l551_4aa9d21e64_6._value if not local_t2p_l551_4aa9d21e64_6._state else local_t2p_l551_4aa9d21e64_6.get()
    global _linked_fn_t2p_rt_regexp_ts_substitute_58168____faffd6efa2, unit_51fda80c043a, unit_a3f5c78ce292, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_substitute_58168____faffd6efa2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_substitute_58168____faffd6efa2 = True
    try:
        value_8 = local_t2p_l547_9596fa1b52_2
        value_9 = local_t2p_l545_923cc8f8e1_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_8 + value_13
        local_t2p_l552_26016538c9_14 = value_14
        value_16 = local_t2p_l548_ea772ff224_3
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = len(value_17.cells)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = float(value_19)
        local_t2p_l553_2a47907632_20 = value_20
        local_t2p_l554_0f472eb6b2_21 = 0.0
        while True:
            value_23 = local_t2p_l554_0f472eb6b2_21
            value_24 = local_t2p_l550_f2642d36b1_5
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
                value_31 = local_t2p_l550_f2642d36b1_5
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l554_0f472eb6b2_21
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
                local_t2p_l555_dfdcbc3755_36 = value_36
                value_38 = local_t2p_l555_dfdcbc3755_36
                value_39 = value_38 != 36.0
                value_40 = value_39
                if not value_39:
                    value_41 = local_t2p_l554_0f472eb6b2_21
                    value_42 = value_41 + 1.0
                    value_43 = local_t2p_l550_f2642d36b1_5
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43._value if not value_43._state else value_43.get()
                    value_45 = len(value_44.cells)
                    value_46 = int(value_45) & ((1 << 64) - 1)
                    value_47 = float(value_46)
                    value_48 = value_42 >= value_47
                    value_40 = value_48
                if value_40:
                    value_49 = local_t2p_l551_4aa9d21e64_6
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49._value if not value_49._state else value_49.get()
                    value_51 = local_t2p_l555_dfdcbc3755_36
                    value_52 = value_50.capacity
                    try:
                        value_50.cells.append(_Cell(value_51))
                        value_53 = len(value_50.cells)
                        value_50.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                        if value_50.capacity != value_52:
                            value_50.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    raise _Continue()
                else:
                    pass
                value_54 = local_t2p_l550_f2642d36b1_5
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54._value if not value_54._state else value_54.get()
                value_56 = local_t2p_l554_0f472eb6b2_21
                value_57 = value_56 + 1.0
                value_58 = value_57
                if math.isnan(value_58):
                    value_58 = 0
                elif math.isinf(value_58):
                    value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                else:
                    value_58 = int(value_58)
                value_59 = int(value_58) & ((1 << 64) - 1)
                if value_59 < 0 or value_59 >= len(value_55.cells):
                    raise PortableFault(1, None)
                value_60 = value_55.cells[value_59]
                value_60 = value_60._value if not value_60._state else value_60.get()
                local_t2p_l556_15b400df29_60 = value_60
                value_62 = local_t2p_l556_15b400df29_60
                value_63 = value_62 == 36.0
                if value_63:
                    value_64 = local_t2p_l551_4aa9d21e64_6
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64._value if not value_64._state else value_64.get()
                    value_66 = value_65.capacity
                    try:
                        value_65.cells.append(_Cell(36.0))
                        value_67 = len(value_65.cells)
                        value_65.capacity = value_66 if value_67 <= value_66 else max(value_67, max(1, value_66 * 2))
                        if value_65.capacity != value_66:
                            value_65.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_68 = local_t2p_l554_0f472eb6b2_21
                    value_69 = value_68 + 1.0
                    local_t2p_l554_0f472eb6b2_21 = value_69
                else:
                    value_70 = local_t2p_l556_15b400df29_60
                    value_71 = value_70 == 38.0
                    if value_71:
                        value_72 = local_t2p_l551_4aa9d21e64_6
                        value_73 = local_t2p_l545_923cc8f8e1_0
                        value_74 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_72, value_73, True)
                        value_75 = local_t2p_l554_0f472eb6b2_21
                        value_76 = value_75 + 1.0
                        local_t2p_l554_0f472eb6b2_21 = value_76
                    else:
                        value_77 = local_t2p_l556_15b400df29_60
                        value_78 = value_77 == 96.0
                        if value_78:
                            local_t2p_l557_e2803761bd_78 = 0.0
                            while True:
                                value_80 = local_t2p_l557_e2803761bd_78
                                value_81 = local_t2p_l547_9596fa1b52_2
                                value_82 = value_80 < value_81
                                value_83 = value_82
                                if not value_83:
                                    break
                                try:
                                    def value_84():
                                        nonlocal local_t2p_l545_923cc8f8e1_0, local_t2p_l546_a6850d7b55_1, local_t2p_l547_9596fa1b52_2, local_t2p_l548_ea772ff224_3, local_t2p_l549_ee579b0f4e_4, local_t2p_l550_f2642d36b1_5, local_t2p_l551_4aa9d21e64_6, local_t2p_l552_26016538c9_14, local_t2p_l553_2a47907632_20, local_t2p_l554_0f472eb6b2_21, local_t2p_l555_dfdcbc3755_36, local_t2p_l556_15b400df29_60, local_t2p_l557_e2803761bd_78
                                        value_85 = local_t2p_l551_4aa9d21e64_6
                                        if value_85 is None:
                                            raise PortableFault(1, None)
                                        value_86 = value_85._value if not value_85._state else value_85.get()
                                        value_87 = local_t2p_l546_a6850d7b55_1
                                        if value_87 is None:
                                            raise PortableFault(1, None)
                                        value_88 = value_87._value if not value_87._state else value_87.get()
                                        value_89 = local_t2p_l557_e2803761bd_78
                                        value_90 = value_89
                                        if math.isnan(value_90):
                                            value_90 = 0
                                        elif math.isinf(value_90):
                                            value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                                        else:
                                            value_90 = int(value_90)
                                        value_91 = int(value_90) & ((1 << 64) - 1)
                                        if value_91 < 0 or value_91 >= len(value_88.cells):
                                            raise PortableFault(1, None)
                                        value_92 = value_88.cells[value_91]
                                        value_92 = value_92._value if not value_92._state else value_92.get()
                                        value_93 = value_86.capacity
                                        try:
                                            value_86.cells.append(_Cell(value_92))
                                            value_94 = len(value_86.cells)
                                            value_86.capacity = value_93 if value_94 <= value_93 else max(value_94, max(1, value_93 * 2))
                                            if value_86.capacity != value_93:
                                                value_86.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    value_84()
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    def value_95():
                                        nonlocal local_t2p_l545_923cc8f8e1_0, local_t2p_l546_a6850d7b55_1, local_t2p_l547_9596fa1b52_2, local_t2p_l548_ea772ff224_3, local_t2p_l549_ee579b0f4e_4, local_t2p_l550_f2642d36b1_5, local_t2p_l551_4aa9d21e64_6, local_t2p_l552_26016538c9_14, local_t2p_l553_2a47907632_20, local_t2p_l554_0f472eb6b2_21, local_t2p_l555_dfdcbc3755_36, local_t2p_l556_15b400df29_60, local_t2p_l557_e2803761bd_78
                                        value_96 = local_t2p_l557_e2803761bd_78
                                        value_97 = value_96 + 1.0
                                        local_t2p_l557_e2803761bd_78 = value_97
                                    value_95()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                            value_98 = local_t2p_l554_0f472eb6b2_21
                            value_99 = value_98 + 1.0
                            local_t2p_l554_0f472eb6b2_21 = value_99
                        else:
                            value_100 = local_t2p_l556_15b400df29_60
                            value_101 = value_100 == 39.0
                            if value_101:
                                def value_102():
                                    nonlocal local_t2p_l545_923cc8f8e1_0, local_t2p_l546_a6850d7b55_1, local_t2p_l547_9596fa1b52_2, local_t2p_l548_ea772ff224_3, local_t2p_l549_ee579b0f4e_4, local_t2p_l550_f2642d36b1_5, local_t2p_l551_4aa9d21e64_6, local_t2p_l552_26016538c9_14, local_t2p_l553_2a47907632_20, local_t2p_l554_0f472eb6b2_21, local_t2p_l555_dfdcbc3755_36, local_t2p_l556_15b400df29_60
                                    value_103 = local_t2p_l552_26016538c9_14
                                    local_t2p_l558_a50ee4c0e6_103 = value_103
                                    while True:
                                        value_105 = local_t2p_l558_a50ee4c0e6_103
                                        value_106 = local_t2p_l546_a6850d7b55_1
                                        if value_106 is None:
                                            raise PortableFault(1, None)
                                        value_107 = value_106._value if not value_106._state else value_106.get()
                                        value_108 = len(value_107.cells)
                                        value_109 = int(value_108) & ((1 << 64) - 1)
                                        value_110 = float(value_109)
                                        value_111 = value_105 < value_110
                                        value_112 = value_111
                                        if not value_112:
                                            break
                                        try:
                                            value_113 = local_t2p_l551_4aa9d21e64_6
                                            if value_113 is None:
                                                raise PortableFault(1, None)
                                            value_114 = value_113._value if not value_113._state else value_113.get()
                                            value_115 = local_t2p_l546_a6850d7b55_1
                                            if value_115 is None:
                                                raise PortableFault(1, None)
                                            value_116 = value_115._value if not value_115._state else value_115.get()
                                            value_117 = local_t2p_l558_a50ee4c0e6_103
                                            value_118 = value_117
                                            if math.isnan(value_118):
                                                value_118 = 0
                                            elif math.isinf(value_118):
                                                value_118 = ((1 << 64) - 1) if value_118 > 0 else 0
                                            else:
                                                value_118 = int(value_118)
                                            value_119 = int(value_118) & ((1 << 64) - 1)
                                            if value_119 < 0 or value_119 >= len(value_116.cells):
                                                raise PortableFault(1, None)
                                            value_120 = value_116.cells[value_119]
                                            value_120 = value_120._value if not value_120._state else value_120.get()
                                            value_121 = value_114.capacity
                                            try:
                                                value_114.cells.append(_Cell(value_120))
                                                value_122 = len(value_114.cells)
                                                value_114.capacity = value_121 if value_122 <= value_121 else max(value_122, max(1, value_121 * 2))
                                                if value_114.capacity != value_121:
                                                    value_114.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            value_123 = local_t2p_l558_a50ee4c0e6_103
                                            value_124 = value_123 + 1.0
                                            local_t2p_l558_a50ee4c0e6_103 = value_124
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                                value_102()
                                value_125 = local_t2p_l554_0f472eb6b2_21
                                value_126 = value_125 + 1.0
                                local_t2p_l554_0f472eb6b2_21 = value_126
                            else:
                                value_127 = local_t2p_l556_15b400df29_60
                                value_128 = value_127 >= 48.0
                                value_129 = value_128
                                if value_128:
                                    value_130 = local_t2p_l556_15b400df29_60
                                    value_131 = value_130 <= 57.0
                                    value_129 = value_131
                                if value_129:
                                    def value_132():
                                        nonlocal local_t2p_l545_923cc8f8e1_0, local_t2p_l546_a6850d7b55_1, local_t2p_l547_9596fa1b52_2, local_t2p_l548_ea772ff224_3, local_t2p_l549_ee579b0f4e_4, local_t2p_l550_f2642d36b1_5, local_t2p_l551_4aa9d21e64_6, local_t2p_l552_26016538c9_14, local_t2p_l553_2a47907632_20, local_t2p_l554_0f472eb6b2_21, local_t2p_l555_dfdcbc3755_36, local_t2p_l556_15b400df29_60
                                        value_133 = local_t2p_l556_15b400df29_60
                                        value_134 = value_133 - 48.0
                                        local_t2p_l559_2c535902bc_134 = value_134
                                        local_t2p_l560_5d6fc149fa_135 = 1.0
                                        value_137 = local_t2p_l554_0f472eb6b2_21
                                        value_138 = value_137 + 2.0
                                        value_139 = local_t2p_l550_f2642d36b1_5
                                        if value_139 is None:
                                            raise PortableFault(1, None)
                                        value_140 = value_139._value if not value_139._state else value_139.get()
                                        value_141 = len(value_140.cells)
                                        value_142 = int(value_141) & ((1 << 64) - 1)
                                        value_143 = float(value_142)
                                        value_144 = value_138 < value_143
                                        value_145 = value_144
                                        if value_144:
                                            value_146 = local_t2p_l550_f2642d36b1_5
                                            if value_146 is None:
                                                raise PortableFault(1, None)
                                            value_147 = value_146._value if not value_146._state else value_146.get()
                                            value_148 = local_t2p_l554_0f472eb6b2_21
                                            value_149 = value_148 + 2.0
                                            value_150 = value_149
                                            if math.isnan(value_150):
                                                value_150 = 0
                                            elif math.isinf(value_150):
                                                value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
                                            else:
                                                value_150 = int(value_150)
                                            value_151 = int(value_150) & ((1 << 64) - 1)
                                            if value_151 < 0 or value_151 >= len(value_147.cells):
                                                raise PortableFault(1, None)
                                            value_152 = value_147.cells[value_151]
                                            value_152 = value_152._value if not value_152._state else value_152.get()
                                            value_153 = value_152 >= 48.0
                                            value_145 = value_153
                                        value_154 = value_145
                                        if value_145:
                                            value_155 = local_t2p_l550_f2642d36b1_5
                                            if value_155 is None:
                                                raise PortableFault(1, None)
                                            value_156 = value_155._value if not value_155._state else value_155.get()
                                            value_157 = local_t2p_l554_0f472eb6b2_21
                                            value_158 = value_157 + 2.0
                                            value_159 = value_158
                                            if math.isnan(value_159):
                                                value_159 = 0
                                            elif math.isinf(value_159):
                                                value_159 = ((1 << 64) - 1) if value_159 > 0 else 0
                                            else:
                                                value_159 = int(value_159)
                                            value_160 = int(value_159) & ((1 << 64) - 1)
                                            if value_160 < 0 or value_160 >= len(value_156.cells):
                                                raise PortableFault(1, None)
                                            value_161 = value_156.cells[value_160]
                                            value_161 = value_161._value if not value_161._state else value_161.get()
                                            value_162 = value_161 <= 57.0
                                            value_154 = value_162
                                        if value_154:
                                            value_163 = local_t2p_l559_2c535902bc_134
                                            value_164 = value_163 * 10.0
                                            value_165 = local_t2p_l550_f2642d36b1_5
                                            if value_165 is None:
                                                raise PortableFault(1, None)
                                            value_166 = value_165._value if not value_165._state else value_165.get()
                                            value_167 = local_t2p_l554_0f472eb6b2_21
                                            value_168 = value_167 + 2.0
                                            value_169 = value_168
                                            if math.isnan(value_169):
                                                value_169 = 0
                                            elif math.isinf(value_169):
                                                value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                                            else:
                                                value_169 = int(value_169)
                                            value_170 = int(value_169) & ((1 << 64) - 1)
                                            if value_170 < 0 or value_170 >= len(value_166.cells):
                                                raise PortableFault(1, None)
                                            value_171 = value_166.cells[value_170]
                                            value_171 = value_171._value if not value_171._state else value_171.get()
                                            value_172 = value_171 - 48.0
                                            value_173 = value_164 + value_172
                                            local_t2p_l561_b018810c9d_173 = value_173
                                            value_175 = local_t2p_l561_b018810c9d_173
                                            value_176 = value_175 >= 1.0
                                            value_177 = value_176
                                            if value_176:
                                                value_178 = local_t2p_l561_b018810c9d_173
                                                value_179 = local_t2p_l553_2a47907632_20
                                                value_180 = value_178 <= value_179
                                                value_177 = value_180
                                            if value_177:
                                                value_181 = local_t2p_l561_b018810c9d_173
                                                local_t2p_l559_2c535902bc_134 = value_181
                                                local_t2p_l560_5d6fc149fa_135 = 2.0
                                            else:
                                                pass
                                        else:
                                            pass
                                        value_182 = local_t2p_l559_2c535902bc_134
                                        value_183 = value_182 >= 1.0
                                        value_184 = value_183
                                        if value_183:
                                            value_185 = local_t2p_l559_2c535902bc_134
                                            value_186 = local_t2p_l553_2a47907632_20
                                            value_187 = value_185 <= value_186
                                            value_184 = value_187
                                        if value_184:
                                            value_188 = local_t2p_l548_ea772ff224_3
                                            if value_188 is None:
                                                raise PortableFault(1, None)
                                            value_189 = value_188._value if not value_188._state else value_188.get()
                                            value_190 = local_t2p_l559_2c535902bc_134
                                            value_191 = value_190 - 1.0
                                            value_192 = value_191
                                            if math.isnan(value_192):
                                                value_192 = 0
                                            elif math.isinf(value_192):
                                                value_192 = ((1 << 64) - 1) if value_192 > 0 else 0
                                            else:
                                                value_192 = int(value_192)
                                            value_193 = int(value_192) & ((1 << 64) - 1)
                                            if value_193 < 0 or value_193 >= len(value_189.cells):
                                                raise PortableFault(1, None)
                                            value_194 = value_189.cells[value_193]
                                            value_194 = value_194._value if not value_194._state else value_194.get()
                                            local_t2p_l562_5ff29ab6b7_194 = value_194
                                            value_196 = local_t2p_l562_5ff29ab6b7_194
                                            value_197 = value_196.tag
                                            value_198 = value_197 != 0
                                            if value_198:
                                                value_199 = local_t2p_l551_4aa9d21e64_6
                                                value_200 = local_t2p_l562_5ff29ab6b7_194
                                                value_201 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_200, True)
                                                value_202 = value_201.encode('utf-16-le')
                                                def value_203(raw):
                                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                value_204 = value_203(value_202)
                                                local_t2p_l563_4270d02cdb_204 = _Cell(value_204)
                                                value_206 = local_t2p_l563_4270d02cdb_204
                                                value_207 = value_206
                                                value_208 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_199, value_207, True)
                                            else:
                                                pass
                                            value_209 = local_t2p_l554_0f472eb6b2_21
                                            value_210 = local_t2p_l560_5d6fc149fa_135
                                            value_211 = value_209 + value_210
                                            local_t2p_l554_0f472eb6b2_21 = value_211
                                        else:
                                            value_212 = local_t2p_l551_4aa9d21e64_6
                                            if value_212 is None:
                                                raise PortableFault(1, None)
                                            value_213 = value_212._value if not value_212._state else value_212.get()
                                            value_214 = local_t2p_l555_dfdcbc3755_36
                                            value_215 = value_213.capacity
                                            try:
                                                value_213.cells.append(_Cell(value_214))
                                                value_216 = len(value_213.cells)
                                                value_213.capacity = value_215 if value_216 <= value_215 else max(value_216, max(1, value_215 * 2))
                                                if value_213.capacity != value_215:
                                                    value_213.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                    value_132()
                                else:
                                    def value_217():
                                        nonlocal local_t2p_l545_923cc8f8e1_0, local_t2p_l546_a6850d7b55_1, local_t2p_l547_9596fa1b52_2, local_t2p_l548_ea772ff224_3, local_t2p_l549_ee579b0f4e_4, local_t2p_l550_f2642d36b1_5, local_t2p_l551_4aa9d21e64_6, local_t2p_l552_26016538c9_14, local_t2p_l553_2a47907632_20, local_t2p_l554_0f472eb6b2_21, local_t2p_l555_dfdcbc3755_36, local_t2p_l556_15b400df29_60
                                        value_218 = local_t2p_l556_15b400df29_60
                                        value_219 = value_218 == 60.0
                                        value_220 = value_219
                                        if value_219:
                                            value_221 = local_t2p_l549_ee579b0f4e_4
                                            value_222 = value_221.tag
                                            value_223 = value_222 != 0
                                            value_220 = value_223
                                        if value_220:
                                            value_224 = local_t2p_l554_0f472eb6b2_21
                                            value_225 = value_224 + 2.0
                                            local_t2p_l564_efa1141083_225 = value_225
                                            while True:
                                                value_227 = local_t2p_l564_efa1141083_225
                                                value_228 = local_t2p_l550_f2642d36b1_5
                                                if value_228 is None:
                                                    raise PortableFault(1, None)
                                                value_229 = value_228._value if not value_228._state else value_228.get()
                                                value_230 = len(value_229.cells)
                                                value_231 = int(value_230) & ((1 << 64) - 1)
                                                value_232 = float(value_231)
                                                value_233 = value_227 < value_232
                                                value_234 = value_233
                                                if value_233:
                                                    value_235 = local_t2p_l550_f2642d36b1_5
                                                    if value_235 is None:
                                                        raise PortableFault(1, None)
                                                    value_236 = value_235._value if not value_235._state else value_235.get()
                                                    value_237 = local_t2p_l564_efa1141083_225
                                                    value_238 = value_237
                                                    if math.isnan(value_238):
                                                        value_238 = 0
                                                    elif math.isinf(value_238):
                                                        value_238 = ((1 << 64) - 1) if value_238 > 0 else 0
                                                    else:
                                                        value_238 = int(value_238)
                                                    value_239 = int(value_238) & ((1 << 64) - 1)
                                                    if value_239 < 0 or value_239 >= len(value_236.cells):
                                                        raise PortableFault(1, None)
                                                    value_240 = value_236.cells[value_239]
                                                    value_240 = value_240._value if not value_240._state else value_240.get()
                                                    value_241 = value_240 != 62.0
                                                    value_234 = value_241
                                                value_242 = value_234
                                                if not value_242:
                                                    break
                                                try:
                                                    value_243 = local_t2p_l564_efa1141083_225
                                                    value_244 = value_243 + 1.0
                                                    local_t2p_l564_efa1141083_225 = value_244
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
                                            value_245 = local_t2p_l564_efa1141083_225
                                            value_246 = local_t2p_l550_f2642d36b1_5
                                            if value_246 is None:
                                                raise PortableFault(1, None)
                                            value_247 = value_246._value if not value_246._state else value_246.get()
                                            value_248 = len(value_247.cells)
                                            value_249 = int(value_248) & ((1 << 64) - 1)
                                            value_250 = float(value_249)
                                            value_251 = value_245 >= value_250
                                            if value_251:
                                                value_252 = local_t2p_l551_4aa9d21e64_6
                                                if value_252 is None:
                                                    raise PortableFault(1, None)
                                                value_253 = value_252._value if not value_252._state else value_252.get()
                                                value_254 = local_t2p_l555_dfdcbc3755_36
                                                value_255 = value_253.capacity
                                                try:
                                                    value_253.cells.append(_Cell(value_254))
                                                    value_256 = len(value_253.cells)
                                                    value_253.capacity = value_255 if value_256 <= value_255 else max(value_256, max(1, value_255 * 2))
                                                    if value_253.capacity != value_255:
                                                        value_253.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                            else:
                                                value_257 = local_t2p_l549_ee579b0f4e_4
                                                value_258 = local_t2p_l550_f2642d36b1_5
                                                if value_258 is None:
                                                    raise PortableFault(1, None)
                                                value_259 = value_258._value if not value_258._state else value_258.get()
                                                value_260 = local_t2p_l554_0f472eb6b2_21
                                                value_261 = value_260 + 2.0
                                                value_262 = value_261
                                                if math.isnan(value_262):
                                                    value_262 = 0
                                                elif math.isinf(value_262):
                                                    value_262 = ((1 << 64) - 1) if value_262 > 0 else 0
                                                else:
                                                    value_262 = int(value_262)
                                                value_263 = int(value_262) & ((1 << 64) - 1)
                                                value_264 = local_t2p_l564_efa1141083_225
                                                value_265 = value_264
                                                if math.isnan(value_265):
                                                    value_265 = 0
                                                elif math.isinf(value_265):
                                                    value_265 = ((1 << 64) - 1) if value_265 > 0 else 0
                                                else:
                                                    value_265 = int(value_265)
                                                value_266 = int(value_265) & ((1 << 64) - 1)
                                                if value_263 < 0 or value_266 < value_263 or value_266 > len(value_259.cells):
                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                value_267 = bytearray()
                                                for value_268 in range(value_263, value_266):
                                                    value_269 = value_259.cells[value_268]
                                                    value_269 = value_269._value if not value_269._state else value_269.get()
                                                    if not (0 <= value_269 <= 65535) or int(value_269) != value_269:
                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                    value_270 = int(value_269)
                                                    value_267.append(value_270 & 255)
                                                    value_267.append(value_270 >> 8)
                                                try:
                                                    value_271 = value_267.decode('utf-16-le')
                                                except UnicodeDecodeError:
                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                value_272 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_257, value_271, True)
                                                local_t2p_l565_579a05e406_272 = value_272
                                                value_274 = local_t2p_l565_579a05e406_272
                                                value_275 = value_274.tag
                                                value_276 = value_275 != 0
                                                if value_276:
                                                    value_277 = local_t2p_l551_4aa9d21e64_6
                                                    value_278 = local_t2p_l565_579a05e406_272
                                                    value_279 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_278, True)
                                                    value_280 = value_279.encode('utf-16-le')
                                                    def value_281(raw):
                                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                    value_282 = value_281(value_280)
                                                    local_t2p_l566_9f1d9cc683_282 = _Cell(value_282)
                                                    value_284 = local_t2p_l566_9f1d9cc683_282
                                                    value_285 = value_284
                                                    value_286 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_277, value_285, True)
                                                else:
                                                    pass
                                                value_287 = local_t2p_l564_efa1141083_225
                                                local_t2p_l554_0f472eb6b2_21 = value_287
                                        else:
                                            value_288 = local_t2p_l551_4aa9d21e64_6
                                            if value_288 is None:
                                                raise PortableFault(1, None)
                                            value_289 = value_288._value if not value_288._state else value_288.get()
                                            value_290 = local_t2p_l555_dfdcbc3755_36
                                            value_291 = value_289.capacity
                                            try:
                                                value_289.cells.append(_Cell(value_290))
                                                value_292 = len(value_289.cells)
                                                value_289.capacity = value_291 if value_292 <= value_291 else max(value_292, max(1, value_291 * 2))
                                                if value_289.capacity != value_291:
                                                    value_289.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                    value_217()
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_293 = local_t2p_l554_0f472eb6b2_21
                value_294 = value_293 + 1.0
                local_t2p_l554_0f472eb6b2_21 = value_294
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e = False
def fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e(state, local_t2p_l628_7e537a3793_0, local_t2p_l629_84820646ce_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e"
    if not _by_value:
        local_t2p_l628_7e537a3793_0 = local_t2p_l628_7e537a3793_0._value if not local_t2p_l628_7e537a3793_0._state else local_t2p_l628_7e537a3793_0.get()
    global _linked_fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e, unit_881de94e997a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e = True
    try:
        value_3 = local_t2p_l628_7e537a3793_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = local_t2p_l628_7e537a3793_0
            value_7 = unit_881de94e997a.fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364(state, value_6, True)
            value_8 = value_7 + ""
            value_9 = "RegExp.prototype.flags getter called on non-object " + value_8
            value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_9, True)
            return value_10
        else:
            pass
        value_11 = [_Cell(item) for item in ("hasIndices", "global", "ignoreCase", "multiline", "dotAll", "unicode",)]
        value_12 = _Vector(value_11, 6)
        local_t2p_l630_3cf3c6f06c_12 = _Cell(value_12)
        value_14 = local_t2p_l630_3cf3c6f06c_12
        value_15 = value_14
        local_t2p_l631_a651988f89_15 = value_15
        local_t2p_l632_8be0073996_16 = "dgimsu"
        local_t2p_l633_e0a42c7c9f_17 = ""
        value_19 = local_t2p_l632_8be0073996_16
        value_20 = value_19.encode('utf-16-le')
        def value_21(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_22 = value_21(value_20)
        local_t2p_l634_a026369f9e_22 = _Cell(value_22)
        value_24 = local_t2p_l634_a026369f9e_22
        value_25 = value_24
        local_t2p_l635_82f0ee5a18_25 = value_25
        local_t2p_l636_6650c94c34_26 = 0.0
        while True:
            value_28 = local_t2p_l636_6650c94c34_26
            value_29 = local_t2p_l631_a651988f89_15
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = len(value_30.cells)
            value_32 = int(value_31) & ((1 << 64) - 1)
            value_33 = float(value_32)
            value_34 = value_28 < value_33
            value_35 = value_34
            if not value_35:
                break
            try:
                value_36 = local_t2p_l628_7e537a3793_0
                value_37 = local_t2p_l631_a651988f89_15
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = local_t2p_l636_6650c94c34_26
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
                value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, value_42, True)
                value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
                if value_44:
                    value_45 = local_t2p_l633_e0a42c7c9f_17
                    value_46 = local_t2p_l635_82f0ee5a18_25
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = local_t2p_l636_6650c94c34_26
                    value_49 = value_48
                    if math.isnan(value_49):
                        value_49 = 0
                    elif math.isinf(value_49):
                        value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                    else:
                        value_49 = int(value_49)
                    value_50 = int(value_49) & ((1 << 64) - 1)
                    value_51 = local_t2p_l636_6650c94c34_26
                    value_52 = value_51 + 1.0
                    value_53 = value_52
                    if math.isnan(value_53):
                        value_53 = 0
                    elif math.isinf(value_53):
                        value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                    else:
                        value_53 = int(value_53)
                    value_54 = int(value_53) & ((1 << 64) - 1)
                    if value_50 < 0 or value_54 < value_50 or value_54 > len(value_47.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_55 = bytearray()
                    for value_56 in range(value_50, value_54):
                        value_57 = value_47.cells[value_56]
                        value_57 = value_57._value if not value_57._state else value_57.get()
                        if not (0 <= value_57 <= 65535) or int(value_57) != value_57:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_58 = int(value_57)
                        value_55.append(value_58 & 255)
                        value_55.append(value_58 >> 8)
                    try:
                        value_59 = value_55.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_60 = value_45 + value_59
                    local_t2p_l633_e0a42c7c9f_17 = value_60
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_61 = local_t2p_l636_6650c94c34_26
                value_62 = value_61 + 1.0
                local_t2p_l636_6650c94c34_26 = value_62
            except _Continue:
                continue
            except _Break:
                break
        value_63 = local_t2p_l628_7e537a3793_0
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "sticky", True)
        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_64, True)
        local_t2p_l637_47b830c661_65 = value_65
        value_67 = local_t2p_l628_7e537a3793_0
        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "unicodeSets", True)
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_68, True)
        local_t2p_l638_6444e06f1d_69 = value_69
        value_71 = local_t2p_l638_6444e06f1d_69
        if value_71:
            value_72 = local_t2p_l633_e0a42c7c9f_17
            value_73 = value_72 + "v"
            local_t2p_l633_e0a42c7c9f_17 = value_73
        else:
            pass
        value_74 = local_t2p_l637_47b830c661_65
        if value_74:
            value_75 = local_t2p_l633_e0a42c7c9f_17
            value_76 = value_75 + "y"
            local_t2p_l633_e0a42c7c9f_17 = value_76
        else:
            pass
        value_77 = local_t2p_l633_e0a42c7c9f_17
        value_78 = value_77
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
        return value_79
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_68877____a477e4f4e1 = False
def fn_t2p_rt_regexp_ts_t2p_top_68877____a477e4f4e1(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68877____a477e4f4e1"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68877____a477e4f4e1, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68877____a477e4f4e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68877____a477e4f4e1 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6(state, "i", True)
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get ignoreCase", 0.0, value_2, True)
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_1, "ignoreCase", value_3, value_4, False, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_legacyFoldRows_2260___i_ba265547d0(state):
    "Generated function: fn_t2p_rt_regexp_ts_legacyFoldRows_2260___i_ba265547d0"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l4_683efe3e44_1 = _Cell(value_1)
        value_3 = local_t2p_l4_683efe3e44_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
