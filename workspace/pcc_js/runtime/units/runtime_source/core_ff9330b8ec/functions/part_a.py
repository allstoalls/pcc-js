# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_core_ts_nameBucket_20010____3bbcd48bfc(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_nameBucket_20010____3bbcd48bfc"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
        local_t2p_l102_cfdbf1cea5_1 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
    try:
        value_3 = local_t2p_l102_cfdbf1cea5_1
        value_4 = value_3.encode('utf-16-le')
        def value_5(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_6 = value_5(value_4)
        local_t2p_l103_c6600a5705_6 = _Cell(value_6)
        value_8 = local_t2p_l103_c6600a5705_6
        value_9 = value_8
        local_t2p_l104_7e36effbcb_9 = value_9
        value_11 = local_t2p_l104_7e36effbcb_9
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = len(value_12.cells)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        local_t2p_l105_94afa48e74_15 = value_15
        value_17 = local_t2p_l105_94afa48e74_15
        local_t2p_l106_ce297db04e_17 = value_17
        value_19 = local_t2p_l105_94afa48e74_15
        value_20 = value_19 - 1.0
        local_t2p_l107_4e12ac27c8_20 = value_20
        while True:
            value_22 = local_t2p_l107_4e12ac27c8_20
            value_23 = value_22 >= 0.0
            value_24 = value_23
            if value_23:
                value_25 = local_t2p_l107_4e12ac27c8_20
                value_26 = local_t2p_l105_94afa48e74_15
                value_27 = value_26 - 4.0
                value_28 = value_25 >= value_27
                value_24 = value_28
            value_29 = value_24
            if not value_29:
                break
            try:
                value_30 = local_t2p_l106_ce297db04e_17
                value_31 = value_30 * 31.0
                value_32 = local_t2p_l104_7e36effbcb_9
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = local_t2p_l107_4e12ac27c8_20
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
                value_38 = value_31 + value_37
                local_t2p_l106_ce297db04e_17 = value_38
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_39 = local_t2p_l107_4e12ac27c8_20
                value_40 = value_39 - 1.0
                local_t2p_l107_4e12ac27c8_20 = value_40
            except _Continue:
                continue
            except _Break:
                break
        value_41 = local_t2p_l101_11840e347f_0
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = local_t2p_l106_ce297db04e_17
        value_46 = local_t2p_l101_11840e347f_0
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
        if value_48 is None:
            raise PortableFault(1, None)
        value_49 = value_48._value if not value_48._state else value_48.get()
        value_50 = len(value_49.cells)
        value_51 = int(value_50) & ((1 << 64) - 1)
        value_52 = float(value_51)
        if value_52 == 0.0:
            value_53 = float('nan')
        else:
            try:
                value_53 = math.fmod(value_45, value_52)
            except ValueError:
                value_53 = float('nan')
        value_54 = value_53
        if math.isnan(value_54):
            value_54 = 0
        elif math.isinf(value_54):
            value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
        else:
            value_54 = int(value_54)
        value_55 = int(value_54) & ((1 << 64) - 1)
        if value_55 < 0 or value_55 >= len(value_44.cells):
            raise PortableFault(1, None)
        value_56 = value_44.cells[value_55]
        value_56 = value_56._value if not value_56._state else value_56.get()
        return value_56
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_2bc1a158a3 = False
def fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_2bc1a158a3(state, local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_2bc1a158a3"
    if not _by_value:
        local_t2p_l129_56603719a4_0 = local_t2p_l129_56603719a4_0._value if not local_t2p_l129_56603719a4_0._state else local_t2p_l129_56603719a4_0.get()
        local_t2p_l130_57da4bd172_1 = local_t2p_l130_57da4bd172_1._value if not local_t2p_l130_57da4bd172_1._state else local_t2p_l130_57da4bd172_1.get()
        local_t2p_l131_8161343142_2 = local_t2p_l131_8161343142_2._value if not local_t2p_l131_8161343142_2._state else local_t2p_l131_8161343142_2.get()
    global _linked_fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_2bc1a158a3, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_2bc1a158a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_2bc1a158a3 = True
    try:
        value_4 = local_t2p_l129_56603719a4_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l129_56603719a4_0
            value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_8, True)
            value_10 = not (value_9)
            value_7 = value_10
        if value_7:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native callable property boundary needs a function", True)
            return value_11
        else:
            pass
        value_12 = None
        try:
            value_14 = local_t2p_l129_56603719a4_0
            if value_14.tag != 7:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_13 = value_16
        except PortableFault as value_17:
            value_12 = value_17
            value_13 = None
        value_18 = local_t2p_l130_57da4bd172_1
        if value_12 is not None:
            raise value_12
        value_13._cell(11).value = value_18
        value_19 = None
        try:
            value_21 = local_t2p_l129_56603719a4_0
            if value_21.tag != 7:
                raise PortableFault(1, None)
            value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_20 = value_23
        except PortableFault as value_24:
            value_19 = value_24
            value_20 = None
        value_25 = local_t2p_l131_8161343142_2
        if value_19 is not None:
            raise value_19
        value_20._cell(12).value = value_25
        value_26 = local_t2p_l129_56603719a4_0
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64 = False
def fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64"
    if not _by_value:
        local_t2p_l139_5521bc3a57_0 = local_t2p_l139_5521bc3a57_0._value if not local_t2p_l139_5521bc3a57_0._state else local_t2p_l139_5521bc3a57_0.get()
        local_t2p_l140_e536a2cffc_1 = local_t2p_l140_e536a2cffc_1._value if not local_t2p_l140_e536a2cffc_1._state else local_t2p_l140_e536a2cffc_1.get()
    global _linked_fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64, unit_73e301235121, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64 = True
    try:
        value_3 = local_t2p_l139_5521bc3a57_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: symbol property inventory needs an object", True)
            return value_6
        else:
            pass
        value_7 = local_t2p_l139_5521bc3a57_0
        if value_7.tag != 7:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[13].get() if value_9._addressed & (1 << 13) else value_9._fields[13])
        local_t2p_l141_870182163f_10 = _Cell(value_10)
        value_12 = local_t2p_l139_5521bc3a57_0
        if value_12.tag != 7:
            raise PortableFault(1, None)
        value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
        value_16 = _storage._copy_f170232bf178d6(value_15, False)
        local_t2p_l142_7614050236_16 = value_16
        value_18 = local_t2p_l142_7614050236_16
        value_19 = _storage._read_tag_f170232bf178d6(value_18, None)
        value_20 = value_19 == 32
        if value_20:
            value_21 = local_t2p_l142_7614050236_16
            if value_21.tag != 32:
                raise PortableFault(1, None)
            value_22 = (value_21._payload[5] if type(value_21._payload) is tuple else value_21._payload[5].get())
            local_t2p_l141_870182163f_10._value = value_22
            local_t2p_l141_870182163f_10._state = 0
        else:
            value_23 = local_t2p_l139_5521bc3a57_0
            if value_23.tag != 7:
                raise PortableFault(1, None)
            value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = (value_25._fields[11].get() if value_25._addressed & (1 << 11) else value_25._fields[11])
            value_27 = value_26 == ""
            if value_27:
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: symbol property inventory needs an explicit native boundary", True)
                return value_28
            else:
                pass
        local_t2p_l143_6d81c35155_28 = 0.0
        while True:
            value_30 = local_t2p_l143_6d81c35155_28
            value_31 = local_t2p_l140_e536a2cffc_1
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = len(value_32.cells)
            value_34 = int(value_33) & ((1 << 64) - 1)
            value_35 = float(value_34)
            value_36 = value_30 < value_35
            value_37 = value_36
            if not value_37:
                break
            try:
                value_38 = local_t2p_l140_e536a2cffc_1
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = local_t2p_l143_6d81c35155_28
                value_41 = value_40
                if math.isnan(value_41):
                    value_41 = 0
                elif math.isinf(value_41):
                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                else:
                    value_41 = int(value_41)
                value_42 = int(value_41) & ((1 << 64) - 1)
                if value_42 < 0 or value_42 >= len(value_39.cells):
                    raise PortableFault(1, None)
                value_43 = value_39.cells[value_42]
                value_43 = value_43._value if not value_43._state else value_43.get()
                local_t2p_l144_afba9a0f90_43 = value_43
                value_45 = local_t2p_l144_afba9a0f90_43
                value_46 = value_45.tag
                value_47 = value_46 != 6
                if value_47:
                    value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native symbol inventory needs Symbol identities", True)
                    return value_48
                else:
                    pass
                value_49 = local_t2p_l141_870182163f_10._value if not local_t2p_l141_870182163f_10._state else local_t2p_l141_870182163f_10.get()
                value_50 = local_t2p_l144_afba9a0f90_43
                value_51 = unit_73e301235121.fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a(state, value_49, value_50, True)
                value_52 = not (value_51)
                if value_52:
                    value_53 = local_t2p_l141_870182163f_10._value if not local_t2p_l141_870182163f_10._state else local_t2p_l141_870182163f_10.get()
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = local_t2p_l144_afba9a0f90_43
                    value_56 = value_54.capacity
                    try:
                        value_54.cells.append(_Cell(value_55))
                        value_57 = len(value_54.cells)
                        value_54.capacity = value_56 if value_57 <= value_56 else max(value_57, max(1, value_56 * 2))
                        if value_54.capacity != value_56:
                            value_54.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_58 = local_t2p_l143_6d81c35155_28
                value_59 = value_58 + 1.0
                local_t2p_l143_6d81c35155_28 = value_59
            except _Continue:
                continue
            except _Break:
                break
        value_60 = local_t2p_l139_5521bc3a57_0
        return value_60
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70 = False
def fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, local_t2p_l185_cf50a3ed13_0, local_t2p_l186_9ff616a9ae_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70"
    if not _by_value:
        local_t2p_l185_cf50a3ed13_0 = local_t2p_l185_cf50a3ed13_0._value if not local_t2p_l185_cf50a3ed13_0._state else local_t2p_l185_cf50a3ed13_0.get()
        local_t2p_l186_9ff616a9ae_1 = local_t2p_l186_9ff616a9ae_1._value if not local_t2p_l186_9ff616a9ae_1._state else local_t2p_l186_9ff616a9ae_1.get()
    global _linked_fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70, unit_73e301235121, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70 = True
    try:
        value_3 = local_t2p_l185_cf50a3ed13_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
        value_6 = _storage._read_tag_f170232bf178d6(value_5, None)
        value_7 = value_6 == 0
        value_8 = value_7
        if value_7:
            value_9 = local_t2p_l185_cf50a3ed13_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[11].get() if value_10._addressed & (1 << 11) else value_10._fields[11])
            value_12 = value_11 == ""
            value_8 = value_12
        value_13 = value_8
        if value_8:
            value_14 = local_t2p_l186_9ff616a9ae_1
            value_15 = value_14.tag
            value_16 = value_15 == 4
            value_17 = value_16
            if not value_16:
                value_18 = local_t2p_l186_9ff616a9ae_1
                value_19 = value_18.tag
                value_20 = value_19 == 6
                value_17 = value_20
            value_13 = value_17
        if value_13:
            value_21 = local_t2p_l185_cf50a3ed13_0
            value_22 = local_t2p_l186_9ff616a9ae_1
            value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_scanOwnKey_27225____ff7ab02110(state, value_21, value_22, True)
            return value_23
        else:
            pass
        value_24 = local_t2p_l185_cf50a3ed13_0
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[6].get() if value_25._addressed & (1 << 6) else value_25._fields[6])
        value_27 = _storage._copy_f170232bf178d6(value_26, False)
        local_t2p_l187_a8ac76b31e_27 = value_27
        value_29 = local_t2p_l187_a8ac76b31e_27
        value_30 = _storage._read_tag_f170232bf178d6(value_29, None)
        value_31 = value_30 == 16
        if value_31:
            value_32 = local_t2p_l187_a8ac76b31e_27
            if value_32.tag != 16:
                raise PortableFault(1, None)
            value_33 = (value_32._payload[0] if type(value_32._payload) is tuple else value_32._payload[0].get())
            value_34 = local_t2p_l186_9ff616a9ae_1
            if value_33 is None:
                raise PortableFault(1, None)
            value_35 = value_33.invoke(value_34)
            local_t2p_l188_42f5e9db0d_35 = value_35
            value_37 = local_t2p_l188_42f5e9db0d_35
            value_38 = value_37.tag
            value_39 = value_38 == 0
            if value_39:
                value_40 = None
                try:
                    value_42 = local_t2p_l185_cf50a3ed13_0
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_41 = value_43
                except PortableFault as value_44:
                    value_40 = value_44
                    value_41 = None
                value_45 = _Vector([], 0)
                local_t2p_l189_8a5c294126_45 = _Cell(value_45)
                value_47 = local_t2p_l189_8a5c294126_45
                value_48 = value_47
                if value_40 is not None:
                    raise value_40
                value_41._cell(3).value = value_48
                value_49 = -(1.0)
                return value_49
            else:
                pass
            value_50 = state.global_t2p_rt_core_ts_indexedCollections_28171__2c642165b1
            value_50 = value_50._value if not value_50._state else value_50.get()
            value_51 = local_t2p_l185_cf50a3ed13_0
            if not isinstance(value_50, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_50.check(state._heap, value_51, 1, "t2p: invalid weak-table handle")
            value_52 = value_50.entries.get(id(value_51))
            if value_52 is None:
                value_53 = False
            else:
                value_53 = value_52[1]
            value_54 = value_53
            local_t2p_l190_f685e4f0ec_54 = value_54
            value_56 = local_t2p_l190_f685e4f0ec_54
            value_57 = not (value_56)
            value_58 = value_57
            if not value_57:
                value_59 = local_t2p_l186_9ff616a9ae_1
                value_60 = value_59.tag
                value_61 = value_60 == 4
                value_62 = value_61
                if value_61:
                    value_63 = local_t2p_l186_9ff616a9ae_1
                    if value_63.tag != 4:
                        raise PortableFault(1, None)
                    value_64 = (value_63._payload[0] if type(value_63._payload) is tuple else value_63._payload[0].get())
                    value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_64, True)
                    value_66 = value_65 >= 0.0
                    value_62 = value_66
                value_58 = value_62
            local_t2p_l191_cb775d94fb_66 = value_58
            value_68 = local_t2p_l186_9ff616a9ae_1
            value_69 = local_t2p_l188_42f5e9db0d_35
            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_72 = local_t2p_l191_cb775d94fb_66
            value_73 = local_t2p_l190_f685e4f0ec_54
            value_74 = not (value_73)
            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_68, value_69, value_70, value_71, False, value_72, value_74, True, "")
            local_t2p_l192_b4c235048b_75 = _Cell(value_75)
            value_77 = local_t2p_l192_b4c235048b_75
            value_78 = value_77
            local_t2p_l193_447a231ebb_78 = value_78
            value_80 = None
            try:
                value_82 = local_t2p_l185_cf50a3ed13_0
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82._value if not value_82._state else value_82.get()
                value_81 = value_83
            except PortableFault as value_84:
                value_80 = value_84
                value_81 = None
            value_85 = local_t2p_l193_447a231ebb_78
            value_86 = _Cell(value_85)
            value_87 = _Vector([value_86], 1)
            local_t2p_l194_cfeac37c04_87 = _Cell(value_87)
            value_89 = local_t2p_l194_cfeac37c04_87
            value_90 = value_89
            if value_80 is not None:
                raise value_80
            value_81._cell(3).value = value_90
            return 0.0
        else:
            pass
        value_91 = local_t2p_l186_9ff616a9ae_1
        value_92 = value_91.tag
        value_93 = value_92 != 4
        value_94 = value_93
        if value_93:
            value_95 = local_t2p_l186_9ff616a9ae_1
            value_96 = value_95.tag
            value_97 = value_96 != 6
            value_94 = value_97
        if value_94:
            value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: property key must be String or Symbol", True)
            value_99 = -(1.0)
            return value_99
        else:
            pass
        value_100 = local_t2p_l185_cf50a3ed13_0
        if value_100 is None:
            raise PortableFault(1, None)
        value_101 = value_100._value if not value_100._state else value_100.get()
        value_102 = (value_101._fields[11].get() if value_101._addressed & (1 << 11) else value_101._fields[11])
        value_103 = value_102 != ""
        if value_103:
            value_104 = local_t2p_l186_9ff616a9ae_1
            value_105 = value_104.tag
            value_106 = value_105 == 6
            if value_106:
                value_107 = local_t2p_l185_cf50a3ed13_0
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107._value if not value_107._state else value_107.get()
                value_109 = (value_108._fields[13].get() if value_108._addressed & (1 << 13) else value_108._fields[13])
                value_110 = local_t2p_l186_9ff616a9ae_1
                value_111 = unit_73e301235121.fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a(state, value_109, value_110, True)
                value_112 = not (value_111)
                if value_112:
                    value_113 = local_t2p_l185_cf50a3ed13_0
                    if value_113 is None:
                        raise PortableFault(1, None)
                    value_114 = value_113._value if not value_113._state else value_113.get()
                    value_115 = (value_114._fields[11].get() if value_114._addressed & (1 << 11) else value_114._fields[11])
                    value_116 = value_115 + " symbol properties are not translated yet"
                    value_117 = "t2p: " + value_116
                    value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_117, True)
                    value_119 = -(1.0)
                    return value_119
                else:
                    pass
            else:
                local_t2p_l195_c327a541d6_119 = 0.0
                while True:
                    value_121 = local_t2p_l195_c327a541d6_119
                    value_122 = local_t2p_l185_cf50a3ed13_0
                    if value_122 is None:
                        raise PortableFault(1, None)
                    value_123 = value_122._value if not value_122._state else value_122.get()
                    value_124 = (value_123._fields[12].get() if value_123._addressed & (1 << 12) else value_123._fields[12])
                    if value_124 is None:
                        raise PortableFault(1, None)
                    value_125 = value_124._value if not value_124._state else value_124.get()
                    value_126 = len(value_125.cells)
                    value_127 = int(value_126) & ((1 << 64) - 1)
                    value_128 = float(value_127)
                    value_129 = value_121 < value_128
                    value_130 = value_129
                    if not value_130:
                        break
                    try:
                        value_131 = local_t2p_l185_cf50a3ed13_0
                        if value_131 is None:
                            raise PortableFault(1, None)
                        value_132 = value_131._value if not value_131._state else value_131.get()
                        value_133 = (value_132._fields[12].get() if value_132._addressed & (1 << 12) else value_132._fields[12])
                        if value_133 is None:
                            raise PortableFault(1, None)
                        value_134 = value_133._value if not value_133._state else value_133.get()
                        value_135 = local_t2p_l195_c327a541d6_119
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
                        value_139 = local_t2p_l186_9ff616a9ae_1
                        if value_139.tag != 4:
                            raise PortableFault(1, None)
                        value_140 = (value_139._payload[0] if type(value_139._payload) is tuple else value_139._payload[0].get())
                        value_141 = value_138 == value_140
                        if value_141:
                            value_142 = local_t2p_l185_cf50a3ed13_0
                            if value_142 is None:
                                raise PortableFault(1, None)
                            value_143 = value_142._value if not value_142._state else value_142.get()
                            value_144 = (value_143._fields[11].get() if value_143._addressed & (1 << 11) else value_143._fields[11])
                            value_145 = "t2p: " + value_144
                            value_146 = local_t2p_l186_9ff616a9ae_1
                            if value_146.tag != 4:
                                raise PortableFault(1, None)
                            value_147 = (value_146._payload[0] if type(value_146._payload) is tuple else value_146._payload[0].get())
                            value_148 = value_147 + " is not translated yet"
                            value_149 = "." + value_148
                            value_150 = value_145 + value_149
                            value_151 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_150, True)
                            value_152 = -(1.0)
                            return value_152
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_153 = local_t2p_l195_c327a541d6_119
                        value_154 = value_153 + 1.0
                        local_t2p_l195_c327a541d6_119 = value_154
                    except _Continue:
                        continue
                    except _Break:
                        break
        else:
            pass
        value_155 = local_t2p_l187_a8ac76b31e_27
        value_156 = _storage._read_tag_f170232bf178d6(value_155, None)
        value_157 = value_156 == 32
        if value_157:
            value_158 = local_t2p_l186_9ff616a9ae_1
            value_159 = value_158.tag
            value_160 = value_159 == 6
            if value_160:
                value_161 = local_t2p_l187_a8ac76b31e_27
                if value_161.tag != 32:
                    raise PortableFault(1, None)
                value_162 = (value_161._payload[5] if type(value_161._payload) is tuple else value_161._payload[5].get())
                value_163 = local_t2p_l186_9ff616a9ae_1
                value_164 = unit_73e301235121.fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a(state, value_162, value_163, True)
                value_165 = not (value_164)
                if value_165:
                    value_166 = local_t2p_l187_a8ac76b31e_27
                    if value_166.tag != 32:
                        raise PortableFault(1, None)
                    value_167 = (value_166._payload[0] if type(value_166._payload) is tuple else value_166._payload[0].get())
                    value_168 = value_167 + " symbol properties are not translated yet"
                    value_169 = "t2p: " + value_168
                    value_170 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_169, True)
                    value_171 = -(1.0)
                    return value_171
                else:
                    pass
            else:
                value_172 = local_t2p_l187_a8ac76b31e_27
                if value_172.tag != 32:
                    raise PortableFault(1, None)
                value_173 = (value_172._payload[3] if type(value_172._payload) is tuple else value_172._payload[3].get())
                local_t2p_l196_c7afb23433_173 = value_173
                local_t2p_l197_205f8a75d2_174 = 0.0
                while True:
                    value_176 = local_t2p_l197_205f8a75d2_174
                    value_177 = local_t2p_l187_a8ac76b31e_27
                    if value_177.tag != 32:
                        raise PortableFault(1, None)
                    value_178 = (value_177._payload[1] if type(value_177._payload) is tuple else value_177._payload[1].get())
                    if value_178 is None:
                        raise PortableFault(1, None)
                    value_179 = value_178._value if not value_178._state else value_178.get()
                    value_180 = len(value_179.cells)
                    value_181 = int(value_180) & ((1 << 64) - 1)
                    value_182 = float(value_181)
                    value_183 = value_176 < value_182
                    value_184 = value_183
                    if not value_184:
                        break
                    try:
                        value_185 = local_t2p_l187_a8ac76b31e_27
                        if value_185.tag != 32:
                            raise PortableFault(1, None)
                        value_186 = (value_185._payload[1] if type(value_185._payload) is tuple else value_185._payload[1].get())
                        if value_186 is None:
                            raise PortableFault(1, None)
                        value_187 = value_186._value if not value_186._state else value_186.get()
                        value_188 = local_t2p_l197_205f8a75d2_174
                        value_189 = value_188
                        if math.isnan(value_189):
                            value_189 = 0
                        elif math.isinf(value_189):
                            value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
                        else:
                            value_189 = int(value_189)
                        value_190 = int(value_189) & ((1 << 64) - 1)
                        if value_190 < 0 or value_190 >= len(value_187.cells):
                            raise PortableFault(1, None)
                        value_191 = value_187.cells[value_190]
                        value_191 = value_191._value if not value_191._state else value_191.get()
                        value_192 = local_t2p_l186_9ff616a9ae_1
                        if value_192.tag != 4:
                            raise PortableFault(1, None)
                        value_193 = (value_192._payload[0] if type(value_192._payload) is tuple else value_192._payload[0].get())
                        value_194 = value_191 == value_193
                        if value_194:
                            local_t2p_l196_c7afb23433_173 = True
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_195 = local_t2p_l197_205f8a75d2_174
                        value_196 = value_195 + 1.0
                        local_t2p_l197_205f8a75d2_174 = value_196
                    except _Continue:
                        continue
                    except _Break:
                        break
                local_t2p_l198_da5bf2b888_196 = 0.0
                while True:
                    value_198 = local_t2p_l198_da5bf2b888_196
                    value_199 = local_t2p_l187_a8ac76b31e_27
                    if value_199.tag != 32:
                        raise PortableFault(1, None)
                    value_200 = (value_199._payload[4] if type(value_199._payload) is tuple else value_199._payload[4].get())
                    if value_200 is None:
                        raise PortableFault(1, None)
                    value_201 = value_200._value if not value_200._state else value_200.get()
                    value_202 = len(value_201.cells)
                    value_203 = int(value_202) & ((1 << 64) - 1)
                    value_204 = float(value_203)
                    value_205 = value_198 < value_204
                    value_206 = value_205
                    if not value_206:
                        break
                    try:
                        value_207 = local_t2p_l187_a8ac76b31e_27
                        if value_207.tag != 32:
                            raise PortableFault(1, None)
                        value_208 = (value_207._payload[4] if type(value_207._payload) is tuple else value_207._payload[4].get())
                        if value_208 is None:
                            raise PortableFault(1, None)
                        value_209 = value_208._value if not value_208._state else value_208.get()
                        value_210 = local_t2p_l198_da5bf2b888_196
                        value_211 = value_210
                        if math.isnan(value_211):
                            value_211 = 0
                        elif math.isinf(value_211):
                            value_211 = ((1 << 64) - 1) if value_211 > 0 else 0
                        else:
                            value_211 = int(value_211)
                        value_212 = int(value_211) & ((1 << 64) - 1)
                        if value_212 < 0 or value_212 >= len(value_209.cells):
                            raise PortableFault(1, None)
                        value_213 = value_209.cells[value_212]
                        value_213 = value_213._value if not value_213._state else value_213.get()
                        value_214 = local_t2p_l186_9ff616a9ae_1
                        if value_214.tag != 4:
                            raise PortableFault(1, None)
                        value_215 = (value_214._payload[0] if type(value_214._payload) is tuple else value_214._payload[0].get())
                        value_216 = value_213 == value_215
                        if value_216:
                            local_t2p_l196_c7afb23433_173 = False
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_217 = local_t2p_l198_da5bf2b888_196
                        value_218 = value_217 + 1.0
                        local_t2p_l198_da5bf2b888_196 = value_218
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_219 = local_t2p_l196_c7afb23433_173
                value_220 = not (value_219)
                if value_220:
                    value_221 = local_t2p_l187_a8ac76b31e_27
                    if value_221.tag != 32:
                        raise PortableFault(1, None)
                    value_222 = (value_221._payload[0] if type(value_221._payload) is tuple else value_221._payload[0].get())
                    value_223 = "t2p: " + value_222
                    value_224 = local_t2p_l186_9ff616a9ae_1
                    if value_224.tag != 4:
                        raise PortableFault(1, None)
                    value_225 = (value_224._payload[0] if type(value_224._payload) is tuple else value_224._payload[0].get())
                    value_226 = value_225 + " is not translated yet"
                    value_227 = "." + value_226
                    value_228 = value_223 + value_227
                    value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_228, True)
                    value_230 = -(1.0)
                    return value_230
                else:
                    pass
        else:
            pass
        value_231 = local_t2p_l185_cf50a3ed13_0
        value_232 = local_t2p_l186_9ff616a9ae_1
        value_233 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_scanOwnKey_27225____ff7ab02110(state, value_231, value_232, True)
        return value_233
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_argumentAlias_30492____1d388848f6(state, local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_argumentAlias_30492____1d388848f6"
    if not _by_value:
        local_t2p_l199_7c77063e68_0 = local_t2p_l199_7c77063e68_0._value if not local_t2p_l199_7c77063e68_0._state else local_t2p_l199_7c77063e68_0.get()
        local_t2p_l200_41909c15b8_1 = local_t2p_l200_41909c15b8_1._value if not local_t2p_l200_41909c15b8_1._state else local_t2p_l200_41909c15b8_1.get()
    try:
        value_3 = local_t2p_l199_7c77063e68_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
        value_6 = _storage._copy_f170232bf178d6(value_5, False)
        local_t2p_l201_6cec617665_6 = value_6
        value_8 = local_t2p_l201_6cec617665_6
        value_9 = _storage._read_tag_f170232bf178d6(value_8, None)
        value_10 = value_9 == 31
        if value_10:
            local_t2p_l202_29620d5fd4_10 = 0.0
            while True:
                value_12 = local_t2p_l202_29620d5fd4_10
                value_13 = local_t2p_l201_6cec617665_6
                if value_13.tag != 31:
                    raise PortableFault(1, None)
                value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = len(value_15.cells)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = float(value_17)
                value_19 = value_12 < value_18
                value_20 = value_19
                if not value_20:
                    break
                try:
                    value_21 = local_t2p_l201_6cec617665_6
                    if value_21.tag != 31:
                        raise PortableFault(1, None)
                    value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22._value if not value_22._state else value_22.get()
                    value_24 = local_t2p_l202_29620d5fd4_10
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
                    local_t2p_l203_4e0e49947a_27 = value_27
                    value_29 = local_t2p_l203_4e0e49947a_27
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = (value_30._fields[3].get() if value_30._addressed & (1 << 3) else value_30._fields[3])
                    value_32 = value_31
                    if value_31:
                        value_33 = local_t2p_l203_4e0e49947a_27
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33._value if not value_33._state else value_33.get()
                        value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                        value_36 = local_t2p_l200_41909c15b8_1
                        value_37 = value_35 == value_36
                        value_32 = value_37
                    if value_32:
                        value_38 = local_t2p_l202_29620d5fd4_10
                        return value_38
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_39 = local_t2p_l202_29620d5fd4_10
                    value_40 = value_39 + 1.0
                    local_t2p_l202_29620d5fd4_10 = value_40
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_41 = -(1.0)
        return value_41
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDefine_36480____826aa52395 = False
def fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, local_t2p_l262_1a84a42345_0, local_t2p_l263_8a9df07565_1, local_t2p_l264_f5e4a8caf5_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefine_36480____826aa52395"
    if not _by_value:
        local_t2p_l262_1a84a42345_0 = local_t2p_l262_1a84a42345_0._value if not local_t2p_l262_1a84a42345_0._state else local_t2p_l262_1a84a42345_0.get()
        local_t2p_l263_8a9df07565_1 = local_t2p_l263_8a9df07565_1._value if not local_t2p_l263_8a9df07565_1._state else local_t2p_l263_8a9df07565_1.get()
        local_t2p_l264_f5e4a8caf5_2 = local_t2p_l264_f5e4a8caf5_2._value if not local_t2p_l264_f5e4a8caf5_2._state else local_t2p_l264_f5e4a8caf5_2.get()
    global _linked_fn_t2p_rt_core_ts_jsDefine_36480____826aa52395, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsDefine_36480____826aa52395:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsDefine_36480____826aa52395 = True
    try:
        value_4 = local_t2p_l262_1a84a42345_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            return None
        else:
            pass
        value_7 = local_t2p_l262_1a84a42345_0
        if value_7.tag != 7:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
        value_11 = _storage._copy_f170232bf178d6(value_10, False)
        local_t2p_l265_b22032509d_11 = value_11
        value_13 = local_t2p_l265_b22032509d_11
        value_14 = _storage._read_tag_f170232bf178d6(value_13, None)
        value_15 = value_14 == 3
        if value_15:
            value_16 = local_t2p_l263_8a9df07565_1
            value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_16, True)
            local_t2p_l266_fee92970db_17 = value_17
            value_19 = local_t2p_l266_fee92970db_17
            value_20 = value_19 >= 0.0
            if value_20:
                value_21 = local_t2p_l262_1a84a42345_0
                if value_21.tag != 7:
                    raise PortableFault(1, None)
                value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
                value_23 = local_t2p_l266_fee92970db_17
                value_24 = local_t2p_l264_f5e4a8caf5_2
                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayDefineData_56705____c2d54ae514(state, value_22, value_23, value_24, True)
                return None
            else:
                pass
        else:
            pass
        value_26 = local_t2p_l262_1a84a42345_0
        if value_26.tag != 7:
            raise PortableFault(1, None)
        value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
        value_28 = local_t2p_l263_8a9df07565_1
        value_29 = local_t2p_l264_f5e4a8caf5_2
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_27, value_28, value_29, True, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayDefineLength_60487___0047baf4be = False
def fn_t2p_rt_core_ts_arrayDefineLength_60487___0047baf4be(state, local_t2p_l445_8af2c7bced_0, local_t2p_l446_a340583acc_1, local_t2p_l447_55e12650b7_2, local_t2p_l448_5962b1b3fa_3, local_t2p_l449_a4336b834a_4, local_t2p_l450_ac16e4845a_5, local_t2p_l451_be64301109_6, local_t2p_l452_bb5b1c697e_7, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayDefineLength_60487___0047baf4be"
    if not _by_value:
        local_t2p_l445_8af2c7bced_0 = local_t2p_l445_8af2c7bced_0._value if not local_t2p_l445_8af2c7bced_0._state else local_t2p_l445_8af2c7bced_0.get()
        local_t2p_l446_a340583acc_1 = local_t2p_l446_a340583acc_1._value if not local_t2p_l446_a340583acc_1._state else local_t2p_l446_a340583acc_1.get()
        local_t2p_l447_55e12650b7_2 = local_t2p_l447_55e12650b7_2._value if not local_t2p_l447_55e12650b7_2._state else local_t2p_l447_55e12650b7_2.get()
        local_t2p_l448_5962b1b3fa_3 = local_t2p_l448_5962b1b3fa_3._value if not local_t2p_l448_5962b1b3fa_3._state else local_t2p_l448_5962b1b3fa_3.get()
        local_t2p_l449_a4336b834a_4 = local_t2p_l449_a4336b834a_4._value if not local_t2p_l449_a4336b834a_4._state else local_t2p_l449_a4336b834a_4.get()
        local_t2p_l450_ac16e4845a_5 = local_t2p_l450_ac16e4845a_5._value if not local_t2p_l450_ac16e4845a_5._state else local_t2p_l450_ac16e4845a_5.get()
        local_t2p_l451_be64301109_6 = local_t2p_l451_be64301109_6._value if not local_t2p_l451_be64301109_6._state else local_t2p_l451_be64301109_6.get()
        local_t2p_l452_bb5b1c697e_7 = local_t2p_l452_bb5b1c697e_7._value if not local_t2p_l452_bb5b1c697e_7._state else local_t2p_l452_bb5b1c697e_7.get()
    global _linked_fn_t2p_rt_core_ts_arrayDefineLength_60487___0047baf4be, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayDefineLength_60487___0047baf4be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayDefineLength_60487___0047baf4be = True
    try:
        value_9 = local_t2p_l445_8af2c7bced_0
        value_10 = value_9.tag
        value_11 = value_10 != 7
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l445_8af2c7bced_0
            if value_13.tag != 7:
                raise PortableFault(1, None)
            value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
            value_17 = _storage._read_tag_f170232bf178d6(value_16, None)
            value_18 = value_17 != 3
            value_12 = value_18
        if value_12:
            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing array length descriptor", True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l445_8af2c7bced_0
        if value_20.tag != 7:
            raise PortableFault(1, None)
        value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[6].get() if value_22._addressed & (1 << 6) else value_22._fields[6])
        if value_23.tag != 3:
            raise PortableFault(1, None)
        value_24 = (value_23._payload[2] if type(value_23._payload) is tuple else value_23._payload[2].get())
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
        local_t2p_l453_89415d9cf4_26 = value_26
        value_28 = local_t2p_l446_a340583acc_1
        if value_28:
            value_29 = local_t2p_l447_55e12650b7_2
            value_30 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_29, True)
            local_t2p_l453_89415d9cf4_26 = value_30
            value_31 = local_t2p_l453_89415d9cf4_26
            value_32 = local_t2p_l447_55e12650b7_2
            value_33 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_32, True)
            value_34 = value_31 != value_33
            if value_34:
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_35, "Invalid array length", True)
                value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_36, True)
                return value_37
            else:
                pass
        else:
            pass
        value_38 = local_t2p_l445_8af2c7bced_0
        if value_38.tag != 7:
            raise PortableFault(1, None)
        value_39 = (value_38._payload[0] if type(value_38._payload) is tuple else value_38._payload[0].get())
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = (value_40._fields[6].get() if value_40._addressed & (1 << 6) else value_40._fields[6])
        if value_41.tag != 3:
            raise PortableFault(1, None)
        value_42 = (value_41._payload[2] if type(value_41._payload) is tuple else value_41._payload[2].get())
        local_t2p_l454_5c168e2a85_42 = value_42
        value_44 = local_t2p_l452_bb5b1c697e_7
        value_45 = value_44
        if not value_44:
            value_46 = local_t2p_l450_ac16e4845a_5
            value_45 = value_46
        value_47 = value_45
        if not value_45:
            value_48 = local_t2p_l451_be64301109_6
            value_47 = value_48
        value_49 = value_47
        if not value_47:
            value_50 = local_t2p_l454_5c168e2a85_42
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_52 = (value_51._fields[4].get() if value_51._addressed & (1 << 4) else value_51._fields[4])
            value_53 = not (value_52)
            value_54 = value_53
            if value_53:
                value_55 = local_t2p_l448_5962b1b3fa_3
                value_56 = value_55
                if value_55:
                    value_57 = local_t2p_l449_a4336b834a_4
                    value_56 = value_57
                value_58 = value_56
                if not value_56:
                    value_59 = local_t2p_l446_a340583acc_1
                    value_60 = value_59
                    if value_59:
                        value_61 = local_t2p_l453_89415d9cf4_26
                        value_62 = local_t2p_l454_5c168e2a85_42
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62._value if not value_62._state else value_62.get()
                        value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
                        value_65 = value_61 != value_64
                        value_60 = value_65
                    value_58 = value_60
                value_54 = value_58
            value_49 = value_54
        if value_49:
            value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot redefine property: length", True)
            return value_66
        else:
            pass
        value_67 = local_t2p_l446_a340583acc_1
        if value_67:
            value_69 = local_t2p_l445_8af2c7bced_0
            if value_69.tag != 7:
                raise PortableFault(1, None)
            value_70 = (value_69._payload[0] if type(value_69._payload) is tuple else value_69._payload[0].get())
            value_71 = local_t2p_l453_89415d9cf4_26
            value_72 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayResize_58401____49fde3ac5e(state, value_70, value_71, True)
            value_68 = value_72
        else:
            value_73 = -(1.0)
            value_68 = value_73
        local_t2p_l455_0676711305_73 = value_68
        value_75 = local_t2p_l448_5962b1b3fa_3
        value_76 = value_75
        if value_75:
            value_77 = local_t2p_l449_a4336b834a_4
            value_78 = not (value_77)
            value_76 = value_78
        if value_76:
            value_79 = None
            try:
                value_81 = local_t2p_l454_5c168e2a85_42
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81._value if not value_81._state else value_81.get()
                value_80 = value_82
            except PortableFault as value_83:
                value_79 = value_83
                value_80 = None
            if value_79 is not None:
                raise value_79
            value_80._cell(4).value = False
        else:
            pass
        value_84 = local_t2p_l455_0676711305_73
        value_85 = value_84 >= 0.0
        if value_85:
            value_86 = local_t2p_l455_0676711305_73
            local_t2p_l456_b9221b7e47_86 = value_86
            value_88 = local_t2p_l456_b9221b7e47_86
            value_89 = value_88 == 0.0
            if value_89:
                value_90 = "0"
            else:
                value_91 = local_t2p_l456_b9221b7e47_86
                value_92 = _t2p_float_text(value_91, 64, "Decimal")
                value_90 = value_92
            value_93 = value_90
            value_94 = value_93 + "' of [object Array]"
            value_95 = "Cannot delete property '" + value_94
            value_96 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_95, True)
            return value_96
        else:
            pass
        value_97 = local_t2p_l445_8af2c7bced_0
        return value_97
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSpeciesConstructor_6766_da88831c15 = False
def fn_t2p_rt_core_ts_jsSpeciesConstructor_6766_da88831c15(state, local_t2p_l499_e1383f4d52_0, local_t2p_l500_93817ce5d7_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsSpeciesConstructor_6766_da88831c15"
    if not _by_value:
        local_t2p_l499_e1383f4d52_0 = local_t2p_l499_e1383f4d52_0._value if not local_t2p_l499_e1383f4d52_0._state else local_t2p_l499_e1383f4d52_0.get()
        local_t2p_l500_93817ce5d7_1 = local_t2p_l500_93817ce5d7_1._value if not local_t2p_l500_93817ce5d7_1._state else local_t2p_l500_93817ce5d7_1.get()
    global _linked_fn_t2p_rt_core_ts_jsSpeciesConstructor_6766_da88831c15, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsSpeciesConstructor_6766_da88831c15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsSpeciesConstructor_6766_da88831c15 = True
    try:
        value_3 = local_t2p_l499_e1383f4d52_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "constructor", True)
        local_t2p_l501_1fb8749e80_4 = value_4
        value_6 = local_t2p_l501_1fb8749e80_4
        value_7 = value_6.tag
        value_8 = value_7 == 0
        if value_8:
            value_9 = local_t2p_l500_93817ce5d7_1
            return value_9
        else:
            pass
        value_10 = local_t2p_l501_1fb8749e80_4
        value_11 = value_10.tag
        value_12 = value_11 != 7
        if value_12:
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "The .constructor property is not an object", True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l501_1fb8749e80_4
        value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "species", True)
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l502_99e128b1e4_16 = value_16
        value_18 = local_t2p_l502_99e128b1e4_16
        value_19 = value_18.tag
        value_20 = value_19 == 0
        value_21 = value_20
        if not value_20:
            value_22 = local_t2p_l502_99e128b1e4_16
            value_23 = value_22.tag
            value_24 = value_23 == 1
            value_21 = value_24
        if value_21:
            value_25 = local_t2p_l500_93817ce5d7_1
            return value_25
        else:
            pass
        value_26 = local_t2p_l502_99e128b1e4_16
        value_27 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, value_26, True)
        if value_27:
            value_28 = local_t2p_l502_99e128b1e4_16
            return value_28
        else:
            pass
        value_29 = local_t2p_l502_99e128b1e4_16
        value_30 = value_29.tag
        value_31 = value_30 == 7
        value_32 = value_31
        if value_31:
            value_33 = local_t2p_l502_99e128b1e4_16
            if value_33.tag != 7:
                raise PortableFault(1, None)
            value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = (value_35._fields[6].get() if value_35._addressed & (1 << 6) else value_35._fields[6])
            value_37 = _storage._read_tag_f170232bf178d6(value_36, None)
            value_38 = value_37 == 4
            value_32 = value_38
        if value_32:
            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: species selection needs the source function constructor protocol", True)
            return value_39
        else:
            pass
        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "object.constructor[Symbol.species] is not a constructor", True)
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8 = False
def fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8(state):
    "Generated function: fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8"
    global _linked_fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_functionConstructorCache__a3803c8b52
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            value_4 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
            value_4 = value_4._value if not value_4._state else value_4.get()
            value_5 = value_4
            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_5,))
            value_7 = "Function"
            value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(8, (value_7,))
            value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_6, value_8, True)
            value_10 = value_9
            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_10,))
            local_t2p_l604_5c73495b6a_11 = value_11
            value_13 = local_t2p_l604_5c73495b6a_11
            if value_13.tag != 7:
                raise PortableFault(1, None)
            value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
            value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_14, "Function", 1.0, True)
            value_16 = local_t2p_l604_5c73495b6a_11
            if value_16.tag != 7:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            value_18 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
            value_18 = value_18._value if not value_18._state else value_18.get()
            value_19 = value_18
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_19,))
            value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_17, "prototype", value_20, False, False, False, True)
            value_22 = local_t2p_l604_5c73495b6a_11
            value_23 = value_22.tag
            value_24 = value_23 == 7
            if value_24:
                value_25 = local_t2p_l604_5c73495b6a_11
                if value_25.tag != 7:
                    raise PortableFault(1, None)
                value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
                value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_26, "Function", True)
            else:
                pass
            value_28 = local_t2p_l604_5c73495b6a_11
            state.global_t2p_rt_core_ts_functionConstructorCache__a3803c8b52.value = value_28
        else:
            pass
        value_29 = state.global_t2p_rt_core_ts_functionConstructorCache__a3803c8b52
        value_29 = value_29._value if not value_29._state else value_29.get()
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__d8b0eed042 = False
def fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__d8b0eed042(state, local_t2p_l615_35d3ad9da5_0, local_t2p_l616_95e6760c10_1, local_t2p_l617_d121c3d9aa_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__d8b0eed042"
    if not _by_value:
        local_t2p_l615_35d3ad9da5_0 = local_t2p_l615_35d3ad9da5_0._value if not local_t2p_l615_35d3ad9da5_0._state else local_t2p_l615_35d3ad9da5_0.get()
        local_t2p_l616_95e6760c10_1 = local_t2p_l616_95e6760c10_1._value if not local_t2p_l616_95e6760c10_1._state else local_t2p_l616_95e6760c10_1.get()
        local_t2p_l617_d121c3d9aa_2 = local_t2p_l617_d121c3d9aa_2._value if not local_t2p_l617_d121c3d9aa_2._state else local_t2p_l617_d121c3d9aa_2.get()
    global _linked_fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__d8b0eed042, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__d8b0eed042:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__d8b0eed042 = True
    try:
        value_4 = local_t2p_l617_d121c3d9aa_2
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4(state, value_4, True)
        value_6 = local_t2p_l615_35d3ad9da5_0
        value_7 = value_6
        def value_8():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ac73ed8aef22.fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_8()
            return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e), (state, ))
        value_9 = value_8()
        value_10 = value_9
        value_11 = False
        value_12 = local_t2p_l616_95e6760c10_1
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, (value_7, value_10, value_11, value_13,))
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_14, True)
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_16,))
        local_t2p_l618_d76d2823e2_17 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_793742a1ec(state, value_19, "source generator instance", True)
        value_21 = value_20
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_21,))
        local_t2p_l619_1075a75d17_22 = value_22
        value_24 = local_t2p_l618_d76d2823e2_17
        value_25 = value_24.tag
        value_26 = value_25 != 7
        if value_26:
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_27
        else:
            pass
        value_28 = local_t2p_l618_d76d2823e2_17
        if value_28.tag != 7:
            raise PortableFault(1, None)
        value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
        value_30 = local_t2p_l615_35d3ad9da5_0
        value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_29, value_30, 0.0, True)
        value_32 = local_t2p_l618_d76d2823e2_17
        if value_32.tag != 7:
            raise PortableFault(1, None)
        value_33 = (value_32._payload[0] if type(value_32._payload) is tuple else value_32._payload[0].get())
        value_34 = local_t2p_l619_1075a75d17_22
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_33, "prototype", value_34, False, True, False, True)
        value_36 = local_t2p_l618_d76d2823e2_17
        if value_36.tag != 7:
            raise PortableFault(1, None)
        value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
        value_38 = local_t2p_l617_d121c3d9aa_2
        if value_38:
            value_39 = "AsyncGeneratorFunction.instance"
        else:
            value_39 = "GeneratorFunction.instance"
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_37, value_39, True)
        value_41 = local_t2p_l618_d76d2823e2_17
        return value_41
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b = False
def fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, local_t2p_l632_8be0073996_0, local_t2p_l633_e0a42c7c9f_1, local_t2p_l634_a026369f9e_2, local_t2p_l635_82f0ee5a18_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b"
    if not _by_value:
        local_t2p_l632_8be0073996_0 = local_t2p_l632_8be0073996_0._value if not local_t2p_l632_8be0073996_0._state else local_t2p_l632_8be0073996_0.get()
        local_t2p_l633_e0a42c7c9f_1 = local_t2p_l633_e0a42c7c9f_1._value if not local_t2p_l633_e0a42c7c9f_1._state else local_t2p_l633_e0a42c7c9f_1.get()
        local_t2p_l634_a026369f9e_2 = local_t2p_l634_a026369f9e_2._value if not local_t2p_l634_a026369f9e_2._state else local_t2p_l634_a026369f9e_2.get()
        local_t2p_l635_82f0ee5a18_3 = local_t2p_l635_82f0ee5a18_3._value if not local_t2p_l635_82f0ee5a18_3._state else local_t2p_l635_82f0ee5a18_3.get()
    global _linked_fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b = True
    try:
        value_5 = local_t2p_l632_8be0073996_0
        value_6 = local_t2p_l633_e0a42c7c9f_1
        value_7 = local_t2p_l634_a026369f9e_2
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_5, value_6, value_7, True)
        local_t2p_l636_6650c94c34_8 = value_8
        value_10 = local_t2p_l636_6650c94c34_8
        value_11 = value_10.tag
        value_12 = value_11 == 7
        if value_12:
            value_13 = None
            try:
                value_15 = local_t2p_l636_6650c94c34_8
                if value_15.tag != 7:
                    raise PortableFault(1, None)
                value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_14 = value_17
            except PortableFault as value_18:
                value_13 = value_18
                value_14 = None
            value_19 = local_t2p_l632_8be0073996_0
            value_20 = value_19
            value_21 = local_t2p_l634_a026369f9e_2
            value_22 = value_21
            value_23 = local_t2p_l635_82f0ee5a18_3
            value_24 = value_23
            value_25 = ""
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_20, value_22, value_24, value_25,))
            if value_13 is not None:
                raise value_13
            value_14._cell(6).value = _storage._store_f170232bf178d6(value_14._cell(6).value, value_26)
        else:
            pass
        value_27 = local_t2p_l636_6650c94c34_8
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsPlainGlobalSlot_115726__6e787ac2a3 = False
def fn_t2p_rt_core_ts_jsPlainGlobalSlot_115726__6e787ac2a3(state, local_t2p_l874_6b05b47c9c_0, local_t2p_l875_a1e9e482e6_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsPlainGlobalSlot_115726__6e787ac2a3"
    if not _by_value:
        local_t2p_l874_6b05b47c9c_0 = local_t2p_l874_6b05b47c9c_0._value if not local_t2p_l874_6b05b47c9c_0._state else local_t2p_l874_6b05b47c9c_0.get()
        local_t2p_l875_a1e9e482e6_1 = local_t2p_l875_a1e9e482e6_1._value if not local_t2p_l875_a1e9e482e6_1._state else local_t2p_l875_a1e9e482e6_1.get()
    global _linked_fn_t2p_rt_core_ts_jsPlainGlobalSlot_115726__6e787ac2a3, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_jsPlainGlobalSlot_115726__6e787ac2a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_jsPlainGlobalSlot_115726__6e787ac2a3 = True
    try:
        value_3 = local_t2p_l874_6b05b47c9c_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l874_6b05b47c9c_0
            if value_7.tag != 7:
                raise PortableFault(1, None)
            value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
            value_11 = _storage._read_tag_f170232bf178d6(value_10, None)
            value_12 = value_11 != 14
            value_6 = value_12
        if value_6:
            value_13 = -(1.0)
            return value_13
        else:
            pass
        value_14 = local_t2p_l874_6b05b47c9c_0
        if value_14.tag != 7:
            raise PortableFault(1, None)
        value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
        value_16 = local_t2p_l875_a1e9e482e6_1
        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_15, value_16, True)
        local_t2p_l876_47a0f54ff9_17 = value_17
        value_19 = local_t2p_l876_47a0f54ff9_17
        value_20 = value_19 >= 0.0
        value_21 = value_20
        if value_20:
            value_22 = local_t2p_l874_6b05b47c9c_0
            if value_22.tag != 7:
                raise PortableFault(1, None)
            value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = local_t2p_l876_47a0f54ff9_17
            value_28 = value_27
            if math.isnan(value_28):
                value_28 = 0
            elif math.isinf(value_28):
                value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
            else:
                value_28 = int(value_28)
            value_29 = int(value_28) & ((1 << 64) - 1)
            if value_29 < 0 or value_29 >= len(value_26.cells):
                raise PortableFault(1, None)
            value_30 = value_26.cells[value_29]
            value_30 = value_30._value if not value_30._state else value_30.get()
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[8].get() if value_31._addressed & (1 << 8) else value_31._fields[8])
            value_33 = value_32 == ""
            value_21 = value_33
        value_34 = value_21
        if value_21:
            value_35 = local_t2p_l874_6b05b47c9c_0
            if value_35.tag != 7:
                raise PortableFault(1, None)
            value_36 = (value_35._payload[0] if type(value_35._payload) is tuple else value_35._payload[0].get())
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38._value if not value_38._state else value_38.get()
            value_40 = local_t2p_l876_47a0f54ff9_17
            value_41 = value_40
            if math.isnan(value_41):
                value_41 = 0
            elif math.isinf(value_41):
                value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
            else:
                value_41 = int(value_41)
            value_42 = int(value_41) & ((1 << 64) - 1)
            if value_42 < 0 or value_42 >= len(value_39.cells):
                raise PortableFault(1, None)
            value_43 = value_39.cells[value_42]
            value_43 = value_43._value if not value_43._state else value_43.get()
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_45 = (value_44._fields[4].get() if value_44._addressed & (1 << 4) else value_44._fields[4])
            value_46 = not (value_45)
            value_34 = value_46
        if value_34:
            value_48 = local_t2p_l876_47a0f54ff9_17
            value_47 = value_48
        else:
            value_49 = -(1.0)
            value_47 = value_49
        return value_47
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b = False
def fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, local_t2p_l877_419d30831f_0, local_t2p_l878_8a378dbd45_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b"
    if not _by_value:
        local_t2p_l877_419d30831f_0 = local_t2p_l877_419d30831f_0._value if not local_t2p_l877_419d30831f_0._state else local_t2p_l877_419d30831f_0.get()
        local_t2p_l878_8a378dbd45_1 = local_t2p_l878_8a378dbd45_1._value if not local_t2p_l878_8a378dbd45_1._state else local_t2p_l878_8a378dbd45_1.get()
    global _linked_fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b = True
    try:
        value_3 = local_t2p_l877_419d30831f_0
        value_4 = local_t2p_l878_8a378dbd45_1
        value_5 = value_4
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_3, value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, local_t2p_l881_b4a7eb71be_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629"
    if not _by_value:
        local_t2p_l881_b4a7eb71be_0 = local_t2p_l881_b4a7eb71be_0._value if not local_t2p_l881_b4a7eb71be_0._state else local_t2p_l881_b4a7eb71be_0.get()
    _leaf_result = None
    value_2 = local_t2p_l881_b4a7eb71be_0
    if value_2 is None:
        raise PortableFault(1, None)
    value_3 = value_2._value if not value_2._state else value_2.get()
    value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
    value_5 = "Symbol(" + value_4
    value_6 = value_5 + ")"
    _leaf_result = value_6
    return _leaf_result

_linked_fn_t2p_rt_core_ts_symbolForKey_119691____c2c51970fc = False
def fn_t2p_rt_core_ts_symbolForKey_119691____c2c51970fc(state, local_t2p_l893_e4f1de5e53_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_symbolForKey_119691____c2c51970fc"
    if not _by_value:
        local_t2p_l893_e4f1de5e53_0 = local_t2p_l893_e4f1de5e53_0._value if not local_t2p_l893_e4f1de5e53_0._state else local_t2p_l893_e4f1de5e53_0.get()
    global _linked_fn_t2p_rt_core_ts_symbolForKey_119691____c2c51970fc, unit_51fda80c043a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_symbolForKey_119691____c2c51970fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_symbolForKey_119691____c2c51970fc = True
    try:
        local_t2p_l894_2801a66eb1_1 = 0.0
        while True:
            value_3 = local_t2p_l894_2801a66eb1_1
            value_4 = state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b
            value_4 = value_4._value if not value_4._state else value_4.get()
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
                value_11 = state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b
                value_11 = value_11._value if not value_11._state else value_11.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = local_t2p_l894_2801a66eb1_1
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
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                value_19 = local_t2p_l893_e4f1de5e53_0
                value_20 = value_18 == value_19
                if value_20:
                    value_21 = state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b
                    value_21 = value_21._value if not value_21._state else value_21.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21._value if not value_21._state else value_21.get()
                    value_23 = local_t2p_l894_2801a66eb1_1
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
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                    return value_28
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_29 = local_t2p_l894_2801a66eb1_1
                value_30 = value_29 + 1.0
                local_t2p_l894_2801a66eb1_1 = value_30
            except _Continue:
                continue
            except _Break:
                break
        value_31 = local_t2p_l893_e4f1de5e53_0
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8(state, True, value_31, True, True)
        local_t2p_l895_a5e669fba9_32 = value_32
        value_34 = state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b
        value_34 = value_34._value if not value_34._state else value_34.get()
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = local_t2p_l893_e4f1de5e53_0
        value_37 = local_t2p_l895_a5e669fba9_32
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_11618_18aa47d518(value_36, value_37)
        local_t2p_l896_cb333022e9_38 = _Cell(value_38)
        value_40 = local_t2p_l896_cb333022e9_38
        value_41 = value_40
        value_42 = value_35.capacity
        try:
            value_35.cells.append(_Cell(value_41))
            value_43 = len(value_35.cells)
            value_35.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
            if value_35.capacity != value_42:
                value_35.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_44 = local_t2p_l895_a5e669fba9_32
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5 = False
def fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, local_t2p_l947_dfaeb78d22_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5"
    if not _by_value:
        local_t2p_l947_dfaeb78d22_0 = local_t2p_l947_dfaeb78d22_0._value if not local_t2p_l947_dfaeb78d22_0._state else local_t2p_l947_dfaeb78d22_0.get()
    global _linked_fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5, unit_4d89f1d7a209, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5 = True
    try:
        value_2 = local_t2p_l947_dfaeb78d22_0
        value_3 = value_2.tag
        value_4 = value_3 == 4
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l947_dfaeb78d22_0
            value_7 = value_6.tag
            value_8 = value_7 == 6
            value_5 = value_8
        if value_5:
            value_9 = local_t2p_l947_dfaeb78d22_0
            return value_9
        else:
            pass
        value_10 = local_t2p_l947_dfaeb78d22_0
        value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_10, "string", True)
        local_t2p_l948_6a49b6293e_11 = value_11
        value_13 = local_t2p_l948_6a49b6293e_11
        value_14 = value_13.tag
        value_15 = value_14 == 6
        if value_15:
            value_17 = local_t2p_l948_6a49b6293e_11
            value_16 = value_17
        else:
            value_18 = local_t2p_l948_6a49b6293e_11
            value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_18, True)
            value_20 = value_19
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
            value_16 = value_21
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c = False
def fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, local_t2p_l949_8b2ab5495f_0, local_t2p_l950_7de07bd2bf_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c"
    if not _by_value:
        local_t2p_l949_8b2ab5495f_0 = local_t2p_l949_8b2ab5495f_0._value if not local_t2p_l949_8b2ab5495f_0._state else local_t2p_l949_8b2ab5495f_0.get()
        local_t2p_l950_7de07bd2bf_1 = local_t2p_l950_7de07bd2bf_1._value if not local_t2p_l950_7de07bd2bf_1._state else local_t2p_l950_7de07bd2bf_1.get()
    global _linked_fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c = True
    try:
        value_3 = local_t2p_l949_8b2ab5495f_0
        value_4 = local_t2p_l950_7de07bd2bf_1
        value_5 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_requirePropertyBase_35526_ee468a67d3(state, value_3, value_4, True, True)
        value_6 = local_t2p_l950_7de07bd2bf_1
        value_7 = fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_createdNewProperty_127154_7744565fe1 = False
def fn_t2p_rt_core_ts_createdNewProperty_127154_7744565fe1(state, local_t2p_l951_11288e5c97_0, local_t2p_l952_472874aa9d_1, local_t2p_l953_200146000a_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_createdNewProperty_127154_7744565fe1"
    if not _by_value:
        local_t2p_l951_11288e5c97_0 = local_t2p_l951_11288e5c97_0._value if not local_t2p_l951_11288e5c97_0._state else local_t2p_l951_11288e5c97_0.get()
        local_t2p_l952_472874aa9d_1 = local_t2p_l952_472874aa9d_1._value if not local_t2p_l952_472874aa9d_1._state else local_t2p_l952_472874aa9d_1.get()
        local_t2p_l953_200146000a_2 = local_t2p_l953_200146000a_2._value if not local_t2p_l953_200146000a_2._state else local_t2p_l953_200146000a_2.get()
    global _linked_fn_t2p_rt_core_ts_createdNewProperty_127154_7744565fe1, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_createdNewProperty_127154_7744565fe1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_createdNewProperty_127154_7744565fe1 = True
    try:
        value_4 = local_t2p_l951_11288e5c97_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
        value_7 = _storage._copy_f170232bf178d6(value_6, False)
        local_t2p_l954_f29885f9c6_7 = value_7
        value_9 = local_t2p_l951_11288e5c97_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[9].get() if value_10._addressed & (1 << 9) else value_10._fields[9])
        value_12 = not (value_11)
        if value_12:
            return False
        else:
            pass
        value_13 = local_t2p_l954_f29885f9c6_7
        value_14 = _storage._read_tag_f170232bf178d6(value_13, None)
        value_15 = value_14 == 3
        if value_15:
            value_16 = local_t2p_l954_f29885f9c6_7
            if value_16.tag != 3:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[2] if type(value_16._payload) is tuple else value_16._payload[2].get())
            local_t2p_l955_ed4038ec66_17 = value_17
            value_19 = local_t2p_l955_ed4038ec66_17
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
            local_t2p_l956_b36f784e82_21 = value_21
            value_23 = local_t2p_l952_472874aa9d_1
            value_24 = value_23.tag
            value_25 = value_24 != 4
            value_26 = value_25
            if not value_25:
                value_27 = local_t2p_l955_ed4038ec66_17
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                value_26 = value_29
            value_30 = value_26
            if not value_26:
                value_31 = local_t2p_l955_ed4038ec66_17
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
                value_30 = value_33
            value_34 = value_30
            if not value_30:
                value_35 = local_t2p_l955_ed4038ec66_17
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[4].get() if value_36._addressed & (1 << 4) else value_36._fields[4])
                value_38 = not (value_37)
                value_34 = value_38
            value_39 = value_34
            if not value_34:
                value_40 = local_t2p_l954_f29885f9c6_7
                if value_40.tag != 3:
                    raise PortableFault(1, None)
                value_41 = (value_40._payload[0] if type(value_40._payload) is tuple else value_40._payload[0].get())
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = len(value_42.cells)
                value_44 = int(value_43) & ((1 << 64) - 1)
                value_45 = float(value_44)
                value_46 = local_t2p_l956_b36f784e82_21
                value_47 = value_45 != value_46
                value_39 = value_47
            value_48 = value_39
            if not value_39:
                value_49 = local_t2p_l954_f29885f9c6_7
                if value_49.tag != 3:
                    raise PortableFault(1, None)
                value_50 = (value_49._payload[1] if type(value_49._payload) is tuple else value_49._payload[1].get())
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = len(value_51.cells)
                value_53 = int(value_52) & ((1 << 64) - 1)
                value_54 = float(value_53)
                value_55 = local_t2p_l956_b36f784e82_21
                value_56 = value_54 != value_55
                value_48 = value_56
            value_57 = value_48
            if not value_48:
                value_58 = local_t2p_l952_472874aa9d_1
                if value_58.tag != 4:
                    raise PortableFault(1, None)
                value_59 = (value_58._payload[0] if type(value_58._payload) is tuple else value_58._payload[0].get())
                value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_59, True)
                value_61 = local_t2p_l956_b36f784e82_21
                value_62 = value_60 != value_61
                value_57 = value_62
            if value_57:
                return False
            else:
                pass
            value_63 = local_t2p_l954_f29885f9c6_7
            if value_63.tag != 3:
                raise PortableFault(1, None)
            value_64 = (value_63._payload[0] if type(value_63._payload) is tuple else value_63._payload[0].get())
            if value_64 is None:
                raise PortableFault(1, None)
            value_65 = value_64._value if not value_64._state else value_64.get()
            value_66 = local_t2p_l953_200146000a_2
            value_67 = value_65.capacity
            try:
                value_65.cells.append(_Cell(value_66))
                value_68 = len(value_65.cells)
                value_65.capacity = value_67 if value_68 <= value_67 else max(value_68, max(1, value_67 * 2))
                if value_65.capacity != value_67:
                    value_65.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_69 = local_t2p_l954_f29885f9c6_7
            if value_69.tag != 3:
                raise PortableFault(1, None)
            value_70 = (value_69._payload[1] if type(value_69._payload) is tuple else value_69._payload[1].get())
            if value_70 is None:
                raise PortableFault(1, None)
            value_71 = value_70._value if not value_70._state else value_70.get()
            value_72 = value_71.capacity
            try:
                value_71.cells.append(_Cell(True))
                value_73 = len(value_71.cells)
                value_71.capacity = value_72 if value_73 <= value_72 else max(value_73, max(1, value_72 * 2))
                if value_71.capacity != value_72:
                    value_71.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_74 = None
            try:
                value_76 = local_t2p_l955_ed4038ec66_17
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76._value if not value_76._state else value_76.get()
                value_75 = value_77
            except PortableFault as value_78:
                value_74 = value_78
                value_75 = None
            value_79 = local_t2p_l956_b36f784e82_21
            value_80 = value_79 + 1.0
            if value_74 is not None:
                raise value_74
            value_75._cell(0).value = value_80
            return True
        else:
            pass
        value_81 = local_t2p_l954_f29885f9c6_7
        value_82 = _storage._read_tag_f170232bf178d6(value_81, None)
        value_83 = value_82 != 0
        value_84 = value_83
        if not value_83:
            value_85 = local_t2p_l951_11288e5c97_0
            value_86 = local_t2p_l952_472874aa9d_1
            value_87 = fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_85, value_86, True)
            value_88 = value_87 >= 0.0
            value_84 = value_88
        if value_84:
            return False
        else:
            pass
        value_89 = local_t2p_l951_11288e5c97_0
        value_90 = local_t2p_l952_472874aa9d_1
        value_91 = local_t2p_l953_200146000a_2
        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_89, value_90, value_91, True, True, True, True)
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56 = False
def fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56(state, local_t2p_l1024_b77f686448_0, local_t2p_l1025_d9659c70bd_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56"
    if not _by_value:
        local_t2p_l1024_b77f686448_0 = local_t2p_l1024_b77f686448_0._value if not local_t2p_l1024_b77f686448_0._state else local_t2p_l1024_b77f686448_0.get()
        local_t2p_l1025_d9659c70bd_1 = local_t2p_l1025_d9659c70bd_1._value if not local_t2p_l1025_d9659c70bd_1._state else local_t2p_l1025_d9659c70bd_1.get()
    global _linked_fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56 = True
    try:
        value_3 = local_t2p_l1024_b77f686448_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Boolean construction needs an allocated receiver", True)
            return value_6
        else:
            pass
        value_7 = None
        try:
            value_9 = local_t2p_l1024_b77f686448_0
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
        value_15 = local_t2p_l1025_d9659c70bd_1
        value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0(state, value_14, value_15, True)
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

_linked_fn_t2p_rt_core_ts_jsBigIntLiteral_155896____7e0902af3f = False
def fn_t2p_rt_core_ts_jsBigIntLiteral_155896____7e0902af3f(state, local_t2p_l1200_450631a926_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsBigIntLiteral_155896____7e0902af3f"
    if not _by_value:
        local_t2p_l1200_450631a926_0 = local_t2p_l1200_450631a926_0._value if not local_t2p_l1200_450631a926_0._state else local_t2p_l1200_450631a926_0.get()
    global _linked_fn_t2p_rt_core_ts_jsBigIntLiteral_155896____7e0902af3f, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsBigIntLiteral_155896____7e0902af3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsBigIntLiteral_155896____7e0902af3f = True
    try:
        value_2 = local_t2p_l1200_450631a926_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l1201_bfcf2f5176_5 = _Cell(value_5)
        value_7 = local_t2p_l1201_bfcf2f5176_5
        value_8 = value_7
        local_t2p_l1202_1dbed34ea7_8 = value_8
        value_10 = _Vector([], 0)
        local_t2p_l1203_39f90e2dc3_10 = _Cell(value_10)
        value_12 = local_t2p_l1203_39f90e2dc3_10
        value_13 = value_12
        local_t2p_l1204_5d71d4aaad_13 = value_13
        local_t2p_l1205_51ff5ca962_14 = 0.0
        while True:
            value_16 = local_t2p_l1205_51ff5ca962_14
            value_17 = local_t2p_l1202_1dbed34ea7_8
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = len(value_18.cells)
            value_20 = int(value_19) & ((1 << 64) - 1)
            value_21 = float(value_20)
            value_22 = value_21 - 1.0
            value_23 = value_16 < value_22
            value_24 = value_23
            if not value_24:
                break
            try:
                value_25 = local_t2p_l1202_1dbed34ea7_8
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l1205_51ff5ca962_14
                value_28 = value_27
                if math.isnan(value_28):
                    value_28 = 0
                elif math.isinf(value_28):
                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                else:
                    value_28 = int(value_28)
                value_29 = int(value_28) & ((1 << 64) - 1)
                if value_29 < 0 or value_29 >= len(value_26.cells):
                    raise PortableFault(1, None)
                value_30 = value_26.cells[value_29]
                value_30 = value_30._value if not value_30._state else value_30.get()
                value_31 = value_30 != 95.0
                if value_31:
                    value_32 = local_t2p_l1204_5d71d4aaad_13
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = local_t2p_l1202_1dbed34ea7_8
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = local_t2p_l1205_51ff5ca962_14
                    value_37 = value_36
                    if math.isnan(value_37):
                        value_37 = 0
                    elif math.isinf(value_37):
                        value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                    else:
                        value_37 = int(value_37)
                    value_38 = int(value_37) & ((1 << 64) - 1)
                    if value_38 < 0 or value_38 >= len(value_35.cells):
                        raise PortableFault(1, None)
                    value_39 = value_35.cells[value_38]
                    value_39 = value_39._value if not value_39._state else value_39.get()
                    value_40 = value_33.capacity
                    try:
                        value_33.cells.append(_Cell(value_39))
                        value_41 = len(value_33.cells)
                        value_33.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                        if value_33.capacity != value_40:
                            value_33.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_42 = local_t2p_l1205_51ff5ca962_14
                value_43 = value_42 + 1.0
                local_t2p_l1205_51ff5ca962_14 = value_43
            except _Continue:
                continue
            except _Break:
                break
        value_44 = local_t2p_l1204_5d71d4aaad_13
        if value_44 is None:
            raise PortableFault(1, None)
        value_45 = value_44._value if not value_44._state else value_44.get()
        value_46 = 0.0
        if math.isnan(value_46):
            value_46 = 0
        elif math.isinf(value_46):
            value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
        else:
            value_46 = int(value_46)
        value_47 = int(value_46) & ((1 << 64) - 1)
        value_48 = local_t2p_l1204_5d71d4aaad_13
        if value_48 is None:
            raise PortableFault(1, None)
        value_49 = value_48._value if not value_48._state else value_48.get()
        value_50 = len(value_49.cells)
        value_51 = int(value_50) & ((1 << 64) - 1)
        value_52 = float(value_51)
        value_53 = value_52
        if math.isnan(value_53):
            value_53 = 0
        elif math.isinf(value_53):
            value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
        else:
            value_53 = int(value_53)
        value_54 = int(value_53) & ((1 << 64) - 1)
        if value_47 < 0 or value_54 < value_47 or value_54 > len(value_45.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_55 = bytearray()
        for value_56 in range(value_47, value_54):
            value_57 = value_45.cells[value_56]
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
        value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a(state, value_59, True)
        local_t2p_l1206_497353d60a_60 = value_60
        value_62 = local_t2p_l1206_497353d60a_60
        value_63 = value_62.tag
        value_64 = value_63 != 8
        if value_64:
            value_65 = local_t2p_l1200_450631a926_0
            value_66 = "t2p: malformed BigInt literal " + value_65
            value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_66, True)
            return value_67
        else:
            pass
        value_68 = local_t2p_l1206_497353d60a_60
        return value_68
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e = False
def fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e(state, local_t2p_l1209_2e2e786e38_0, local_t2p_l1210_f2562269ef_1, local_t2p_l1211_2004cbb1f3_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e"
    if not _by_value:
        local_t2p_l1209_2e2e786e38_0 = local_t2p_l1209_2e2e786e38_0._value if not local_t2p_l1209_2e2e786e38_0._state else local_t2p_l1209_2e2e786e38_0.get()
        local_t2p_l1210_f2562269ef_1 = local_t2p_l1210_f2562269ef_1._value if not local_t2p_l1210_f2562269ef_1._state else local_t2p_l1210_f2562269ef_1.get()
        local_t2p_l1211_2004cbb1f3_2 = local_t2p_l1211_2004cbb1f3_2._value if not local_t2p_l1211_2004cbb1f3_2._state else local_t2p_l1211_2004cbb1f3_2.get()
    global _linked_fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e, unit_3d0c4d3b503e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e = True
    try:
        value_4 = local_t2p_l1210_f2562269ef_1
        value_5 = value_4.tag
        value_6 = value_5 == 8
        value_7 = value_6
        if value_6:
            value_8 = local_t2p_l1211_2004cbb1f3_2
            value_9 = value_8.tag
            value_10 = value_9 == 8
            value_7 = value_10
        if value_7:
            value_11 = local_t2p_l1209_2e2e786e38_0
            value_12 = local_t2p_l1210_f2562269ef_1
            if value_12.tag != 8:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            value_14 = local_t2p_l1211_2004cbb1f3_2
            if value_14.tag != 8:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_bigintOperation_153903____72c0b23781(state, value_11, value_13, value_15, True)
            return value_16
        else:
            pass
        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot mix BigInt and other types, use explicit conversions", True)
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_num_163234____603da529ec = False
def fn_t2p_rt_core_ts_num_163234____603da529ec(state, local_t2p_l1273_f9a4ae6046_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_num_163234____603da529ec"
    if not _by_value:
        local_t2p_l1273_f9a4ae6046_0 = local_t2p_l1273_f9a4ae6046_0._value if not local_t2p_l1273_f9a4ae6046_0._state else local_t2p_l1273_f9a4ae6046_0.get()
    global _linked_fn_t2p_rt_core_ts_num_163234____603da529ec, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_num_163234____603da529ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_num_163234____603da529ec = True
    _leaf_result = None
    value_2 = local_t2p_l1273_f9a4ae6046_0
    value_3 = value_2
    value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_3,))
    _leaf_result = value_4
    return _leaf_result

_linked_fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6 = False
def fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6(state, local_t2p_l1289_4acf7b4858_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6"
    if not _by_value:
        local_t2p_l1289_4acf7b4858_0 = local_t2p_l1289_4acf7b4858_0._value if not local_t2p_l1289_4acf7b4858_0._state else local_t2p_l1289_4acf7b4858_0.get()
    global _linked_fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6 = True
    try:
        value_2 = local_t2p_l1289_4acf7b4858_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        if value_4:
            return False
        else:
            pass
        value_5 = local_t2p_l1289_4acf7b4858_0
        value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "match", True)
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_5, value_6, True)
        local_t2p_l1290_1f4f246d68_7 = value_7
        value_9 = local_t2p_l1290_1f4f246d68_7
        value_10 = value_9.tag
        value_11 = value_10 != 0
        if value_11:
            value_12 = local_t2p_l1290_1f4f246d68_7
            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l1289_4acf7b4858_0
        if value_14.tag != 7:
            raise PortableFault(1, None)
        value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[6].get() if value_16._addressed & (1 << 6) else value_16._fields[6])
        value_18 = _storage._read_tag_f170232bf178d6(value_17, None)
        value_19 = value_18 == 22
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0 = False
def fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0(state, local_t2p_l1411_4909ad9f3c_0, local_t2p_l1412_ae748a23bd_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0"
    if not _by_value:
        local_t2p_l1411_4909ad9f3c_0 = local_t2p_l1411_4909ad9f3c_0._value if not local_t2p_l1411_4909ad9f3c_0._state else local_t2p_l1411_4909ad9f3c_0.get()
        local_t2p_l1412_ae748a23bd_1 = local_t2p_l1412_ae748a23bd_1._value if not local_t2p_l1412_ae748a23bd_1._state else local_t2p_l1412_ae748a23bd_1.get()
    global _linked_fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0 = True
    try:
        value_3 = local_t2p_l1411_4909ad9f3c_0
        value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_3, "repeat", True)
        local_t2p_l1413_db7f8324f5_4 = value_4
        value_6 = local_t2p_l1412_ae748a23bd_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_7, True)
        local_t2p_l1414_bb53569d08_8 = value_8
        value_10 = local_t2p_l1414_bb53569d08_8
        value_11 = value_10 < 0.0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l1414_bb53569d08_8
            if 0.0 == 0.0:
                value_14 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
            else:
                value_14 = 1.0 / 0.0
            value_15 = value_13 == value_14
            value_12 = value_15
        if value_12:
            value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            value_17 = local_t2p_l1414_bb53569d08_8
            local_t2p_l1415_7f79b0c548_17 = value_17
            value_19 = local_t2p_l1415_7f79b0c548_17
            value_20 = value_19 == 0.0
            if value_20:
                value_21 = "0"
            else:
                value_22 = local_t2p_l1415_7f79b0c548_17
                value_23 = _t2p_float_text(value_22, 64, "Decimal")
                value_21 = value_23
            value_24 = value_21
            value_25 = value_24 + ""
            value_26 = "Invalid count value: " + value_25
            value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_16, value_26, True)
            value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_27, True)
            return value_28
        else:
            pass
        value_29 = local_t2p_l1414_bb53569d08_8
        value_30 = local_t2p_l1413_db7f8324f5_4
        value_31 = len(value_30.encode('utf-16-le')) // 2
        value_32 = int(value_31) & ((1 << 64) - 1)
        value_33 = float(value_32)
        value_34 = value_29 * value_33
        value_35 = value_34 > 536870888.0
        if value_35:
            value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_36, "Invalid string length", True)
            value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_37, True)
            return value_38
        else:
            pass
        local_t2p_l1416_b1b9360b0e_38 = ""
        value_40 = local_t2p_l1413_db7f8324f5_4
        local_t2p_l1417_99a0287a9e_40 = value_40
        value_42 = local_t2p_l1414_bb53569d08_8
        local_t2p_l1418_902e7ed3e9_42 = value_42
        while True:
            value_44 = local_t2p_l1418_902e7ed3e9_42
            value_45 = value_44 > 0.0
            value_46 = value_45
            if not value_46:
                break
            try:
                value_47 = local_t2p_l1418_902e7ed3e9_42
                if 2.0 == 0.0:
                    value_48 = float('nan')
                else:
                    try:
                        value_48 = math.fmod(value_47, 2.0)
                    except ValueError:
                        value_48 = float('nan')
                value_49 = value_48 == 1.0
                if value_49:
                    value_50 = local_t2p_l1416_b1b9360b0e_38
                    value_51 = local_t2p_l1417_99a0287a9e_40
                    value_52 = value_50 + value_51
                    local_t2p_l1416_b1b9360b0e_38 = value_52
                else:
                    pass
                value_53 = local_t2p_l1418_902e7ed3e9_42
                value_54 = local_t2p_l1418_902e7ed3e9_42
                if 2.0 == 0.0:
                    value_55 = float('nan')
                else:
                    try:
                        value_55 = math.fmod(value_54, 2.0)
                    except ValueError:
                        value_55 = float('nan')
                value_56 = value_53 - value_55
                if 2.0 == 0.0:
                    value_57 = float('nan') if value_56 == 0.0 or math.isnan(value_56) else math.copysign(float('inf'), value_56 * math.copysign(1.0, 2.0))
                else:
                    value_57 = value_56 / 2.0
                local_t2p_l1418_902e7ed3e9_42 = value_57
                value_58 = local_t2p_l1418_902e7ed3e9_42
                value_59 = value_58 > 0.0
                if value_59:
                    value_60 = local_t2p_l1417_99a0287a9e_40
                    value_61 = local_t2p_l1417_99a0287a9e_40
                    value_62 = value_60 + value_61
                    local_t2p_l1417_99a0287a9e_40 = value_62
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
        value_63 = local_t2p_l1416_b1b9360b0e_38
        value_64 = value_63
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
        return value_65
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_pushCodePoint_187879____b69742f87f(state, local_t2p_l1565_1c867710b4_0, local_t2p_l1566_95039040d1_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_pushCodePoint_187879____b69742f87f"
    if not _by_value:
        local_t2p_l1565_1c867710b4_0 = local_t2p_l1565_1c867710b4_0._value if not local_t2p_l1565_1c867710b4_0._state else local_t2p_l1565_1c867710b4_0.get()
        local_t2p_l1566_95039040d1_1 = local_t2p_l1566_95039040d1_1._value if not local_t2p_l1566_95039040d1_1._state else local_t2p_l1566_95039040d1_1.get()
    try:
        value_3 = local_t2p_l1566_95039040d1_1
        value_4 = value_3 >= 65536.0
        if value_4:
            value_5 = local_t2p_l1565_1c867710b4_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = local_t2p_l1566_95039040d1_1
            value_8 = value_7 - 65536.0
            value_9 = local_t2p_l1566_95039040d1_1
            value_10 = value_9 - 65536.0
            if 1024.0 == 0.0:
                value_11 = float('nan')
            else:
                try:
                    value_11 = math.fmod(value_10, 1024.0)
                except ValueError:
                    value_11 = float('nan')
            value_12 = value_8 - value_11
            if 1024.0 == 0.0:
                value_13 = float('nan') if value_12 == 0.0 or math.isnan(value_12) else math.copysign(float('inf'), value_12 * math.copysign(1.0, 1024.0))
            else:
                value_13 = value_12 / 1024.0
            value_14 = 55296.0 + value_13
            value_15 = value_6.capacity
            try:
                value_6.cells.append(_Cell(value_14))
                value_16 = len(value_6.cells)
                value_6.capacity = value_15 if value_16 <= value_15 else max(value_16, max(1, value_15 * 2))
                if value_6.capacity != value_15:
                    value_6.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_17 = local_t2p_l1565_1c867710b4_0
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = local_t2p_l1566_95039040d1_1
            value_20 = value_19 - 65536.0
            if 1024.0 == 0.0:
                value_21 = float('nan')
            else:
                try:
                    value_21 = math.fmod(value_20, 1024.0)
                except ValueError:
                    value_21 = float('nan')
            value_22 = 56320.0 + value_21
            value_23 = value_18.capacity
            try:
                value_18.cells.append(_Cell(value_22))
                value_24 = len(value_18.cells)
                value_18.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
                if value_18.capacity != value_23:
                    value_18.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            value_25 = local_t2p_l1565_1c867710b4_0
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = local_t2p_l1566_95039040d1_1
            value_28 = value_26.capacity
            try:
                value_26.cells.append(_Cell(value_27))
                value_29 = len(value_26.cells)
                value_26.capacity = value_28 if value_29 <= value_28 else max(value_29, max(1, value_28 * 2))
                if value_26.capacity != value_28:
                    value_26.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arraySome_204465____a05551b1de = False
def fn_t2p_rt_core_ts_arraySome_204465____a05551b1de(state, local_t2p_l1781_1b4cc8ff69_0, local_t2p_l1782_c3dc9bbc4e_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arraySome_204465____a05551b1de"
    if not _by_value:
        local_t2p_l1781_1b4cc8ff69_0 = local_t2p_l1781_1b4cc8ff69_0._value if not local_t2p_l1781_1b4cc8ff69_0._state else local_t2p_l1781_1b4cc8ff69_0.get()
        local_t2p_l1782_c3dc9bbc4e_1 = local_t2p_l1782_c3dc9bbc4e_1._value if not local_t2p_l1782_c3dc9bbc4e_1._state else local_t2p_l1782_c3dc9bbc4e_1.get()
    global _linked_fn_t2p_rt_core_ts_arraySome_204465____a05551b1de, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arraySome_204465____a05551b1de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arraySome_204465____a05551b1de = True
    try:
        value_3 = local_t2p_l1781_1b4cc8ff69_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1783_c846255eaf_4 = value_4
        value_6 = local_t2p_l1782_c3dc9bbc4e_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l1784_efa9f9f464_7 = value_7
        value_9 = local_t2p_l1784_efa9f9f464_7
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_9, True)
        value_11 = local_t2p_l1782_c3dc9bbc4e_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        local_t2p_l1785_f7aec42a27_12 = value_12
        local_t2p_l1786_18075c2c29_13 = 0.0
        while True:
            value_15 = local_t2p_l1786_18075c2c29_13
            value_16 = local_t2p_l1783_c846255eaf_4
            value_17 = value_15 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l1781_1b4cc8ff69_0
                value_20 = local_t2p_l1786_18075c2c29_13
                local_t2p_l1787_4c4167fdca_20 = value_20
                value_22 = local_t2p_l1787_4c4167fdca_20
                value_23 = value_22 == 0.0
                if value_23:
                    value_24 = "0"
                else:
                    value_25 = local_t2p_l1787_4c4167fdca_20
                    value_26 = _t2p_float_text(value_25, 64, "Decimal")
                    value_24 = value_26
                value_27 = value_24
                value_28 = "" + value_27
                value_29 = fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_19, value_28, True)
                value_30 = value_29
                if value_29:
                    value_31 = local_t2p_l1784_efa9f9f464_7
                    value_32 = local_t2p_l1785_f7aec42a27_12
                    value_33 = local_t2p_l1781_1b4cc8ff69_0
                    value_34 = local_t2p_l1786_18075c2c29_13
                    value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_33, value_34, True)
                    value_36 = _Cell(value_35)
                    value_37 = local_t2p_l1786_18075c2c29_13
                    value_38 = value_37
                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
                    value_40 = _Cell(value_39)
                    value_41 = local_t2p_l1781_1b4cc8ff69_0
                    value_42 = _Cell(value_41)
                    value_43 = _Vector([value_36, value_40, value_42], 3)
                    local_t2p_l1788_4e6c2848ab_43 = _Cell(value_43)
                    value_45 = local_t2p_l1788_4e6c2848ab_43
                    value_46 = value_45
                    value_47 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_31, value_32, value_46, True)
                    value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
                    value_30 = value_48
                if value_30:
                    value_49 = True
                    value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
                    return value_50
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_51 = local_t2p_l1786_18075c2c29_13
                value_52 = value_51 + 1.0
                local_t2p_l1786_18075c2c29_13 = value_52
            except _Continue:
                continue
            except _Break:
                break
        value_53 = False
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
        return value_54
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_sortMergeLow_220764____e0edde22c2 = False
def fn_t2p_rt_core_ts_sortMergeLow_220764____e0edde22c2(state, local_t2p_l1998_b44d98d499_0, local_t2p_l1999_8519d420e3_1, local_t2p_l2000_20f210833c_2, local_t2p_l2001_7ef093e21e_3, local_t2p_l2002_46b133a14b_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortMergeLow_220764____e0edde22c2"
    if not _by_value:
        local_t2p_l1998_b44d98d499_0 = local_t2p_l1998_b44d98d499_0._value if not local_t2p_l1998_b44d98d499_0._state else local_t2p_l1998_b44d98d499_0.get()
        local_t2p_l1999_8519d420e3_1 = local_t2p_l1999_8519d420e3_1._value if not local_t2p_l1999_8519d420e3_1._state else local_t2p_l1999_8519d420e3_1.get()
        local_t2p_l2000_20f210833c_2 = local_t2p_l2000_20f210833c_2._value if not local_t2p_l2000_20f210833c_2._state else local_t2p_l2000_20f210833c_2.get()
        local_t2p_l2001_7ef093e21e_3 = local_t2p_l2001_7ef093e21e_3._value if not local_t2p_l2001_7ef093e21e_3._state else local_t2p_l2001_7ef093e21e_3.get()
        local_t2p_l2002_46b133a14b_4 = local_t2p_l2002_46b133a14b_4._value if not local_t2p_l2002_46b133a14b_4._state else local_t2p_l2002_46b133a14b_4.get()
    global _linked_fn_t2p_rt_core_ts_sortMergeLow_220764____e0edde22c2, unit_4d89f1d7a209, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_sortMergeLow_220764____e0edde22c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_sortMergeLow_220764____e0edde22c2 = True
    try:
        value_6 = local_t2p_l1998_b44d98d499_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        local_t2p_l2003_7af383778a_8 = value_8
        value_10 = local_t2p_l2000_20f210833c_2
        local_t2p_l2004_c38ca3cb0f_10 = value_10
        value_12 = local_t2p_l2002_46b133a14b_4
        local_t2p_l2005_5e6587bdf0_12 = value_12
        value_14 = local_t2p_l2003_7af383778a_8
        value_15 = local_t2p_l1999_8519d420e3_1
        value_16 = local_t2p_l2004_c38ca3cb0f_10
        value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_sortSlice_217714____e81eb4a01d(state, value_14, value_15, value_16, True)
        local_t2p_l2006_4eeafad773_17 = value_17
        value_19 = local_t2p_l1999_8519d420e3_1
        local_t2p_l2007_8fcd3faea7_19 = value_19
        local_t2p_l2008_5f870fe065_20 = 0.0
        value_22 = local_t2p_l2001_7ef093e21e_3
        local_t2p_l2009_f670b30780_22 = value_22
        value_24 = None
        try:
            value_26 = local_t2p_l2003_7af383778a_8
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_25 = value_27
        except PortableFault as value_28:
            value_24 = value_28
            value_25 = None
        value_29 = local_t2p_l2007_8fcd3faea7_19
        value_30 = value_29
        if math.isnan(value_30):
            value_30 = 0
        elif math.isinf(value_30):
            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
        else:
            value_30 = int(value_30)
        value_31 = int(value_30) & ((1 << 64) - 1)
        value_32 = local_t2p_l2003_7af383778a_8
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = local_t2p_l2009_f670b30780_22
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
        if value_24 is not None:
            raise value_24
        if value_31 < 0 or value_31 >= len(value_25.cells):
            raise PortableFault(1, None)
        value_25.cells[value_31].value = value_37
        value_38 = local_t2p_l2007_8fcd3faea7_19
        value_39 = value_38 + 1.0
        local_t2p_l2007_8fcd3faea7_19 = value_39
        value_40 = local_t2p_l2009_f670b30780_22
        value_41 = value_40 + 1.0
        local_t2p_l2009_f670b30780_22 = value_41
        value_42 = local_t2p_l2005_5e6587bdf0_12
        value_43 = value_42 - 1.0
        local_t2p_l2005_5e6587bdf0_12 = value_43
        local_t2p_l2010_212b194a15_43 = 0.0
        value_45 = local_t2p_l2005_5e6587bdf0_12
        value_46 = value_45 == 0.0
        if value_46:
            local_t2p_l2010_212b194a15_43 = 1.0
        else:
            value_47 = local_t2p_l2004_c38ca3cb0f_10
            value_48 = value_47 == 1.0
            if value_48:
                local_t2p_l2010_212b194a15_43 = 2.0
            else:
                pass
        value_49 = local_t2p_l1998_b44d98d499_0
        if value_49 is None:
            raise PortableFault(1, None)
        value_50 = value_49._value if not value_49._state else value_49.get()
        value_51 = (value_50._fields[7].get() if value_50._addressed & (1 << 7) else value_50._fields[7])
        local_t2p_l2011_a12269e2a2_51 = value_51
        while True:
            value_53 = local_t2p_l2010_212b194a15_43
            value_54 = value_53 == 0.0
            value_55 = value_54
            if not value_55:
                break
            try:
                local_t2p_l2012_bae27620fb_55 = 0.0
                local_t2p_l2013_55024c2d40_56 = 0.0
                while True:
                    value_58 = local_t2p_l2010_212b194a15_43
                    value_59 = value_58 == 0.0
                    value_60 = value_59
                    if not value_60:
                        break
                    try:
                        value_61 = local_t2p_l1998_b44d98d499_0
                        value_62 = local_t2p_l2003_7af383778a_8
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62._value if not value_62._state else value_62.get()
                        value_64 = local_t2p_l2009_f670b30780_22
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
                        value_68 = local_t2p_l2006_4eeafad773_17
                        if value_68 is None:
                            raise PortableFault(1, None)
                        value_69 = value_68._value if not value_68._state else value_68.get()
                        value_70 = local_t2p_l2008_5f870fe065_20
                        value_71 = value_70
                        if math.isnan(value_71):
                            value_71 = 0
                        elif math.isinf(value_71):
                            value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                        else:
                            value_71 = int(value_71)
                        value_72 = int(value_71) & ((1 << 64) - 1)
                        if value_72 < 0 or value_72 >= len(value_69.cells):
                            raise PortableFault(1, None)
                        value_73 = value_69.cells[value_72]
                        value_73 = value_73._value if not value_73._state else value_73.get()
                        value_74 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_61, value_67, value_73, True)
                        value_75 = value_74 < 0.0
                        if value_75:
                            value_76 = None
                            try:
                                value_78 = local_t2p_l2003_7af383778a_8
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78._value if not value_78._state else value_78.get()
                                value_77 = value_79
                            except PortableFault as value_80:
                                value_76 = value_80
                                value_77 = None
                            value_81 = local_t2p_l2007_8fcd3faea7_19
                            value_82 = value_81
                            if math.isnan(value_82):
                                value_82 = 0
                            elif math.isinf(value_82):
                                value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                            else:
                                value_82 = int(value_82)
                            value_83 = int(value_82) & ((1 << 64) - 1)
                            value_84 = local_t2p_l2003_7af383778a_8
                            if value_84 is None:
                                raise PortableFault(1, None)
                            value_85 = value_84._value if not value_84._state else value_84.get()
                            value_86 = local_t2p_l2009_f670b30780_22
                            value_87 = value_86
                            if math.isnan(value_87):
                                value_87 = 0
                            elif math.isinf(value_87):
                                value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
                            else:
                                value_87 = int(value_87)
                            value_88 = int(value_87) & ((1 << 64) - 1)
                            if value_88 < 0 or value_88 >= len(value_85.cells):
                                raise PortableFault(1, None)
                            value_89 = value_85.cells[value_88]
                            value_89 = value_89._value if not value_89._state else value_89.get()
                            if value_76 is not None:
                                raise value_76
                            if value_83 < 0 or value_83 >= len(value_77.cells):
                                raise PortableFault(1, None)
                            value_77.cells[value_83].value = value_89
                            value_90 = local_t2p_l2007_8fcd3faea7_19
                            value_91 = value_90 + 1.0
                            local_t2p_l2007_8fcd3faea7_19 = value_91
                            value_92 = local_t2p_l2009_f670b30780_22
                            value_93 = value_92 + 1.0
                            local_t2p_l2009_f670b30780_22 = value_93
                            value_94 = local_t2p_l2013_55024c2d40_56
                            value_95 = value_94 + 1.0
                            local_t2p_l2013_55024c2d40_56 = value_95
                            value_96 = local_t2p_l2005_5e6587bdf0_12
                            value_97 = value_96 - 1.0
                            local_t2p_l2005_5e6587bdf0_12 = value_97
                            local_t2p_l2012_bae27620fb_55 = 0.0
                            value_98 = local_t2p_l2005_5e6587bdf0_12
                            value_99 = value_98 == 0.0
                            if value_99:
                                local_t2p_l2010_212b194a15_43 = 1.0
                            else:
                                value_100 = local_t2p_l2013_55024c2d40_56
                                value_101 = local_t2p_l2011_a12269e2a2_51
                                value_102 = value_100 >= value_101
                                if value_102:
                                    raise _Break()
                                else:
                                    pass
                        else:
                            value_103 = None
                            try:
                                value_105 = local_t2p_l2003_7af383778a_8
                                if value_105 is None:
                                    raise PortableFault(1, None)
                                value_106 = value_105._value if not value_105._state else value_105.get()
                                value_104 = value_106
                            except PortableFault as value_107:
                                value_103 = value_107
                                value_104 = None
                            value_108 = local_t2p_l2007_8fcd3faea7_19
                            value_109 = value_108
                            if math.isnan(value_109):
                                value_109 = 0
                            elif math.isinf(value_109):
                                value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
                            else:
                                value_109 = int(value_109)
                            value_110 = int(value_109) & ((1 << 64) - 1)
                            value_111 = local_t2p_l2006_4eeafad773_17
                            if value_111 is None:
                                raise PortableFault(1, None)
                            value_112 = value_111._value if not value_111._state else value_111.get()
                            value_113 = local_t2p_l2008_5f870fe065_20
                            value_114 = value_113
                            if math.isnan(value_114):
                                value_114 = 0
                            elif math.isinf(value_114):
                                value_114 = ((1 << 64) - 1) if value_114 > 0 else 0
                            else:
                                value_114 = int(value_114)
                            value_115 = int(value_114) & ((1 << 64) - 1)
                            if value_115 < 0 or value_115 >= len(value_112.cells):
                                raise PortableFault(1, None)
                            value_116 = value_112.cells[value_115]
                            value_116 = value_116._value if not value_116._state else value_116.get()
                            if value_103 is not None:
                                raise value_103
                            if value_110 < 0 or value_110 >= len(value_104.cells):
                                raise PortableFault(1, None)
                            value_104.cells[value_110].value = value_116
                            value_117 = local_t2p_l2007_8fcd3faea7_19
                            value_118 = value_117 + 1.0
                            local_t2p_l2007_8fcd3faea7_19 = value_118
                            value_119 = local_t2p_l2008_5f870fe065_20
                            value_120 = value_119 + 1.0
                            local_t2p_l2008_5f870fe065_20 = value_120
                            value_121 = local_t2p_l2012_bae27620fb_55
                            value_122 = value_121 + 1.0
                            local_t2p_l2012_bae27620fb_55 = value_122
                            value_123 = local_t2p_l2004_c38ca3cb0f_10
                            value_124 = value_123 - 1.0
                            local_t2p_l2004_c38ca3cb0f_10 = value_124
                            local_t2p_l2013_55024c2d40_56 = 0.0
                            value_125 = local_t2p_l2004_c38ca3cb0f_10
                            value_126 = value_125 == 1.0
                            if value_126:
                                local_t2p_l2010_212b194a15_43 = 2.0
                            else:
                                value_127 = local_t2p_l2012_bae27620fb_55
                                value_128 = local_t2p_l2011_a12269e2a2_51
                                value_129 = value_127 >= value_128
                                if value_129:
                                    raise _Break()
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
                value_130 = local_t2p_l2010_212b194a15_43
                value_131 = value_130 != 0.0
                if value_131:
                    raise _Break()
                else:
                    pass
                value_132 = local_t2p_l2011_a12269e2a2_51
                value_133 = value_132 + 1.0
                local_t2p_l2011_a12269e2a2_51 = value_133
                local_t2p_l2014_0259681da8_133 = True
                while True:
                    value_135 = local_t2p_l2010_212b194a15_43
                    value_136 = value_135 == 0.0
                    value_137 = value_136
                    if value_136:
                        value_138 = local_t2p_l2014_0259681da8_133
                        value_139 = value_138
                        if not value_138:
                            value_140 = local_t2p_l2012_bae27620fb_55
                            value_141 = state.global_t2p_rt_core_ts_sortMinGallop_215422____6b4c42a015
                            value_141 = value_141._value if not value_141._state else value_141.get()
                            value_142 = value_140 >= value_141
                            value_139 = value_142
                        value_143 = value_139
                        if not value_139:
                            value_144 = local_t2p_l2013_55024c2d40_56
                            value_145 = state.global_t2p_rt_core_ts_sortMinGallop_215422____6b4c42a015
                            value_145 = value_145._value if not value_145._state else value_145.get()
                            value_146 = value_144 >= value_145
                            value_143 = value_146
                        value_137 = value_143
                    value_147 = value_137
                    if not value_147:
                        break
                    try:
                        local_t2p_l2014_0259681da8_133 = False
                        value_148 = local_t2p_l2011_a12269e2a2_51
                        value_149 = value_148 - 1.0
                        local_t2p_l2011_a12269e2a2_51 = value_149
                        value_150 = local_t2p_l2011_a12269e2a2_51
                        value_151 = value_150 < 1.0
                        if value_151:
                            local_t2p_l2011_a12269e2a2_51 = 1.0
                        else:
                            pass
                        value_152 = None
                        try:
                            value_154 = local_t2p_l1998_b44d98d499_0
                            if value_154 is None:
                                raise PortableFault(1, None)
                            value_155 = value_154._value if not value_154._state else value_154.get()
                            value_153 = value_155
                        except PortableFault as value_156:
                            value_152 = value_156
                            value_153 = None
                        value_157 = local_t2p_l2011_a12269e2a2_51
                        if value_152 is not None:
                            raise value_152
                        value_153._cell(7).value = value_157
                        value_158 = local_t2p_l1998_b44d98d499_0
                        value_159 = local_t2p_l2006_4eeafad773_17
                        value_160 = local_t2p_l2003_7af383778a_8
                        if value_160 is None:
                            raise PortableFault(1, None)
                        value_161 = value_160._value if not value_160._state else value_160.get()
                        value_162 = local_t2p_l2009_f670b30780_22
                        value_163 = value_162
                        if math.isnan(value_163):
                            value_163 = 0
                        elif math.isinf(value_163):
                            value_163 = ((1 << 64) - 1) if value_163 > 0 else 0
                        else:
                            value_163 = int(value_163)
                        value_164 = int(value_163) & ((1 << 64) - 1)
                        if value_164 < 0 or value_164 >= len(value_161.cells):
                            raise PortableFault(1, None)
                        value_165 = value_161.cells[value_164]
                        value_165 = value_165._value if not value_165._state else value_165.get()
                        value_166 = local_t2p_l2008_5f870fe065_20
                        value_167 = local_t2p_l2004_c38ca3cb0f_10
                        value_168 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3(state, value_158, value_159, value_165, value_166, value_167, 0.0, True)
                        local_t2p_l2012_bae27620fb_55 = value_168
                        value_169 = local_t2p_l2012_bae27620fb_55
                        value_170 = value_169 > 0.0
                        if value_170:
                            value_171 = local_t2p_l2006_4eeafad773_17
                            value_172 = local_t2p_l2008_5f870fe065_20
                            value_173 = local_t2p_l2003_7af383778a_8
                            value_174 = local_t2p_l2007_8fcd3faea7_19
                            value_175 = local_t2p_l2012_bae27620fb_55
                            value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, value_171, value_172, value_173, value_174, value_175, True)
                            value_177 = local_t2p_l2007_8fcd3faea7_19
                            value_178 = local_t2p_l2012_bae27620fb_55
                            value_179 = value_177 + value_178
                            local_t2p_l2007_8fcd3faea7_19 = value_179
                            value_180 = local_t2p_l2008_5f870fe065_20
                            value_181 = local_t2p_l2012_bae27620fb_55
                            value_182 = value_180 + value_181
                            local_t2p_l2008_5f870fe065_20 = value_182
                            value_183 = local_t2p_l2004_c38ca3cb0f_10
                            value_184 = local_t2p_l2012_bae27620fb_55
                            value_185 = value_183 - value_184
                            local_t2p_l2004_c38ca3cb0f_10 = value_185
                            value_186 = local_t2p_l2004_c38ca3cb0f_10
                            value_187 = value_186 == 1.0
                            if value_187:
                                local_t2p_l2010_212b194a15_43 = 2.0
                                raise _Break()
                            else:
                                pass
                            value_188 = local_t2p_l2004_c38ca3cb0f_10
                            value_189 = value_188 == 0.0
                            if value_189:
                                local_t2p_l2010_212b194a15_43 = 1.0
                                raise _Break()
                            else:
                                pass
                        else:
                            pass
                        value_190 = None
                        try:
                            value_192 = local_t2p_l2003_7af383778a_8
                            if value_192 is None:
                                raise PortableFault(1, None)
                            value_193 = value_192._value if not value_192._state else value_192.get()
                            value_191 = value_193
                        except PortableFault as value_194:
                            value_190 = value_194
                            value_191 = None
                        value_195 = local_t2p_l2007_8fcd3faea7_19
                        value_196 = value_195
                        if math.isnan(value_196):
                            value_196 = 0
                        elif math.isinf(value_196):
                            value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                        else:
                            value_196 = int(value_196)
                        value_197 = int(value_196) & ((1 << 64) - 1)
                        value_198 = local_t2p_l2003_7af383778a_8
                        if value_198 is None:
                            raise PortableFault(1, None)
                        value_199 = value_198._value if not value_198._state else value_198.get()
                        value_200 = local_t2p_l2009_f670b30780_22
                        value_201 = value_200
                        if math.isnan(value_201):
                            value_201 = 0
                        elif math.isinf(value_201):
                            value_201 = ((1 << 64) - 1) if value_201 > 0 else 0
                        else:
                            value_201 = int(value_201)
                        value_202 = int(value_201) & ((1 << 64) - 1)
                        if value_202 < 0 or value_202 >= len(value_199.cells):
                            raise PortableFault(1, None)
                        value_203 = value_199.cells[value_202]
                        value_203 = value_203._value if not value_203._state else value_203.get()
                        if value_190 is not None:
                            raise value_190
                        if value_197 < 0 or value_197 >= len(value_191.cells):
                            raise PortableFault(1, None)
                        value_191.cells[value_197].value = value_203
                        value_204 = local_t2p_l2007_8fcd3faea7_19
                        value_205 = value_204 + 1.0
                        local_t2p_l2007_8fcd3faea7_19 = value_205
                        value_206 = local_t2p_l2009_f670b30780_22
                        value_207 = value_206 + 1.0
                        local_t2p_l2009_f670b30780_22 = value_207
                        value_208 = local_t2p_l2005_5e6587bdf0_12
                        value_209 = value_208 - 1.0
                        local_t2p_l2005_5e6587bdf0_12 = value_209
                        value_210 = local_t2p_l2005_5e6587bdf0_12
                        value_211 = value_210 == 0.0
                        if value_211:
                            local_t2p_l2010_212b194a15_43 = 1.0
                            raise _Break()
                        else:
                            pass
                        value_212 = local_t2p_l1998_b44d98d499_0
                        value_213 = local_t2p_l2003_7af383778a_8
                        value_214 = local_t2p_l2006_4eeafad773_17
                        if value_214 is None:
                            raise PortableFault(1, None)
                        value_215 = value_214._value if not value_214._state else value_214.get()
                        value_216 = local_t2p_l2008_5f870fe065_20
                        value_217 = value_216
                        if math.isnan(value_217):
                            value_217 = 0
                        elif math.isinf(value_217):
                            value_217 = ((1 << 64) - 1) if value_217 > 0 else 0
                        else:
                            value_217 = int(value_217)
                        value_218 = int(value_217) & ((1 << 64) - 1)
                        if value_218 < 0 or value_218 >= len(value_215.cells):
                            raise PortableFault(1, None)
                        value_219 = value_215.cells[value_218]
                        value_219 = value_219._value if not value_219._state else value_219.get()
                        value_220 = local_t2p_l2009_f670b30780_22
                        value_221 = local_t2p_l2005_5e6587bdf0_12
                        value_222 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_sortGallopLeft_218271____1cdcd36d04(state, value_212, value_213, value_219, value_220, value_221, 0.0, True)
                        local_t2p_l2013_55024c2d40_56 = value_222
                        value_223 = local_t2p_l2013_55024c2d40_56
                        value_224 = value_223 > 0.0
                        if value_224:
                            value_225 = local_t2p_l2003_7af383778a_8
                            value_226 = local_t2p_l2009_f670b30780_22
                            value_227 = local_t2p_l2003_7af383778a_8
                            value_228 = local_t2p_l2007_8fcd3faea7_19
                            value_229 = local_t2p_l2013_55024c2d40_56
                            value_230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, value_225, value_226, value_227, value_228, value_229, True)
                            value_231 = local_t2p_l2007_8fcd3faea7_19
                            value_232 = local_t2p_l2013_55024c2d40_56
                            value_233 = value_231 + value_232
                            local_t2p_l2007_8fcd3faea7_19 = value_233
                            value_234 = local_t2p_l2009_f670b30780_22
                            value_235 = local_t2p_l2013_55024c2d40_56
                            value_236 = value_234 + value_235
                            local_t2p_l2009_f670b30780_22 = value_236
                            value_237 = local_t2p_l2005_5e6587bdf0_12
                            value_238 = local_t2p_l2013_55024c2d40_56
                            value_239 = value_237 - value_238
                            local_t2p_l2005_5e6587bdf0_12 = value_239
                            value_240 = local_t2p_l2005_5e6587bdf0_12
                            value_241 = value_240 == 0.0
                            if value_241:
                                local_t2p_l2010_212b194a15_43 = 1.0
                                raise _Break()
                            else:
                                pass
                        else:
                            pass
                        value_242 = None
                        try:
                            value_244 = local_t2p_l2003_7af383778a_8
                            if value_244 is None:
                                raise PortableFault(1, None)
                            value_245 = value_244._value if not value_244._state else value_244.get()
                            value_243 = value_245
                        except PortableFault as value_246:
                            value_242 = value_246
                            value_243 = None
                        value_247 = local_t2p_l2007_8fcd3faea7_19
                        value_248 = value_247
                        if math.isnan(value_248):
                            value_248 = 0
                        elif math.isinf(value_248):
                            value_248 = ((1 << 64) - 1) if value_248 > 0 else 0
                        else:
                            value_248 = int(value_248)
                        value_249 = int(value_248) & ((1 << 64) - 1)
                        value_250 = local_t2p_l2006_4eeafad773_17
                        if value_250 is None:
                            raise PortableFault(1, None)
                        value_251 = value_250._value if not value_250._state else value_250.get()
                        value_252 = local_t2p_l2008_5f870fe065_20
                        value_253 = value_252
                        if math.isnan(value_253):
                            value_253 = 0
                        elif math.isinf(value_253):
                            value_253 = ((1 << 64) - 1) if value_253 > 0 else 0
                        else:
                            value_253 = int(value_253)
                        value_254 = int(value_253) & ((1 << 64) - 1)
                        if value_254 < 0 or value_254 >= len(value_251.cells):
                            raise PortableFault(1, None)
                        value_255 = value_251.cells[value_254]
                        value_255 = value_255._value if not value_255._state else value_255.get()
                        if value_242 is not None:
                            raise value_242
                        if value_249 < 0 or value_249 >= len(value_243.cells):
                            raise PortableFault(1, None)
                        value_243.cells[value_249].value = value_255
                        value_256 = local_t2p_l2007_8fcd3faea7_19
                        value_257 = value_256 + 1.0
                        local_t2p_l2007_8fcd3faea7_19 = value_257
                        value_258 = local_t2p_l2008_5f870fe065_20
                        value_259 = value_258 + 1.0
                        local_t2p_l2008_5f870fe065_20 = value_259
                        value_260 = local_t2p_l2004_c38ca3cb0f_10
                        value_261 = value_260 - 1.0
                        local_t2p_l2004_c38ca3cb0f_10 = value_261
                        value_262 = local_t2p_l2004_c38ca3cb0f_10
                        value_263 = value_262 == 1.0
                        if value_263:
                            local_t2p_l2010_212b194a15_43 = 2.0
                            raise _Break()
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
                value_264 = local_t2p_l2010_212b194a15_43
                value_265 = value_264 != 0.0
                if value_265:
                    raise _Break()
                else:
                    pass
                value_266 = local_t2p_l2011_a12269e2a2_51
                value_267 = value_266 + 1.0
                local_t2p_l2011_a12269e2a2_51 = value_267
                value_268 = None
                try:
                    value_270 = local_t2p_l1998_b44d98d499_0
                    if value_270 is None:
                        raise PortableFault(1, None)
                    value_271 = value_270._value if not value_270._state else value_270.get()
                    value_269 = value_271
                except PortableFault as value_272:
                    value_268 = value_272
                    value_269 = None
                value_273 = local_t2p_l2011_a12269e2a2_51
                if value_268 is not None:
                    raise value_268
                value_269._cell(7).value = value_273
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
        value_274 = local_t2p_l2010_212b194a15_43
        value_275 = value_274 == 1.0
        if value_275:
            value_276 = local_t2p_l2004_c38ca3cb0f_10
            value_277 = value_276 > 0.0
            if value_277:
                value_278 = local_t2p_l2006_4eeafad773_17
                value_279 = local_t2p_l2008_5f870fe065_20
                value_280 = local_t2p_l2003_7af383778a_8
                value_281 = local_t2p_l2007_8fcd3faea7_19
                value_282 = local_t2p_l2004_c38ca3cb0f_10
                value_283 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, value_278, value_279, value_280, value_281, value_282, True)
            else:
                pass
        else:
            value_284 = local_t2p_l2003_7af383778a_8
            value_285 = local_t2p_l2009_f670b30780_22
            value_286 = local_t2p_l2003_7af383778a_8
            value_287 = local_t2p_l2007_8fcd3faea7_19
            value_288 = local_t2p_l2005_5e6587bdf0_12
            value_289 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, value_284, value_285, value_286, value_287, value_288, True)
            value_290 = None
            try:
                value_292 = local_t2p_l2003_7af383778a_8
                if value_292 is None:
                    raise PortableFault(1, None)
                value_293 = value_292._value if not value_292._state else value_292.get()
                value_291 = value_293
            except PortableFault as value_294:
                value_290 = value_294
                value_291 = None
            value_295 = local_t2p_l2007_8fcd3faea7_19
            value_296 = local_t2p_l2005_5e6587bdf0_12
            value_297 = value_295 + value_296
            value_298 = value_297
            if math.isnan(value_298):
                value_298 = 0
            elif math.isinf(value_298):
                value_298 = ((1 << 64) - 1) if value_298 > 0 else 0
            else:
                value_298 = int(value_298)
            value_299 = int(value_298) & ((1 << 64) - 1)
            value_300 = local_t2p_l2006_4eeafad773_17
            if value_300 is None:
                raise PortableFault(1, None)
            value_301 = value_300._value if not value_300._state else value_300.get()
            value_302 = local_t2p_l2008_5f870fe065_20
            value_303 = value_302
            if math.isnan(value_303):
                value_303 = 0
            elif math.isinf(value_303):
                value_303 = ((1 << 64) - 1) if value_303 > 0 else 0
            else:
                value_303 = int(value_303)
            value_304 = int(value_303) & ((1 << 64) - 1)
            if value_304 < 0 or value_304 >= len(value_301.cells):
                raise PortableFault(1, None)
            value_305 = value_301.cells[value_304]
            value_305 = value_305._value if not value_305._state else value_305.get()
            if value_290 is not None:
                raise value_290
            if value_299 < 0 or value_299 >= len(value_291.cells):
                raise PortableFault(1, None)
            value_291.cells[value_299].value = value_305
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_sortMergeHigh_223555____657239bfb9 = False
def fn_t2p_rt_core_ts_sortMergeHigh_223555____657239bfb9(state, local_t2p_l2015_5f0ad967f0_0, local_t2p_l2016_ca709060e8_1, local_t2p_l2017_f3861869a8_2, local_t2p_l2018_b7ee36701f_3, local_t2p_l2019_15fb981a03_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortMergeHigh_223555____657239bfb9"
    if not _by_value:
        local_t2p_l2015_5f0ad967f0_0 = local_t2p_l2015_5f0ad967f0_0._value if not local_t2p_l2015_5f0ad967f0_0._state else local_t2p_l2015_5f0ad967f0_0.get()
        local_t2p_l2016_ca709060e8_1 = local_t2p_l2016_ca709060e8_1._value if not local_t2p_l2016_ca709060e8_1._state else local_t2p_l2016_ca709060e8_1.get()
        local_t2p_l2017_f3861869a8_2 = local_t2p_l2017_f3861869a8_2._value if not local_t2p_l2017_f3861869a8_2._state else local_t2p_l2017_f3861869a8_2.get()
        local_t2p_l2018_b7ee36701f_3 = local_t2p_l2018_b7ee36701f_3._value if not local_t2p_l2018_b7ee36701f_3._state else local_t2p_l2018_b7ee36701f_3.get()
        local_t2p_l2019_15fb981a03_4 = local_t2p_l2019_15fb981a03_4._value if not local_t2p_l2019_15fb981a03_4._state else local_t2p_l2019_15fb981a03_4.get()
    global _linked_fn_t2p_rt_core_ts_sortMergeHigh_223555____657239bfb9, unit_4d89f1d7a209, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_sortMergeHigh_223555____657239bfb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_sortMergeHigh_223555____657239bfb9 = True
    try:
        value_6 = local_t2p_l2015_5f0ad967f0_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        local_t2p_l2020_a4e788f130_8 = value_8
        value_10 = local_t2p_l2017_f3861869a8_2
        local_t2p_l2021_6c11494aa6_10 = value_10
        value_12 = local_t2p_l2019_15fb981a03_4
        local_t2p_l2022_abd7266ad3_12 = value_12
        value_14 = local_t2p_l2020_a4e788f130_8
        value_15 = local_t2p_l2018_b7ee36701f_3
        value_16 = local_t2p_l2022_abd7266ad3_12
        value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_sortSlice_217714____e81eb4a01d(state, value_14, value_15, value_16, True)
        local_t2p_l2023_216a383f8e_17 = value_17
        value_19 = local_t2p_l2018_b7ee36701f_3
        value_20 = local_t2p_l2022_abd7266ad3_12
        value_21 = value_19 + value_20
        value_22 = value_21 - 1.0
        local_t2p_l2024_1b5c157ef9_22 = value_22
        value_24 = local_t2p_l2022_abd7266ad3_12
        value_25 = value_24 - 1.0
        local_t2p_l2025_8c86e5e9eb_25 = value_25
        value_27 = local_t2p_l2016_ca709060e8_1
        value_28 = local_t2p_l2021_6c11494aa6_10
        value_29 = value_27 + value_28
        value_30 = value_29 - 1.0
        local_t2p_l2026_c3ce8ca4e1_30 = value_30
        value_32 = None
        try:
            value_34 = local_t2p_l2020_a4e788f130_8
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_33 = value_35
        except PortableFault as value_36:
            value_32 = value_36
            value_33 = None
        value_37 = local_t2p_l2024_1b5c157ef9_22
        value_38 = value_37
        if math.isnan(value_38):
            value_38 = 0
        elif math.isinf(value_38):
            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
        else:
            value_38 = int(value_38)
        value_39 = int(value_38) & ((1 << 64) - 1)
        value_40 = local_t2p_l2020_a4e788f130_8
        if value_40 is None:
            raise PortableFault(1, None)
        value_41 = value_40._value if not value_40._state else value_40.get()
        value_42 = local_t2p_l2026_c3ce8ca4e1_30
        value_43 = value_42
        if math.isnan(value_43):
            value_43 = 0
        elif math.isinf(value_43):
            value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
        else:
            value_43 = int(value_43)
        value_44 = int(value_43) & ((1 << 64) - 1)
        if value_44 < 0 or value_44 >= len(value_41.cells):
            raise PortableFault(1, None)
        value_45 = value_41.cells[value_44]
        value_45 = value_45._value if not value_45._state else value_45.get()
        if value_32 is not None:
            raise value_32
        if value_39 < 0 or value_39 >= len(value_33.cells):
            raise PortableFault(1, None)
        value_33.cells[value_39].value = value_45
        value_46 = local_t2p_l2024_1b5c157ef9_22
        value_47 = value_46 - 1.0
        local_t2p_l2024_1b5c157ef9_22 = value_47
        value_48 = local_t2p_l2026_c3ce8ca4e1_30
        value_49 = value_48 - 1.0
        local_t2p_l2026_c3ce8ca4e1_30 = value_49
        value_50 = local_t2p_l2021_6c11494aa6_10
        value_51 = value_50 - 1.0
        local_t2p_l2021_6c11494aa6_10 = value_51
        local_t2p_l2027_7b6740b37e_51 = 0.0
        value_53 = local_t2p_l2021_6c11494aa6_10
        value_54 = value_53 == 0.0
        if value_54:
            local_t2p_l2027_7b6740b37e_51 = 1.0
        else:
            value_55 = local_t2p_l2022_abd7266ad3_12
            value_56 = value_55 == 1.0
            if value_56:
                local_t2p_l2027_7b6740b37e_51 = 2.0
            else:
                pass
        value_57 = local_t2p_l2015_5f0ad967f0_0
        if value_57 is None:
            raise PortableFault(1, None)
        value_58 = value_57._value if not value_57._state else value_57.get()
        value_59 = (value_58._fields[7].get() if value_58._addressed & (1 << 7) else value_58._fields[7])
        local_t2p_l2028_c3e23506d4_59 = value_59
        while True:
            value_61 = local_t2p_l2027_7b6740b37e_51
            value_62 = value_61 == 0.0
            value_63 = value_62
            if not value_63:
                break
            try:
                local_t2p_l2029_00806345f5_63 = 0.0
                local_t2p_l2030_58e210c312_64 = 0.0
                while True:
                    value_66 = local_t2p_l2027_7b6740b37e_51
                    value_67 = value_66 == 0.0
                    value_68 = value_67
                    if not value_68:
                        break
                    try:
                        value_69 = local_t2p_l2015_5f0ad967f0_0
                        value_70 = local_t2p_l2023_216a383f8e_17
                        if value_70 is None:
                            raise PortableFault(1, None)
                        value_71 = value_70._value if not value_70._state else value_70.get()
                        value_72 = local_t2p_l2025_8c86e5e9eb_25
                        value_73 = value_72
                        if math.isnan(value_73):
                            value_73 = 0
                        elif math.isinf(value_73):
                            value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                        else:
                            value_73 = int(value_73)
                        value_74 = int(value_73) & ((1 << 64) - 1)
                        if value_74 < 0 or value_74 >= len(value_71.cells):
                            raise PortableFault(1, None)
                        value_75 = value_71.cells[value_74]
                        value_75 = value_75._value if not value_75._state else value_75.get()
                        value_76 = local_t2p_l2020_a4e788f130_8
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76._value if not value_76._state else value_76.get()
                        value_78 = local_t2p_l2026_c3ce8ca4e1_30
                        value_79 = value_78
                        if math.isnan(value_79):
                            value_79 = 0
                        elif math.isinf(value_79):
                            value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                        else:
                            value_79 = int(value_79)
                        value_80 = int(value_79) & ((1 << 64) - 1)
                        if value_80 < 0 or value_80 >= len(value_77.cells):
                            raise PortableFault(1, None)
                        value_81 = value_77.cells[value_80]
                        value_81 = value_81._value if not value_81._state else value_81.get()
                        value_82 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_69, value_75, value_81, True)
                        value_83 = value_82 < 0.0
                        if value_83:
                            value_84 = None
                            try:
                                value_86 = local_t2p_l2020_a4e788f130_8
                                if value_86 is None:
                                    raise PortableFault(1, None)
                                value_87 = value_86._value if not value_86._state else value_86.get()
                                value_85 = value_87
                            except PortableFault as value_88:
                                value_84 = value_88
                                value_85 = None
                            value_89 = local_t2p_l2024_1b5c157ef9_22
                            value_90 = value_89
                            if math.isnan(value_90):
                                value_90 = 0
                            elif math.isinf(value_90):
                                value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                            else:
                                value_90 = int(value_90)
                            value_91 = int(value_90) & ((1 << 64) - 1)
                            value_92 = local_t2p_l2020_a4e788f130_8
                            if value_92 is None:
                                raise PortableFault(1, None)
                            value_93 = value_92._value if not value_92._state else value_92.get()
                            value_94 = local_t2p_l2026_c3ce8ca4e1_30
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
                            if value_84 is not None:
                                raise value_84
                            if value_91 < 0 or value_91 >= len(value_85.cells):
                                raise PortableFault(1, None)
                            value_85.cells[value_91].value = value_97
                            value_98 = local_t2p_l2024_1b5c157ef9_22
                            value_99 = value_98 - 1.0
                            local_t2p_l2024_1b5c157ef9_22 = value_99
                            value_100 = local_t2p_l2026_c3ce8ca4e1_30
                            value_101 = value_100 - 1.0
                            local_t2p_l2026_c3ce8ca4e1_30 = value_101
                            value_102 = local_t2p_l2029_00806345f5_63
                            value_103 = value_102 + 1.0
                            local_t2p_l2029_00806345f5_63 = value_103
                            value_104 = local_t2p_l2021_6c11494aa6_10
                            value_105 = value_104 - 1.0
                            local_t2p_l2021_6c11494aa6_10 = value_105
                            local_t2p_l2030_58e210c312_64 = 0.0
                            value_106 = local_t2p_l2021_6c11494aa6_10
                            value_107 = value_106 == 0.0
                            if value_107:
                                local_t2p_l2027_7b6740b37e_51 = 1.0
                            else:
                                value_108 = local_t2p_l2029_00806345f5_63
                                value_109 = local_t2p_l2028_c3e23506d4_59
                                value_110 = value_108 >= value_109
                                if value_110:
                                    raise _Break()
                                else:
                                    pass
                        else:
                            value_111 = None
                            try:
                                value_113 = local_t2p_l2020_a4e788f130_8
                                if value_113 is None:
                                    raise PortableFault(1, None)
                                value_114 = value_113._value if not value_113._state else value_113.get()
                                value_112 = value_114
                            except PortableFault as value_115:
                                value_111 = value_115
                                value_112 = None
                            value_116 = local_t2p_l2024_1b5c157ef9_22
                            value_117 = value_116
                            if math.isnan(value_117):
                                value_117 = 0
                            elif math.isinf(value_117):
                                value_117 = ((1 << 64) - 1) if value_117 > 0 else 0
                            else:
                                value_117 = int(value_117)
                            value_118 = int(value_117) & ((1 << 64) - 1)
                            value_119 = local_t2p_l2023_216a383f8e_17
                            if value_119 is None:
                                raise PortableFault(1, None)
                            value_120 = value_119._value if not value_119._state else value_119.get()
                            value_121 = local_t2p_l2025_8c86e5e9eb_25
                            value_122 = value_121
                            if math.isnan(value_122):
                                value_122 = 0
                            elif math.isinf(value_122):
                                value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                            else:
                                value_122 = int(value_122)
                            value_123 = int(value_122) & ((1 << 64) - 1)
                            if value_123 < 0 or value_123 >= len(value_120.cells):
                                raise PortableFault(1, None)
                            value_124 = value_120.cells[value_123]
                            value_124 = value_124._value if not value_124._state else value_124.get()
                            if value_111 is not None:
                                raise value_111
                            if value_118 < 0 or value_118 >= len(value_112.cells):
                                raise PortableFault(1, None)
                            value_112.cells[value_118].value = value_124
                            value_125 = local_t2p_l2024_1b5c157ef9_22
                            value_126 = value_125 - 1.0
                            local_t2p_l2024_1b5c157ef9_22 = value_126
                            value_127 = local_t2p_l2025_8c86e5e9eb_25
                            value_128 = value_127 - 1.0
                            local_t2p_l2025_8c86e5e9eb_25 = value_128
                            value_129 = local_t2p_l2030_58e210c312_64
                            value_130 = value_129 + 1.0
                            local_t2p_l2030_58e210c312_64 = value_130
                            value_131 = local_t2p_l2022_abd7266ad3_12
                            value_132 = value_131 - 1.0
                            local_t2p_l2022_abd7266ad3_12 = value_132
                            local_t2p_l2029_00806345f5_63 = 0.0
                            value_133 = local_t2p_l2022_abd7266ad3_12
                            value_134 = value_133 == 1.0
                            if value_134:
                                local_t2p_l2027_7b6740b37e_51 = 2.0
                            else:
                                value_135 = local_t2p_l2030_58e210c312_64
                                value_136 = local_t2p_l2028_c3e23506d4_59
                                value_137 = value_135 >= value_136
                                if value_137:
                                    raise _Break()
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
                value_138 = local_t2p_l2027_7b6740b37e_51
                value_139 = value_138 != 0.0
                if value_139:
                    raise _Break()
                else:
                    pass
                value_140 = local_t2p_l2028_c3e23506d4_59
                value_141 = value_140 + 1.0
                local_t2p_l2028_c3e23506d4_59 = value_141
                local_t2p_l2031_33834f0902_141 = True
                while True:
                    value_143 = local_t2p_l2027_7b6740b37e_51
                    value_144 = value_143 == 0.0
                    value_145 = value_144
                    if value_144:
                        value_146 = local_t2p_l2031_33834f0902_141
                        value_147 = value_146
                        if not value_146:
                            value_148 = local_t2p_l2029_00806345f5_63
                            value_149 = state.global_t2p_rt_core_ts_sortMinGallop_215422____6b4c42a015
                            value_149 = value_149._value if not value_149._state else value_149.get()
                            value_150 = value_148 >= value_149
                            value_147 = value_150
                        value_151 = value_147
                        if not value_147:
                            value_152 = local_t2p_l2030_58e210c312_64
                            value_153 = state.global_t2p_rt_core_ts_sortMinGallop_215422____6b4c42a015
                            value_153 = value_153._value if not value_153._state else value_153.get()
                            value_154 = value_152 >= value_153
                            value_151 = value_154
                        value_145 = value_151
                    value_155 = value_145
                    if not value_155:
                        break
                    try:
                        local_t2p_l2031_33834f0902_141 = False
                        value_156 = local_t2p_l2028_c3e23506d4_59
                        value_157 = value_156 - 1.0
                        local_t2p_l2028_c3e23506d4_59 = value_157
                        value_158 = local_t2p_l2028_c3e23506d4_59
                        value_159 = value_158 < 1.0
                        if value_159:
                            local_t2p_l2028_c3e23506d4_59 = 1.0
                        else:
                            pass
                        value_160 = None
                        try:
                            value_162 = local_t2p_l2015_5f0ad967f0_0
                            if value_162 is None:
                                raise PortableFault(1, None)
                            value_163 = value_162._value if not value_162._state else value_162.get()
                            value_161 = value_163
                        except PortableFault as value_164:
                            value_160 = value_164
                            value_161 = None
                        value_165 = local_t2p_l2028_c3e23506d4_59
                        if value_160 is not None:
                            raise value_160
                        value_161._cell(7).value = value_165
                        value_166 = local_t2p_l2021_6c11494aa6_10
                        value_167 = local_t2p_l2015_5f0ad967f0_0
                        value_168 = local_t2p_l2020_a4e788f130_8
                        value_169 = local_t2p_l2023_216a383f8e_17
                        if value_169 is None:
                            raise PortableFault(1, None)
                        value_170 = value_169._value if not value_169._state else value_169.get()
                        value_171 = local_t2p_l2025_8c86e5e9eb_25
                        value_172 = value_171
                        if math.isnan(value_172):
                            value_172 = 0
                        elif math.isinf(value_172):
                            value_172 = ((1 << 64) - 1) if value_172 > 0 else 0
                        else:
                            value_172 = int(value_172)
                        value_173 = int(value_172) & ((1 << 64) - 1)
                        if value_173 < 0 or value_173 >= len(value_170.cells):
                            raise PortableFault(1, None)
                        value_174 = value_170.cells[value_173]
                        value_174 = value_174._value if not value_174._state else value_174.get()
                        value_175 = local_t2p_l2016_ca709060e8_1
                        value_176 = local_t2p_l2021_6c11494aa6_10
                        value_177 = local_t2p_l2021_6c11494aa6_10
                        value_178 = value_177 - 1.0
                        value_179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3(state, value_167, value_168, value_174, value_175, value_176, value_178, True)
                        value_180 = value_166 - value_179
                        local_t2p_l2029_00806345f5_63 = value_180
                        value_181 = local_t2p_l2029_00806345f5_63
                        value_182 = value_181 > 0.0
                        if value_182:
                            value_183 = local_t2p_l2024_1b5c157ef9_22
                            value_184 = local_t2p_l2029_00806345f5_63
                            value_185 = value_183 - value_184
                            local_t2p_l2024_1b5c157ef9_22 = value_185
                            value_186 = local_t2p_l2026_c3ce8ca4e1_30
                            value_187 = local_t2p_l2029_00806345f5_63
                            value_188 = value_186 - value_187
                            local_t2p_l2026_c3ce8ca4e1_30 = value_188
                            value_189 = local_t2p_l2020_a4e788f130_8
                            value_190 = local_t2p_l2026_c3ce8ca4e1_30
                            value_191 = value_190 + 1.0
                            value_192 = local_t2p_l2020_a4e788f130_8
                            value_193 = local_t2p_l2024_1b5c157ef9_22
                            value_194 = value_193 + 1.0
                            value_195 = local_t2p_l2029_00806345f5_63
                            value_196 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, value_189, value_191, value_192, value_194, value_195, True)
                            value_197 = local_t2p_l2021_6c11494aa6_10
                            value_198 = local_t2p_l2029_00806345f5_63
                            value_199 = value_197 - value_198
                            local_t2p_l2021_6c11494aa6_10 = value_199
                            value_200 = local_t2p_l2021_6c11494aa6_10
                            value_201 = value_200 == 0.0
                            if value_201:
                                local_t2p_l2027_7b6740b37e_51 = 1.0
                                raise _Break()
                            else:
                                pass
                        else:
                            pass
                        value_202 = None
                        try:
                            value_204 = local_t2p_l2020_a4e788f130_8
                            if value_204 is None:
                                raise PortableFault(1, None)
                            value_205 = value_204._value if not value_204._state else value_204.get()
                            value_203 = value_205
                        except PortableFault as value_206:
                            value_202 = value_206
                            value_203 = None
                        value_207 = local_t2p_l2024_1b5c157ef9_22
                        value_208 = value_207
                        if math.isnan(value_208):
                            value_208 = 0
                        elif math.isinf(value_208):
                            value_208 = ((1 << 64) - 1) if value_208 > 0 else 0
                        else:
                            value_208 = int(value_208)
                        value_209 = int(value_208) & ((1 << 64) - 1)
                        value_210 = local_t2p_l2023_216a383f8e_17
                        if value_210 is None:
                            raise PortableFault(1, None)
                        value_211 = value_210._value if not value_210._state else value_210.get()
                        value_212 = local_t2p_l2025_8c86e5e9eb_25
                        value_213 = value_212
                        if math.isnan(value_213):
                            value_213 = 0
                        elif math.isinf(value_213):
                            value_213 = ((1 << 64) - 1) if value_213 > 0 else 0
                        else:
                            value_213 = int(value_213)
                        value_214 = int(value_213) & ((1 << 64) - 1)
                        if value_214 < 0 or value_214 >= len(value_211.cells):
                            raise PortableFault(1, None)
                        value_215 = value_211.cells[value_214]
                        value_215 = value_215._value if not value_215._state else value_215.get()
                        if value_202 is not None:
                            raise value_202
                        if value_209 < 0 or value_209 >= len(value_203.cells):
                            raise PortableFault(1, None)
                        value_203.cells[value_209].value = value_215
                        value_216 = local_t2p_l2024_1b5c157ef9_22
                        value_217 = value_216 - 1.0
                        local_t2p_l2024_1b5c157ef9_22 = value_217
                        value_218 = local_t2p_l2025_8c86e5e9eb_25
                        value_219 = value_218 - 1.0
                        local_t2p_l2025_8c86e5e9eb_25 = value_219
                        value_220 = local_t2p_l2022_abd7266ad3_12
                        value_221 = value_220 - 1.0
                        local_t2p_l2022_abd7266ad3_12 = value_221
                        value_222 = local_t2p_l2022_abd7266ad3_12
                        value_223 = value_222 == 1.0
                        if value_223:
                            local_t2p_l2027_7b6740b37e_51 = 2.0
                            raise _Break()
                        else:
                            pass
                        value_224 = local_t2p_l2022_abd7266ad3_12
                        value_225 = local_t2p_l2015_5f0ad967f0_0
                        value_226 = local_t2p_l2023_216a383f8e_17
                        value_227 = local_t2p_l2020_a4e788f130_8
                        if value_227 is None:
                            raise PortableFault(1, None)
                        value_228 = value_227._value if not value_227._state else value_227.get()
                        value_229 = local_t2p_l2026_c3ce8ca4e1_30
                        value_230 = value_229
                        if math.isnan(value_230):
                            value_230 = 0
                        elif math.isinf(value_230):
                            value_230 = ((1 << 64) - 1) if value_230 > 0 else 0
                        else:
                            value_230 = int(value_230)
                        value_231 = int(value_230) & ((1 << 64) - 1)
                        if value_231 < 0 or value_231 >= len(value_228.cells):
                            raise PortableFault(1, None)
                        value_232 = value_228.cells[value_231]
                        value_232 = value_232._value if not value_232._state else value_232.get()
                        value_233 = local_t2p_l2022_abd7266ad3_12
                        value_234 = local_t2p_l2022_abd7266ad3_12
                        value_235 = value_234 - 1.0
                        value_236 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_sortGallopLeft_218271____1cdcd36d04(state, value_225, value_226, value_232, 0.0, value_233, value_235, True)
                        value_237 = value_224 - value_236
                        local_t2p_l2030_58e210c312_64 = value_237
                        value_238 = local_t2p_l2030_58e210c312_64
                        value_239 = value_238 > 0.0
                        if value_239:
                            value_240 = local_t2p_l2024_1b5c157ef9_22
                            value_241 = local_t2p_l2030_58e210c312_64
                            value_242 = value_240 - value_241
                            local_t2p_l2024_1b5c157ef9_22 = value_242
                            value_243 = local_t2p_l2025_8c86e5e9eb_25
                            value_244 = local_t2p_l2030_58e210c312_64
                            value_245 = value_243 - value_244
                            local_t2p_l2025_8c86e5e9eb_25 = value_245
                            value_246 = local_t2p_l2023_216a383f8e_17
                            value_247 = local_t2p_l2025_8c86e5e9eb_25
                            value_248 = value_247 + 1.0
                            value_249 = local_t2p_l2020_a4e788f130_8
                            value_250 = local_t2p_l2024_1b5c157ef9_22
                            value_251 = value_250 + 1.0
                            value_252 = local_t2p_l2030_58e210c312_64
                            value_253 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, value_246, value_248, value_249, value_251, value_252, True)
                            value_254 = local_t2p_l2022_abd7266ad3_12
                            value_255 = local_t2p_l2030_58e210c312_64
                            value_256 = value_254 - value_255
                            local_t2p_l2022_abd7266ad3_12 = value_256
                            value_257 = local_t2p_l2022_abd7266ad3_12
                            value_258 = value_257 == 1.0
                            if value_258:
                                local_t2p_l2027_7b6740b37e_51 = 2.0
                                raise _Break()
                            else:
                                pass
                            value_259 = local_t2p_l2022_abd7266ad3_12
                            value_260 = value_259 == 0.0
                            if value_260:
                                local_t2p_l2027_7b6740b37e_51 = 1.0
                                raise _Break()
                            else:
                                pass
                        else:
                            pass
                        value_261 = None
                        try:
                            value_263 = local_t2p_l2020_a4e788f130_8
                            if value_263 is None:
                                raise PortableFault(1, None)
                            value_264 = value_263._value if not value_263._state else value_263.get()
                            value_262 = value_264
                        except PortableFault as value_265:
                            value_261 = value_265
                            value_262 = None
                        value_266 = local_t2p_l2024_1b5c157ef9_22
                        value_267 = value_266
                        if math.isnan(value_267):
                            value_267 = 0
                        elif math.isinf(value_267):
                            value_267 = ((1 << 64) - 1) if value_267 > 0 else 0
                        else:
                            value_267 = int(value_267)
                        value_268 = int(value_267) & ((1 << 64) - 1)
                        value_269 = local_t2p_l2020_a4e788f130_8
                        if value_269 is None:
                            raise PortableFault(1, None)
                        value_270 = value_269._value if not value_269._state else value_269.get()
                        value_271 = local_t2p_l2026_c3ce8ca4e1_30
                        value_272 = value_271
                        if math.isnan(value_272):
                            value_272 = 0
                        elif math.isinf(value_272):
                            value_272 = ((1 << 64) - 1) if value_272 > 0 else 0
                        else:
                            value_272 = int(value_272)
                        value_273 = int(value_272) & ((1 << 64) - 1)
                        if value_273 < 0 or value_273 >= len(value_270.cells):
                            raise PortableFault(1, None)
                        value_274 = value_270.cells[value_273]
                        value_274 = value_274._value if not value_274._state else value_274.get()
                        if value_261 is not None:
                            raise value_261
                        if value_268 < 0 or value_268 >= len(value_262.cells):
                            raise PortableFault(1, None)
                        value_262.cells[value_268].value = value_274
                        value_275 = local_t2p_l2024_1b5c157ef9_22
                        value_276 = value_275 - 1.0
                        local_t2p_l2024_1b5c157ef9_22 = value_276
                        value_277 = local_t2p_l2026_c3ce8ca4e1_30
                        value_278 = value_277 - 1.0
                        local_t2p_l2026_c3ce8ca4e1_30 = value_278
                        value_279 = local_t2p_l2021_6c11494aa6_10
                        value_280 = value_279 - 1.0
                        local_t2p_l2021_6c11494aa6_10 = value_280
                        value_281 = local_t2p_l2021_6c11494aa6_10
                        value_282 = value_281 == 0.0
                        if value_282:
                            local_t2p_l2027_7b6740b37e_51 = 1.0
                            raise _Break()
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
                value_283 = local_t2p_l2027_7b6740b37e_51
                value_284 = value_283 != 0.0
                if value_284:
                    raise _Break()
                else:
                    pass
                value_285 = local_t2p_l2028_c3e23506d4_59
                value_286 = value_285 + 1.0
                local_t2p_l2028_c3e23506d4_59 = value_286
                value_287 = None
                try:
                    value_289 = local_t2p_l2015_5f0ad967f0_0
                    if value_289 is None:
                        raise PortableFault(1, None)
                    value_290 = value_289._value if not value_289._state else value_289.get()
                    value_288 = value_290
                except PortableFault as value_291:
                    value_287 = value_291
                    value_288 = None
                value_292 = local_t2p_l2028_c3e23506d4_59
                if value_287 is not None:
                    raise value_287
                value_288._cell(7).value = value_292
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
        value_293 = local_t2p_l2027_7b6740b37e_51
        value_294 = value_293 == 1.0
        if value_294:
            value_295 = local_t2p_l2022_abd7266ad3_12
            value_296 = value_295 > 0.0
            if value_296:
                value_297 = local_t2p_l2023_216a383f8e_17
                value_298 = local_t2p_l2020_a4e788f130_8
                value_299 = local_t2p_l2024_1b5c157ef9_22
                value_300 = local_t2p_l2022_abd7266ad3_12
                value_301 = value_300 - 1.0
                value_302 = value_299 - value_301
                value_303 = local_t2p_l2022_abd7266ad3_12
                value_304 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, value_297, 0.0, value_298, value_302, value_303, True)
            else:
                pass
        else:
            value_305 = local_t2p_l2024_1b5c157ef9_22
            value_306 = local_t2p_l2021_6c11494aa6_10
            value_307 = value_305 - value_306
            local_t2p_l2024_1b5c157ef9_22 = value_307
            value_308 = local_t2p_l2026_c3ce8ca4e1_30
            value_309 = local_t2p_l2021_6c11494aa6_10
            value_310 = value_308 - value_309
            local_t2p_l2026_c3ce8ca4e1_30 = value_310
            value_311 = local_t2p_l2020_a4e788f130_8
            value_312 = local_t2p_l2026_c3ce8ca4e1_30
            value_313 = value_312 + 1.0
            value_314 = local_t2p_l2020_a4e788f130_8
            value_315 = local_t2p_l2024_1b5c157ef9_22
            value_316 = value_315 + 1.0
            value_317 = local_t2p_l2021_6c11494aa6_10
            value_318 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, value_311, value_313, value_314, value_316, value_317, True)
            value_319 = None
            try:
                value_321 = local_t2p_l2020_a4e788f130_8
                if value_321 is None:
                    raise PortableFault(1, None)
                value_322 = value_321._value if not value_321._state else value_321.get()
                value_320 = value_322
            except PortableFault as value_323:
                value_319 = value_323
                value_320 = None
            value_324 = local_t2p_l2024_1b5c157ef9_22
            value_325 = value_324
            if math.isnan(value_325):
                value_325 = 0
            elif math.isinf(value_325):
                value_325 = ((1 << 64) - 1) if value_325 > 0 else 0
            else:
                value_325 = int(value_325)
            value_326 = int(value_325) & ((1 << 64) - 1)
            value_327 = local_t2p_l2023_216a383f8e_17
            if value_327 is None:
                raise PortableFault(1, None)
            value_328 = value_327._value if not value_327._state else value_327.get()
            value_329 = local_t2p_l2025_8c86e5e9eb_25
            value_330 = value_329
            if math.isnan(value_330):
                value_330 = 0
            elif math.isinf(value_330):
                value_330 = ((1 << 64) - 1) if value_330 > 0 else 0
            else:
                value_330 = int(value_330)
            value_331 = int(value_330) & ((1 << 64) - 1)
            if value_331 < 0 or value_331 >= len(value_328.cells):
                raise PortableFault(1, None)
            value_332 = value_328.cells[value_331]
            value_332 = value_332._value if not value_332._state else value_332.get()
            if value_319 is not None:
                raise value_319
            if value_326 < 0 or value_326 >= len(value_320.cells):
                raise PortableFault(1, None)
            value_320.cells[value_326].value = value_332
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_sortWork_228014____a0c8607360 = False
def fn_t2p_rt_core_ts_sortWork_228014____a0c8607360(state, local_t2p_l2051_e7ca4a2013_0, local_t2p_l2052_3fc2f58468_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortWork_228014____a0c8607360"
    if not _by_value:
        local_t2p_l2051_e7ca4a2013_0 = local_t2p_l2051_e7ca4a2013_0._value if not local_t2p_l2051_e7ca4a2013_0._state else local_t2p_l2051_e7ca4a2013_0.get()
        local_t2p_l2052_3fc2f58468_1 = local_t2p_l2052_3fc2f58468_1._value if not local_t2p_l2052_3fc2f58468_1._state else local_t2p_l2052_3fc2f58468_1.get()
    global _linked_fn_t2p_rt_core_ts_sortWork_228014____a0c8607360, unit_51fda80c043a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_sortWork_228014____a0c8607360:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_sortWork_228014____a0c8607360 = True
    try:
        value_3 = local_t2p_l2051_e7ca4a2013_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        local_t2p_l2053_417bc2a860_7 = value_7
        value_9 = local_t2p_l2053_417bc2a860_7
        value_10 = value_9 < 2.0
        if value_10:
            return None
        else:
            pass
        value_11 = local_t2p_l2051_e7ca4a2013_0
        value_12 = local_t2p_l2052_3fc2f58468_1
        value_13 = local_t2p_l2053_417bc2a860_7
        value_14 = _Vector([], 0)
        local_t2p_l2054_6957ba8b43_14 = _Cell(value_14)
        value_16 = local_t2p_l2054_6957ba8b43_14
        value_17 = value_16
        value_18 = _Vector([], 0)
        local_t2p_l2055_903339b70d_18 = _Cell(value_18)
        value_20 = local_t2p_l2055_903339b70d_18
        value_21 = value_20
        value_22 = _Vector([], 0)
        local_t2p_l2056_5152425bb9_22 = _Cell(value_22)
        value_24 = local_t2p_l2056_5152425bb9_22
        value_25 = value_24
        value_26 = state.global_t2p_rt_core_ts_sortMinGallop_215422____6b4c42a015
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SortState_215174____0a05f87d1b(value_11, value_12, value_13, value_17, value_21, value_25, 0.0, value_26)
        local_t2p_l2057_144e9cf091_27 = _Cell(value_27)
        value_29 = local_t2p_l2057_144e9cf091_27
        value_30 = value_29
        local_t2p_l2058_19d22b17ee_30 = value_30
        value_32 = local_t2p_l2053_417bc2a860_7
        value_33 = value_32 <= 15.0
        if value_33:
            value_34 = local_t2p_l2058_19d22b17ee_30
            value_35 = local_t2p_l2053_417bc2a860_7
            value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_sortBinaryInsertion_21628_92398528d5(state, value_34, 0.0, 0.0, value_35, True)
            return None
        else:
            pass
        local_t2p_l2059_8a28fed5bd_36 = 1.0
        while True:
            value_38 = local_t2p_l2053_417bc2a860_7
            value_39 = local_t2p_l2059_8a28fed5bd_36
            if value_39 == 0.0:
                value_40 = float('nan') if value_38 == 0.0 or math.isnan(value_38) else math.copysign(float('inf'), value_38 * math.copysign(1.0, value_39))
            else:
                value_40 = value_38 / value_39
            value_41 = fn_t2p_rt_core_ts_floorNumber_378495____427df9161a(state, value_40, True)
            value_42 = value_41 >= 64.0
            value_43 = value_42
            if not value_43:
                break
            try:
                value_44 = local_t2p_l2059_8a28fed5bd_36
                value_45 = value_44 * 2.0
                local_t2p_l2059_8a28fed5bd_36 = value_45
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
        local_t2p_l2060_27627d0809_45 = 0.0
        local_t2p_l2061_8bd6a5e5f5_46 = 0.0
        value_48 = local_t2p_l2053_417bc2a860_7
        local_t2p_l2062_97c7cb64ef_48 = value_48
        while True:
            value_50 = local_t2p_l2062_97c7cb64ef_48
            value_51 = value_50 != 0.0
            value_52 = value_51
            if not value_52:
                break
            try:
                value_53 = local_t2p_l2058_19d22b17ee_30
                value_54 = local_t2p_l2061_8bd6a5e5f5_46
                value_55 = local_t2p_l2061_8bd6a5e5f5_46
                value_56 = local_t2p_l2062_97c7cb64ef_48
                value_57 = value_55 + value_56
                value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_sortCountAndMakeRun_21689_acced40dc3(state, value_53, value_54, value_57, True)
                local_t2p_l2063_eb7db15486_58 = value_58
                value_60 = local_t2p_l2060_27627d0809_45
                value_61 = local_t2p_l2053_417bc2a860_7
                value_62 = value_60 + value_61
                local_t2p_l2060_27627d0809_45 = value_62
                value_63 = local_t2p_l2060_27627d0809_45
                value_64 = local_t2p_l2059_8a28fed5bd_36
                if value_64 == 0.0:
                    value_65 = float('nan') if value_63 == 0.0 or math.isnan(value_63) else math.copysign(float('inf'), value_63 * math.copysign(1.0, value_64))
                else:
                    value_65 = value_63 / value_64
                value_66 = fn_t2p_rt_core_ts_floorNumber_378495____427df9161a(state, value_65, True)
                local_t2p_l2064_4787004fb5_66 = value_66
                value_68 = local_t2p_l2060_27627d0809_45
                value_69 = local_t2p_l2064_4787004fb5_66
                value_70 = local_t2p_l2059_8a28fed5bd_36
                value_71 = value_69 * value_70
                value_72 = value_68 - value_71
                local_t2p_l2060_27627d0809_45 = value_72
                value_73 = local_t2p_l2063_eb7db15486_58
                value_74 = local_t2p_l2064_4787004fb5_66
                value_75 = value_73 < value_74
                if value_75:
                    value_76 = local_t2p_l2064_4787004fb5_66
                    local_t2p_l2065_f818bd569b_76 = value_76
                    value_78 = local_t2p_l2062_97c7cb64ef_48
                    value_79 = local_t2p_l2065_f818bd569b_76
                    value_80 = value_78 < value_79
                    if value_80:
                        value_81 = local_t2p_l2062_97c7cb64ef_48
                        local_t2p_l2065_f818bd569b_76 = value_81
                    else:
                        pass
                    value_82 = local_t2p_l2058_19d22b17ee_30
                    value_83 = local_t2p_l2061_8bd6a5e5f5_46
                    value_84 = local_t2p_l2061_8bd6a5e5f5_46
                    value_85 = local_t2p_l2063_eb7db15486_58
                    value_86 = value_84 + value_85
                    value_87 = local_t2p_l2061_8bd6a5e5f5_46
                    value_88 = local_t2p_l2065_f818bd569b_76
                    value_89 = value_87 + value_88
                    value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_sortBinaryInsertion_21628_92398528d5(state, value_82, value_83, value_86, value_89, True)
                    value_91 = local_t2p_l2065_f818bd569b_76
                    local_t2p_l2063_eb7db15486_58 = value_91
                else:
                    pass
                value_92 = local_t2p_l2058_19d22b17ee_30
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92._value if not value_92._state else value_92.get()
                value_94 = (value_93._fields[6].get() if value_93._addressed & (1 << 6) else value_93._fields[6])
                value_95 = value_94 > 0.0
                if value_95:
                    value_96 = local_t2p_l2058_19d22b17ee_30
                    if value_96 is None:
                        raise PortableFault(1, None)
                    value_97 = value_96._value if not value_96._state else value_96.get()
                    value_98 = (value_97._fields[6].get() if value_97._addressed & (1 << 6) else value_97._fields[6])
                    value_99 = value_98 - 1.0
                    local_t2p_l2066_d5a66c5a64_99 = value_99
                    value_101 = local_t2p_l2058_19d22b17ee_30
                    value_102 = local_t2p_l2058_19d22b17ee_30
                    if value_102 is None:
                        raise PortableFault(1, None)
                    value_103 = value_102._value if not value_102._state else value_102.get()
                    value_104 = (value_103._fields[3].get() if value_103._addressed & (1 << 3) else value_103._fields[3])
                    if value_104 is None:
                        raise PortableFault(1, None)
                    value_105 = value_104._value if not value_104._state else value_104.get()
                    value_106 = local_t2p_l2066_d5a66c5a64_99
                    value_107 = value_106
                    if math.isnan(value_107):
                        value_107 = 0
                    elif math.isinf(value_107):
                        value_107 = ((1 << 64) - 1) if value_107 > 0 else 0
                    else:
                        value_107 = int(value_107)
                    value_108 = int(value_107) & ((1 << 64) - 1)
                    if value_108 < 0 or value_108 >= len(value_105.cells):
                        raise PortableFault(1, None)
                    value_109 = value_105.cells[value_108]
                    value_109 = value_109._value if not value_109._state else value_109.get()
                    value_110 = local_t2p_l2058_19d22b17ee_30
                    if value_110 is None:
                        raise PortableFault(1, None)
                    value_111 = value_110._value if not value_110._state else value_110.get()
                    value_112 = (value_111._fields[4].get() if value_111._addressed & (1 << 4) else value_111._fields[4])
                    if value_112 is None:
                        raise PortableFault(1, None)
                    value_113 = value_112._value if not value_112._state else value_112.get()
                    value_114 = local_t2p_l2066_d5a66c5a64_99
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
                    value_118 = local_t2p_l2063_eb7db15486_58
                    value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_sortPower_227664____e7c1627241(state, value_101, value_109, value_117, value_118, True)
                    local_t2p_l2067_d8eca857ac_119 = value_119
                    while True:
                        value_121 = local_t2p_l2058_19d22b17ee_30
                        if value_121 is None:
                            raise PortableFault(1, None)
                        value_122 = value_121._value if not value_121._state else value_121.get()
                        value_123 = (value_122._fields[6].get() if value_122._addressed & (1 << 6) else value_122._fields[6])
                        value_124 = value_123 > 1.0
                        value_125 = value_124
                        if value_124:
                            value_126 = local_t2p_l2058_19d22b17ee_30
                            if value_126 is None:
                                raise PortableFault(1, None)
                            value_127 = value_126._value if not value_126._state else value_126.get()
                            value_128 = (value_127._fields[5].get() if value_127._addressed & (1 << 5) else value_127._fields[5])
                            if value_128 is None:
                                raise PortableFault(1, None)
                            value_129 = value_128._value if not value_128._state else value_128.get()
                            value_130 = local_t2p_l2058_19d22b17ee_30
                            if value_130 is None:
                                raise PortableFault(1, None)
                            value_131 = value_130._value if not value_130._state else value_130.get()
                            value_132 = (value_131._fields[6].get() if value_131._addressed & (1 << 6) else value_131._fields[6])
                            value_133 = value_132 - 2.0
                            value_134 = value_133
                            if math.isnan(value_134):
                                value_134 = 0
                            elif math.isinf(value_134):
                                value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                            else:
                                value_134 = int(value_134)
                            value_135 = int(value_134) & ((1 << 64) - 1)
                            if value_135 < 0 or value_135 >= len(value_129.cells):
                                raise PortableFault(1, None)
                            value_136 = value_129.cells[value_135]
                            value_136 = value_136._value if not value_136._state else value_136.get()
                            value_137 = local_t2p_l2067_d8eca857ac_119
                            value_138 = value_136 > value_137
                            value_125 = value_138
                        value_139 = value_125
                        if not value_139:
                            break
                        try:
                            value_140 = local_t2p_l2058_19d22b17ee_30
                            value_141 = local_t2p_l2058_19d22b17ee_30
                            if value_141 is None:
                                raise PortableFault(1, None)
                            value_142 = value_141._value if not value_141._state else value_141.get()
                            value_143 = (value_142._fields[6].get() if value_142._addressed & (1 << 6) else value_142._fields[6])
                            value_144 = value_143 - 2.0
                            value_145 = unit_de618a50001c.fn_t2p_rt_core_ts_sortMergeAt_226319____f6705a94b7(state, value_140, value_144, True)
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
                    value_146 = None
                    try:
                        value_148 = local_t2p_l2058_19d22b17ee_30
                        if value_148 is None:
                            raise PortableFault(1, None)
                        value_149 = value_148._value if not value_148._state else value_148.get()
                        value_150 = (value_149._fields[5].get() if value_149._addressed & (1 << 5) else value_149._fields[5])
                        if value_150 is None:
                            raise PortableFault(1, None)
                        value_151 = value_150._value if not value_150._state else value_150.get()
                        value_147 = value_151
                    except PortableFault as value_152:
                        value_146 = value_152
                        value_147 = None
                    value_153 = local_t2p_l2058_19d22b17ee_30
                    if value_153 is None:
                        raise PortableFault(1, None)
                    value_154 = value_153._value if not value_153._state else value_153.get()
                    value_155 = (value_154._fields[6].get() if value_154._addressed & (1 << 6) else value_154._fields[6])
                    value_156 = value_155 - 1.0
                    value_157 = value_156
                    if math.isnan(value_157):
                        value_157 = 0
                    elif math.isinf(value_157):
                        value_157 = ((1 << 64) - 1) if value_157 > 0 else 0
                    else:
                        value_157 = int(value_157)
                    value_158 = int(value_157) & ((1 << 64) - 1)
                    value_159 = local_t2p_l2067_d8eca857ac_119
                    if value_146 is not None:
                        raise value_146
                    if value_158 < 0 or value_158 >= len(value_147.cells):
                        raise PortableFault(1, None)
                    value_147.cells[value_158].value = value_159
                else:
                    pass
                value_160 = local_t2p_l2058_19d22b17ee_30
                value_161 = local_t2p_l2061_8bd6a5e5f5_46
                value_162 = local_t2p_l2063_eb7db15486_58
                value_163 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_sortPushRun_227285____e2d51e46dd(state, value_160, value_161, value_162, True)
                value_164 = local_t2p_l2061_8bd6a5e5f5_46
                value_165 = local_t2p_l2063_eb7db15486_58
                value_166 = value_164 + value_165
                local_t2p_l2061_8bd6a5e5f5_46 = value_166
                value_167 = local_t2p_l2062_97c7cb64ef_48
                value_168 = local_t2p_l2063_eb7db15486_58
                value_169 = value_167 - value_168
                local_t2p_l2062_97c7cb64ef_48 = value_169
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
            value_170 = local_t2p_l2058_19d22b17ee_30
            if value_170 is None:
                raise PortableFault(1, None)
            value_171 = value_170._value if not value_170._state else value_170.get()
            value_172 = (value_171._fields[6].get() if value_171._addressed & (1 << 6) else value_171._fields[6])
            value_173 = value_172 > 1.0
            value_174 = value_173
            if not value_174:
                break
            try:
                value_175 = local_t2p_l2058_19d22b17ee_30
                if value_175 is None:
                    raise PortableFault(1, None)
                value_176 = value_175._value if not value_175._state else value_175.get()
                value_177 = (value_176._fields[6].get() if value_176._addressed & (1 << 6) else value_176._fields[6])
                value_178 = value_177 - 2.0
                local_t2p_l2068_5377bab668_178 = value_178
                value_180 = local_t2p_l2068_5377bab668_178
                value_181 = value_180 > 0.0
                value_182 = value_181
                if value_181:
                    value_183 = local_t2p_l2058_19d22b17ee_30
                    if value_183 is None:
                        raise PortableFault(1, None)
                    value_184 = value_183._value if not value_183._state else value_183.get()
                    value_185 = (value_184._fields[4].get() if value_184._addressed & (1 << 4) else value_184._fields[4])
                    if value_185 is None:
                        raise PortableFault(1, None)
                    value_186 = value_185._value if not value_185._state else value_185.get()
                    value_187 = local_t2p_l2068_5377bab668_178
                    value_188 = value_187 - 1.0
                    value_189 = value_188
                    if math.isnan(value_189):
                        value_189 = 0
                    elif math.isinf(value_189):
                        value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
                    else:
                        value_189 = int(value_189)
                    value_190 = int(value_189) & ((1 << 64) - 1)
                    if value_190 < 0 or value_190 >= len(value_186.cells):
                        raise PortableFault(1, None)
                    value_191 = value_186.cells[value_190]
                    value_191 = value_191._value if not value_191._state else value_191.get()
                    value_192 = local_t2p_l2058_19d22b17ee_30
                    if value_192 is None:
                        raise PortableFault(1, None)
                    value_193 = value_192._value if not value_192._state else value_192.get()
                    value_194 = (value_193._fields[4].get() if value_193._addressed & (1 << 4) else value_193._fields[4])
                    if value_194 is None:
                        raise PortableFault(1, None)
                    value_195 = value_194._value if not value_194._state else value_194.get()
                    value_196 = local_t2p_l2068_5377bab668_178
                    value_197 = value_196 + 1.0
                    value_198 = value_197
                    if math.isnan(value_198):
                        value_198 = 0
                    elif math.isinf(value_198):
                        value_198 = ((1 << 64) - 1) if value_198 > 0 else 0
                    else:
                        value_198 = int(value_198)
                    value_199 = int(value_198) & ((1 << 64) - 1)
                    if value_199 < 0 or value_199 >= len(value_195.cells):
                        raise PortableFault(1, None)
                    value_200 = value_195.cells[value_199]
                    value_200 = value_200._value if not value_200._state else value_200.get()
                    value_201 = value_191 < value_200
                    value_182 = value_201
                if value_182:
                    value_202 = local_t2p_l2068_5377bab668_178
                    value_203 = value_202 - 1.0
                    local_t2p_l2068_5377bab668_178 = value_203
                else:
                    pass
                value_204 = local_t2p_l2058_19d22b17ee_30
                value_205 = local_t2p_l2068_5377bab668_178
                value_206 = unit_de618a50001c.fn_t2p_rt_core_ts_sortMergeAt_226319____f6705a94b7(state, value_204, value_205, True)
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

_linked_fn_t2p_rt_core_ts_jsProxyGlobal_264741____1bfdf9f2a0 = False
def fn_t2p_rt_core_ts_jsProxyGlobal_264741____1bfdf9f2a0(state):
    "Generated function: fn_t2p_rt_core_ts_jsProxyGlobal_264741____1bfdf9f2a0"
    global _linked_fn_t2p_rt_core_ts_jsProxyGlobal_264741____1bfdf9f2a0, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsProxyGlobal_264741____1bfdf9f2a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsProxyGlobal_264741____1bfdf9f2a0 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_proxyGlobalCache_264680___cceee3ca74
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 != 0
        if value_3:
            value_4 = state.global_t2p_rt_core_ts_proxyGlobalCache_264680___cceee3ca74
            value_4 = value_4._value if not value_4._state else value_4.get()
            return value_4
        else:
            pass
        def value_5():
            def invoke(argument0, argument1):
                return unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_5()
            return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2), (state, ))
        value_6 = value_5()
        def value_7():
            def invoke(argument0, argument1):
                return unit_232313f05355.fn_t2p_rt_core_ts_proxyCreateWithTarget_264_969960b02d(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_7()
            return _Function(unit_232313f05355.fn_t2p_rt_core_ts_proxyCreateWithTarget_264_969960b02d, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_proxyCreateWithTarget_264_969960b02d), (state, ))
        value_8 = value_7()
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_5c1e7ab5f6(state, "Proxy", 2.0, value_6, value_8, True)
        local_t2p_l2419_b020fd77bd_9 = value_9
        value_11 = local_t2p_l2419_b020fd77bd_9
        value_12 = value_11.tag
        value_13 = value_12 == 7
        if value_13:
            value_14 = local_t2p_l2419_b020fd77bd_9
            if value_14.tag != 7:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            def value_16():
                def invoke(argument0, argument1):
                    return unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_16()
                return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a), (state, ))
            value_17 = value_16()
            value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "revocable", 2.0, value_17, True)
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_15, "revocable", value_18, False, True, True, True)
            value_20 = local_t2p_l2419_b020fd77bd_9
            if value_20.tag != 7:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
            value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_21, "Proxy", True)
        else:
            pass
        value_23 = local_t2p_l2419_b020fd77bd_9
        state.global_t2p_rt_core_ts_proxyGlobalCache_264680___cceee3ca74.value = value_23
        value_24 = local_t2p_l2419_b020fd77bd_9
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_install_271002____d5b91c5c66 = False
def fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, local_t2p_l2435_e2d637ac33_0, local_t2p_l2436_95b0ca7cbf_1, local_t2p_l2437_5a2191b9b0_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_install_271002____d5b91c5c66"
    if not _by_value:
        local_t2p_l2435_e2d637ac33_0 = local_t2p_l2435_e2d637ac33_0._value if not local_t2p_l2435_e2d637ac33_0._state else local_t2p_l2435_e2d637ac33_0.get()
        local_t2p_l2436_95b0ca7cbf_1 = local_t2p_l2436_95b0ca7cbf_1._value if not local_t2p_l2436_95b0ca7cbf_1._state else local_t2p_l2436_95b0ca7cbf_1.get()
        local_t2p_l2437_5a2191b9b0_2 = local_t2p_l2437_5a2191b9b0_2._value if not local_t2p_l2437_5a2191b9b0_2._state else local_t2p_l2437_5a2191b9b0_2.get()
    global _linked_fn_t2p_rt_core_ts_install_271002____d5b91c5c66, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_install_271002____d5b91c5c66:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_install_271002____d5b91c5c66 = True
    try:
        value_4 = local_t2p_l2435_e2d637ac33_0
        value_5 = local_t2p_l2436_95b0ca7cbf_1
        value_6 = local_t2p_l2436_95b0ca7cbf_1
        value_7 = local_t2p_l2437_5a2191b9b0_2
        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, value_6, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_4, value_5, value_8, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_271778____40a14a7451 = False
def fn_t2p_rt_core_ts_t2p_top_271778____40a14a7451(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271778____40a14a7451"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271778____40a14a7451, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271778____40a14a7451:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_top_271778____40a14a7451 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = 0.0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_2,))
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "length", value_3, False, False, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272295____e2572fa8ff = False
def fn_t2p_rt_core_ts_t2p_top_272295____e2572fa8ff(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272295____e2572fa8ff"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272295____e2572fa8ff, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272295____e2572fa8ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272295____e2572fa8ff = True
    try:
        value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8(state)
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "constructor", value_2, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272747____c02c70c23e = False
def fn_t2p_rt_core_ts_t2p_top_272747____c02c70c23e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272747____c02c70c23e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272747____c02c70c23e, unit_73e301235121, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272747____c02c70c23e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272747____c02c70c23e = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_73e301235121.fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_73e301235121.fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c), (state, ))
        value_3 = value_2()
        value_4 = fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "unshift", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273472____30277d4e0e = False
def fn_t2p_rt_core_ts_t2p_top_273472____30277d4e0e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273472____30277d4e0e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273472____30277d4e0e, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273472____30277d4e0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273472____30277d4e0e = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1), (state, ))
        value_3 = value_2()
        value_4 = fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "includes", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275265____039f034eba = False
def fn_t2p_rt_core_ts_t2p_top_275265____039f034eba(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275265____039f034eba"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275265____039f034eba, unit_232313f05355, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275265____039f034eba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275265____039f034eba = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_232313f05355.fn_t2p_rt_core_ts_stringReplaceAll_178189___2b294500af(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_232313f05355.fn_t2p_rt_core_ts_stringReplaceAll_178189___2b294500af, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_stringReplaceAll_178189___2b294500af), (state, ))
        value_3 = value_2()
        value_4 = fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "replaceAll", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275322____b484626a16 = False
def fn_t2p_rt_core_ts_t2p_top_275322____b484626a16(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275322____b484626a16"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275322____b484626a16, unit_73e301235121, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275322____b484626a16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275322____b484626a16 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_73e301235121.fn_t2p_rt_core_ts_stringMatch_178797____c10615c959(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_73e301235121.fn_t2p_rt_core_ts_stringMatch_178797____c10615c959, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_stringMatch_178797____c10615c959), (state, ))
        value_3 = value_2()
        value_4 = fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "match", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_276336____6a22954c4d = False
def fn_t2p_rt_core_ts_t2p_top_276336____6a22954c4d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276336____6a22954c4d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276336____6a22954c4d, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276336____6a22954c4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_276336____6a22954c4d = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "constructor", value_2, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_276416____a65b513386 = False
def fn_t2p_rt_core_ts_t2p_top_276416____a65b513386(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276416____a65b513386"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276416____a65b513386, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276416____a65b513386:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_276416____a65b513386 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state)
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "constructor", value_2, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mapIteratorNext_282015____c5f43add56 = False
def fn_t2p_rt_core_ts_mapIteratorNext_282015____c5f43add56(state, local_t2p_l2486_f5e8b2ce39_0, local_t2p_l2487_86a6c07906_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mapIteratorNext_282015____c5f43add56"
    if not _by_value:
        local_t2p_l2486_f5e8b2ce39_0 = local_t2p_l2486_f5e8b2ce39_0._value if not local_t2p_l2486_f5e8b2ce39_0._state else local_t2p_l2486_f5e8b2ce39_0.get()
    global _linked_fn_t2p_rt_core_ts_mapIteratorNext_282015____c5f43add56, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_mapIteratorNext_282015____c5f43add56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_mapIteratorNext_282015____c5f43add56 = True
    try:
        value_3 = local_t2p_l2486_f5e8b2ce39_0
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6(state, value_3, "Map", True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setIteratorNext_282117____2096ebc18b = False
def fn_t2p_rt_core_ts_setIteratorNext_282117____2096ebc18b(state, local_t2p_l2488_bd340704ae_0, local_t2p_l2489_cb340ed380_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_setIteratorNext_282117____2096ebc18b"
    if not _by_value:
        local_t2p_l2488_bd340704ae_0 = local_t2p_l2488_bd340704ae_0._value if not local_t2p_l2488_bd340704ae_0._state else local_t2p_l2488_bd340704ae_0.get()
    global _linked_fn_t2p_rt_core_ts_setIteratorNext_282117____2096ebc18b, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_setIteratorNext_282117____2096ebc18b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_setIteratorNext_282117____2096ebc18b = True
    try:
        value_3 = local_t2p_l2488_bd340704ae_0
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6(state, value_3, "Set", True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da = False
def fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, local_t2p_l2527_17ad3f677e_0, local_t2p_l2528_f74761ad30_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da"
    if not _by_value:
        local_t2p_l2527_17ad3f677e_0 = local_t2p_l2527_17ad3f677e_0._value if not local_t2p_l2527_17ad3f677e_0._state else local_t2p_l2527_17ad3f677e_0.get()
        local_t2p_l2528_f74761ad30_1 = local_t2p_l2528_f74761ad30_1._value if not local_t2p_l2528_f74761ad30_1._state else local_t2p_l2528_f74761ad30_1.get()
    global _linked_fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da = True
    try:
        value_3 = local_t2p_l2527_17ad3f677e_0
        value_4 = value_3.tag
        value_5 = value_4 == 4
        if value_5:
            value_6 = local_t2p_l2527_17ad3f677e_0
            if value_6.tag != 4:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            value_8 = local_t2p_l2528_f74761ad30_1
            value_9 = value_8
            if math.isnan(value_9):
                value_9 = 0
            elif math.isinf(value_9):
                value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
            else:
                value_9 = int(value_9)
            value_10 = int(value_9) & ((1 << 64) - 1)
            if value_10 < 0 or value_10 >= len(value_7):
                raise PortableFault(1, None)
            value_11 = value_7[value_10]
            value_12 = value_11
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
            return value_13
        else:
            pass
        value_14 = local_t2p_l2527_17ad3f677e_0
        value_15 = value_14.tag
        value_16 = value_15 == 7
        if value_16:
            value_17 = local_t2p_l2527_17ad3f677e_0
            if value_17.tag != 7:
                raise PortableFault(1, None)
            value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[6].get() if value_19._addressed & (1 << 6) else value_19._fields[6])
            value_21 = _storage._copy_f170232bf178d6(value_20, False)
            local_t2p_l2529_a37789ac0e_21 = value_21
            value_23 = local_t2p_l2529_a37789ac0e_21
            value_24 = _storage._read_tag_f170232bf178d6(value_23, None)
            value_25 = value_24 == 26
            if value_25:
                value_26 = local_t2p_l2529_a37789ac0e_21
                if value_26.tag != 26:
                    raise PortableFault(1, None)
                value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
                local_t2p_l2530_56ff12cf1a_27 = value_27
                value_29 = None
                try:
                    value_31 = local_t2p_l2530_56ff12cf1a_27
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_30 = value_32
                except PortableFault as value_33:
                    value_29 = value_33
                    value_30 = None
                if value_29 is not None:
                    raise value_29
                value_30._cell(3).value = True
                value_34 = local_t2p_l2530_56ff12cf1a_27
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "value", True)
                local_t2p_l2531_6034daefbf_37 = value_37
                value_39 = None
                try:
                    value_41 = local_t2p_l2530_56ff12cf1a_27
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41._value if not value_41._state else value_41.get()
                    value_40 = value_42
                except PortableFault as value_43:
                    value_39 = value_43
                    value_40 = None
                if value_39 is not None:
                    raise value_39
                value_40._cell(3).value = False
                value_44 = local_t2p_l2531_6034daefbf_37
                return value_44
            else:
                pass
            value_45 = local_t2p_l2529_a37789ac0e_21
            value_46 = _storage._read_tag_f170232bf178d6(value_45, None)
            value_47 = value_46 == 3
            if value_47:
                value_48 = local_t2p_l2527_17ad3f677e_0
                value_49 = local_t2p_l2528_f74761ad30_1
                value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_48, value_49, True)
                return value_50
            else:
                pass
            value_51 = local_t2p_l2529_a37789ac0e_21
            value_52 = _storage._read_tag_f170232bf178d6(value_51, None)
            value_53 = value_52 == 17
            if value_53:
                value_54 = local_t2p_l2529_a37789ac0e_21
                if value_54.tag != 17:
                    raise PortableFault(1, None)
                value_55 = (value_54._payload[0] if type(value_54._payload) is tuple else value_54._payload[0].get())
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57._value if not value_57._state else value_57.get()
                value_59 = local_t2p_l2528_f74761ad30_1
                value_60 = value_59
                if math.isnan(value_60):
                    value_60 = 0
                elif math.isinf(value_60):
                    value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                else:
                    value_60 = int(value_60)
                value_61 = int(value_60) & ((1 << 64) - 1)
                if value_61 < 0 or value_61 >= len(value_58.cells):
                    raise PortableFault(1, None)
                value_62 = value_58.cells[value_61]
                value_62 = value_62._value if not value_62._state else value_62.get()
                value_63 = _Cell(value_62)
                value_64 = local_t2p_l2529_a37789ac0e_21
                if value_64.tag != 17:
                    raise PortableFault(1, None)
                value_65 = (value_64._payload[0] if type(value_64._payload) is tuple else value_64._payload[0].get())
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65._value if not value_65._state else value_65.get()
                value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_69 = local_t2p_l2528_f74761ad30_1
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
                value_73 = _Cell(value_72)
                value_74 = _Vector([value_63, value_73], 2)
                local_t2p_l2532_1399c4c736_74 = _Cell(value_74)
                value_76 = local_t2p_l2532_1399c4c736_74
                value_77 = value_76
                value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_77, True)
                return value_78
            else:
                pass
            value_79 = local_t2p_l2529_a37789ac0e_21
            value_80 = _storage._read_tag_f170232bf178d6(value_79, None)
            value_81 = value_80 == 18
            if value_81:
                value_82 = local_t2p_l2529_a37789ac0e_21
                if value_82.tag != 18:
                    raise PortableFault(1, None)
                value_83 = (value_82._payload[0] if type(value_82._payload) is tuple else value_82._payload[0].get())
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83._value if not value_83._state else value_83.get()
                value_85 = (value_84._fields[0].get() if value_84._addressed & (1 << 0) else value_84._fields[0])
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85._value if not value_85._state else value_85.get()
                value_87 = local_t2p_l2528_f74761ad30_1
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
                return value_90
            else:
                pass
        else:
            pass
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_91
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_collectionIteration_29762_3d0a5832c4 = False
def fn_t2p_rt_core_ts_collectionIteration_29762_3d0a5832c4(state, local_t2p_l2591_aaceddaff7_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_collectionIteration_29762_3d0a5832c4"
    if not _by_value:
        local_t2p_l2591_aaceddaff7_0 = local_t2p_l2591_aaceddaff7_0._value if not local_t2p_l2591_aaceddaff7_0._state else local_t2p_l2591_aaceddaff7_0.get()
    global _linked_fn_t2p_rt_core_ts_collectionIteration_29762_3d0a5832c4, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_collectionIteration_29762_3d0a5832c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_collectionIteration_29762_3d0a5832c4 = True
    try:
        value_2 = local_t2p_l2591_aaceddaff7_0
        value_3 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
        value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_2, value_3, True)
        local_t2p_l2592_7f88551ed6_4 = value_4
        value_6 = local_t2p_l2592_7f88551ed6_4
        value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_6, True)
        value_8 = not (value_7)
        if value_8:
            value_9 = local_t2p_l2591_aaceddaff7_0
            value_10 = value_9.tag
            value_11 = value_10 == 3
            value_12 = value_11
            if not value_11:
                value_13 = local_t2p_l2591_aaceddaff7_0
                value_14 = value_13.tag
                value_15 = value_14 == 2
                value_12 = value_15
            if value_12:
                value_17 = local_t2p_l2591_aaceddaff7_0
                value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_17, True)
                value_19 = value_18 + " "
                value_20 = local_t2p_l2591_aaceddaff7_0
                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_20, True)
                value_22 = value_19 + value_21
                value_16 = value_22
            else:
                value_23 = local_t2p_l2591_aaceddaff7_0
                value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_23, True)
                value_16 = value_24
            local_t2p_l2593_ab8eb839e7_24 = value_16
            value_26 = local_t2p_l2593_ab8eb839e7_24
            value_27 = value_26 + " is not iterable (cannot read property Symbol(Symbol.iterator))"
            value_28 = "" + value_27
            value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_28, True)
            return value_29
        else:
            pass
        value_30 = local_t2p_l2591_aaceddaff7_0
        value_31 = local_t2p_l2592_7f88551ed6_4
        value_32 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c(state, value_30, value_31, True)
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakClass_302007____59555e9e45 = False
def fn_t2p_rt_core_ts_weakClass_302007____59555e9e45(state, local_t2p_l2636_043cf7a3dc_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_weakClass_302007____59555e9e45"
    if not _by_value:
        local_t2p_l2636_043cf7a3dc_0 = local_t2p_l2636_043cf7a3dc_0._value if not local_t2p_l2636_043cf7a3dc_0._state else local_t2p_l2636_043cf7a3dc_0.get()
    global _linked_fn_t2p_rt_core_ts_weakClass_302007____59555e9e45, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_weakClass_302007____59555e9e45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_weakClass_302007____59555e9e45 = True
    try:
        value_2 = local_t2p_l2636_043cf7a3dc_0
        if value_2:
            value_3 = "WeakSet"
        else:
            value_3 = "WeakMap"
        local_t2p_l2637_e1b25702c3_3 = value_3
        value_5 = local_t2p_l2637_e1b25702c3_3
        value_6 = local_t2p_l2636_043cf7a3dc_0
        if value_6:
            def value_8():
                def invoke(argument0, argument1):
                    return unit_978244ecfe9e.fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_8()
                return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45), (state, ))
            value_9 = value_8()
            value_7 = value_9
        else:
            def value_10():
                def invoke(argument0, argument1):
                    return unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_10()
                return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71), (state, ))
            value_11 = value_10()
            value_7 = value_11
        value_12 = local_t2p_l2636_043cf7a3dc_0
        if value_12:
            def value_14():
                def invoke(argument0, argument1):
                    return unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_14()
                return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6), (state, ))
            value_15 = value_14()
            value_13 = value_15
        else:
            def value_16():
                def invoke(argument0, argument1):
                    return unit_eb829ee37b31.fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_16()
                return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221), (state, ))
            value_17 = value_16()
            value_13 = value_17
        value_18 = fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, value_5, 0.0, value_7, value_13, True)
        local_t2p_l2638_aeecc47dc1_18 = value_18
        value_20 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_20, True)
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_21, value_22, True)
        local_t2p_l2639_5ac30c922b_23 = value_23
        value_25 = None
        try:
            value_27 = local_t2p_l2639_5ac30c922b_23
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_26 = value_28
        except PortableFault as value_29:
            value_25 = value_29
            value_26 = None
        value_30 = local_t2p_l2637_e1b25702c3_3
        if value_25 is not None:
            raise value_25
        value_26._cell(8).value = value_30
        value_31 = local_t2p_l2638_aeecc47dc1_18
        value_32 = value_31.tag
        value_33 = value_32 == 7
        if value_33:
            value_34 = local_t2p_l2638_aeecc47dc1_18
            if value_34.tag != 7:
                raise PortableFault(1, None)
            value_35 = (value_34._payload[0] if type(value_34._payload) is tuple else value_34._payload[0].get())
            value_36 = local_t2p_l2639_5ac30c922b_23
            value_37 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_36, True)
            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_35, "prototype", value_37, False, False, False, True)
        else:
            pass
        value_39 = local_t2p_l2639_5ac30c922b_23
        value_40 = local_t2p_l2638_aeecc47dc1_18
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_39, "constructor", value_40, False, True, True, True)
        value_42 = local_t2p_l2636_043cf7a3dc_0
        if value_42:
            value_43 = local_t2p_l2639_5ac30c922b_23
            def value_44():
                def invoke(argument0, argument1):
                    return unit_4d89f1d7a209.fn_t2p_rt_core_ts_weakAdd_296500____803cd32dfd(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_44()
                return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_weakAdd_296500____803cd32dfd, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_weakAdd_296500____803cd32dfd), (state, ))
            value_45 = value_44()
            value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "add", 1.0, value_45, True)
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_43, "add", value_46, False, True, True, True)
            value_48 = local_t2p_l2639_5ac30c922b_23
            def value_49():
                def invoke(argument0, argument1):
                    return unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_49()
                return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3), (state, ))
            value_50 = value_49()
            value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "delete", 1.0, value_50, True)
            value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_48, "delete", value_51, False, True, True, True)
            value_53 = local_t2p_l2639_5ac30c922b_23
            def value_54():
                def invoke(argument0, argument1):
                    return unit_8bbb157562b1.fn_t2p_rt_core_ts_weakSetHas_297405____58514f14a0(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_54()
                return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_weakSetHas_297405____58514f14a0, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_weakSetHas_297405____58514f14a0), (state, ))
            value_55 = value_54()
            value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "has", 1.0, value_55, True)
            value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_53, "has", value_56, False, True, True, True)
        else:
            value_58 = local_t2p_l2639_5ac30c922b_23
            def value_59():
                def invoke(argument0, argument1):
                    return unit_de618a50001c.fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_59()
                return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5), (state, ))
            value_60 = value_59()
            value_61 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "delete", 1.0, value_60, True)
            value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_58, "delete", value_61, False, True, True, True)
            value_63 = local_t2p_l2639_5ac30c922b_23
            def value_64():
                def invoke(argument0, argument1):
                    return unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakGet_295448____95b850950c(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_64()
                return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakGet_295448____95b850950c, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakGet_295448____95b850950c), (state, ))
            value_65 = value_64()
            value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get", 1.0, value_65, True)
            value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_63, "get", value_66, False, True, True, True)
            value_68 = local_t2p_l2639_5ac30c922b_23
            def value_69():
                def invoke(argument0, argument1):
                    return unit_4d89f1d7a209.fn_t2p_rt_core_ts_weakSet_296404____3e16f468ee(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_69()
                return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_weakSet_296404____3e16f468ee, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_weakSet_296404____3e16f468ee), (state, ))
            value_70 = value_69()
            value_71 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "set", 2.0, value_70, True)
            value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_68, "set", value_71, False, True, True, True)
            value_73 = local_t2p_l2639_5ac30c922b_23
            def value_74():
                def invoke(argument0, argument1):
                    return unit_51fda80c043a.fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_74()
                return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac), (state, ))
            value_75 = value_74()
            value_76 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "has", 1.0, value_75, True)
            value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_73, "has", value_76, False, True, True, True)
        value_78 = local_t2p_l2639_5ac30c922b_23
        value_79 = local_t2p_l2637_e1b25702c3_3
        value_80 = value_79 + ".prototype"
        value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_78, value_80, True)
        value_82 = local_t2p_l2638_aeecc47dc1_18
        value_83 = value_82.tag
        value_84 = value_83 == 7
        if value_84:
            value_85 = local_t2p_l2638_aeecc47dc1_18
            if value_85.tag != 7:
                raise PortableFault(1, None)
            value_86 = (value_85._payload[0] if type(value_85._payload) is tuple else value_85._payload[0].get())
            value_87 = local_t2p_l2637_e1b25702c3_3
            value_88 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_86, value_87, True)
        else:
            pass
        value_89 = local_t2p_l2638_aeecc47dc1_18
        return value_89
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setSize_312387____e055f6767e = False
def fn_t2p_rt_core_ts_setSize_312387____e055f6767e(state, local_t2p_l2737_844783ef6a_0, local_t2p_l2738_8852c151a6_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_setSize_312387____e055f6767e"
    if not _by_value:
        local_t2p_l2737_844783ef6a_0 = local_t2p_l2737_844783ef6a_0._value if not local_t2p_l2737_844783ef6a_0._state else local_t2p_l2737_844783ef6a_0.get()
    global _linked_fn_t2p_rt_core_ts_setSize_312387____e055f6767e, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setSize_312387____e055f6767e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setSize_312387____e055f6767e = True
    try:
        value_3 = local_t2p_l2737_844783ef6a_0
        value_4 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282(state, value_3, "size", True)
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_7,))
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_fb3a24f8a8 = False
def fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_fb3a24f8a8(state, local_t2p_l2880_e3fd7a56c0_0, local_t2p_l2881_34a726802b_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_fb3a24f8a8"
    if not _by_value:
        local_t2p_l2880_e3fd7a56c0_0 = local_t2p_l2880_e3fd7a56c0_0._value if not local_t2p_l2880_e3fd7a56c0_0._state else local_t2p_l2880_e3fd7a56c0_0.get()
        local_t2p_l2881_34a726802b_1 = local_t2p_l2881_34a726802b_1._value if not local_t2p_l2881_34a726802b_1._state else local_t2p_l2881_34a726802b_1.get()
    global _linked_fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_fb3a24f8a8, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_fb3a24f8a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_fb3a24f8a8 = True
    try:
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l2880_e3fd7a56c0_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2881_34a726802b_1
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_6, value_8], 2)
        local_t2p_l2882_d7691964a6_9 = _Cell(value_9)
        value_11 = local_t2p_l2882_d7691964a6_9
        value_12 = value_11
        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_4, value_12, True)
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectCreate_332935____a413ade538 = False
def fn_t2p_rt_core_ts_objectCreate_332935____a413ade538(state, local_t2p_l2923_ad271c2979_0, local_t2p_l2924_edf74d251e_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectCreate_332935____a413ade538"
    if not _by_value:
        local_t2p_l2924_edf74d251e_1 = local_t2p_l2924_edf74d251e_1._value if not local_t2p_l2924_edf74d251e_1._state else local_t2p_l2924_edf74d251e_1.get()
    global _linked_fn_t2p_rt_core_ts_objectCreate_332935____a413ade538, unit_51fda80c043a, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectCreate_332935____a413ade538:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectCreate_332935____a413ade538 = True
    try:
        value_3 = local_t2p_l2924_edf74d251e_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l2925_dc1e7ef6a5_4 = value_4
        value_6 = local_t2p_l2925_dc1e7ef6a5_4
        value_7 = value_6.tag
        value_8 = value_7 != 7
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l2925_dc1e7ef6a5_4
            value_11 = value_10.tag
            value_12 = value_11 != 1
            value_9 = value_12
        if value_9:
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Object prototype may only be an Object or null", True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l2925_dc1e7ef6a5_4
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_14, value_15, True)
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_17,))
        local_t2p_l2926_6ab9830b34_18 = value_18
        value_20 = local_t2p_l2924_edf74d251e_1
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        local_t2p_l2927_e8a0277a4c_21 = value_21
        value_23 = local_t2p_l2927_e8a0277a4c_21
        value_24 = value_23.tag
        value_25 = value_24 == 0
        if value_25:
            value_27 = local_t2p_l2926_6ab9830b34_18
            value_26 = value_27
        else:
            value_28 = local_t2p_l2926_6ab9830b34_18
            value_29 = local_t2p_l2927_e8a0277a4c_21
            value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_defineProperties_333642___ac5e833959(state, value_28, value_29, True)
            value_26 = value_30
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7 = False
def fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7(state, local_t2p_l3011_99f9ac30b2_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7"
    if not _by_value:
        local_t2p_l3011_99f9ac30b2_0 = local_t2p_l3011_99f9ac30b2_0._value if not local_t2p_l3011_99f9ac30b2_0._state else local_t2p_l3011_99f9ac30b2_0.get()
    global _linked_fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7 = True
    try:
        value_2 = local_t2p_l3011_99f9ac30b2_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        if value_4:
            return True
        else:
            pass
        value_5 = local_t2p_l3011_99f9ac30b2_0
        if value_5.tag != 7:
            raise PortableFault(1, None)
        value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
        value_9 = _storage._copy_f170232bf178d6(value_8, False)
        local_t2p_l3012_3c7a8a014d_9 = value_9
        value_11 = local_t2p_l3012_3c7a8a014d_9
        value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
        value_13 = value_12 == 1
        if value_13:
            value_14 = local_t2p_l3011_99f9ac30b2_0
            value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_proxyPreventExtensions_26_8cc69613a3(state, value_14, True)
            return value_15
        else:
            pass
        value_16 = local_t2p_l3012_3c7a8a014d_9
        value_17 = _storage._read_tag_f170232bf178d6(value_16, None)
        value_18 = value_17 == 16
        if value_18:
            return False
        else:
            pass
        value_19 = local_t2p_l3012_3c7a8a014d_9
        value_20 = _storage._read_tag_f170232bf178d6(value_19, None)
        value_21 = value_20 == 35
        if value_21:
            return False
        else:
            pass
        value_22 = local_t2p_l3012_3c7a8a014d_9
        value_23 = _storage._read_tag_f170232bf178d6(value_22, None)
        value_24 = value_23 == 36
        if value_24:
            value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Window named-property integrity needs its document protocol", True)
            return False
        else:
            pass
        value_26 = local_t2p_l3012_3c7a8a014d_9
        value_27 = _storage._read_tag_f170232bf178d6(value_26, None)
        value_28 = value_27 == 32
        if value_28:
            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: preventing extensions needs the original native host-object protocol", True)
            return False
        else:
            pass
        value_30 = local_t2p_l3012_3c7a8a014d_9
        value_31 = _storage._read_tag_f170232bf178d6(value_30, None)
        value_32 = value_31 == 33
        if value_32:
            value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: preventing extensions of a byte view is not translated yet", True)
            return False
        else:
            pass
        value_34 = None
        try:
            value_36 = local_t2p_l3011_99f9ac30b2_0
            if value_36.tag != 7:
                raise PortableFault(1, None)
            value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_35 = value_38
        except PortableFault as value_39:
            value_34 = value_39
            value_35 = None
        if value_34 is not None:
            raise value_34
        value_35._cell(9).value = False
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb = False
def fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb(state, local_t2p_l3040_8d4f556b85_0, local_t2p_l3041_22d1556d89_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb"
    if not _by_value:
        local_t2p_l3041_22d1556d89_1 = local_t2p_l3041_22d1556d89_1._value if not local_t2p_l3041_22d1556d89_1._state else local_t2p_l3041_22d1556d89_1.get()
    global _linked_fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb = True
    try:
        value_3 = local_t2p_l3041_22d1556d89_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_testObjectIntegrity_34871_5519a5387d(state, value_4, True, True)
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_6,))
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698 = False
def fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698(state, local_t2p_l3210_afda40da82_0, local_t2p_l3211_90eb69b7e1_1, local_t2p_l3212_dd6f0d125a_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698"
    if not _by_value:
        local_t2p_l3210_afda40da82_0 = local_t2p_l3210_afda40da82_0._value if not local_t2p_l3210_afda40da82_0._state else local_t2p_l3210_afda40da82_0.get()
        local_t2p_l3211_90eb69b7e1_1 = local_t2p_l3211_90eb69b7e1_1._value if not local_t2p_l3211_90eb69b7e1_1._state else local_t2p_l3211_90eb69b7e1_1.get()
        local_t2p_l3212_dd6f0d125a_2 = local_t2p_l3212_dd6f0d125a_2._value if not local_t2p_l3212_dd6f0d125a_2._state else local_t2p_l3212_dd6f0d125a_2.get()
    global _linked_fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698 = True
    try:
        value_4 = local_t2p_l3211_90eb69b7e1_1
        value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_4, True)
        local_t2p_l3213_eb12f73439_5 = value_5
        value_7 = local_t2p_l3212_dd6f0d125a_2
        value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_7, True)
        local_t2p_l3214_48984233a4_8 = value_8
        value_10 = local_t2p_l3213_eb12f73439_5
        value_11 = value_10.tag
        value_12 = value_11 == 8
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l3214_48984233a4_8
            value_15 = value_14.tag
            value_16 = value_15 == 8
            value_13 = value_16
        if value_13:
            value_17 = local_t2p_l3210_afda40da82_0
            value_18 = local_t2p_l3213_eb12f73439_5
            value_19 = local_t2p_l3214_48984233a4_8
            value_20 = fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e(state, value_17, value_18, value_19, True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l3213_eb12f73439_5
        value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_21, True)
        local_t2p_l3215_10d0d0a9c3_22 = value_22
        value_24 = local_t2p_l3214_48984233a4_8
        value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_24, True)
        local_t2p_l3216_bc47124302_25 = value_25
        value_27 = local_t2p_l3210_afda40da82_0
        value_28 = value_27 == "Sub"
        if value_28:
            value_29 = local_t2p_l3215_10d0d0a9c3_22
            value_30 = local_t2p_l3216_bc47124302_25
            value_31 = value_29 - value_30
            value_32 = value_31
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_32,))
            return value_33
        else:
            pass
        value_34 = local_t2p_l3210_afda40da82_0
        value_35 = value_34 == "Mul"
        if value_35:
            value_36 = local_t2p_l3215_10d0d0a9c3_22
            value_37 = local_t2p_l3216_bc47124302_25
            value_38 = value_36 * value_37
            value_39 = value_38
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_39,))
            return value_40
        else:
            pass
        value_41 = local_t2p_l3210_afda40da82_0
        value_42 = value_41 == "Div"
        if value_42:
            value_43 = local_t2p_l3215_10d0d0a9c3_22
            value_44 = local_t2p_l3216_bc47124302_25
            if value_44 == 0.0:
                value_45 = float('nan') if value_43 == 0.0 or math.isnan(value_43) else math.copysign(float('inf'), value_43 * math.copysign(1.0, value_44))
            else:
                value_45 = value_43 / value_44
            value_46 = value_45
            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_46,))
            return value_47
        else:
            pass
        value_48 = local_t2p_l3215_10d0d0a9c3_22
        value_49 = local_t2p_l3216_bc47124302_25
        if value_49 == 0.0:
            value_50 = float('nan')
        else:
            try:
                value_50 = math.fmod(value_48, value_49)
            except ValueError:
                value_50 = float('nan')
        value_51 = value_50
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_51,))
        return value_52
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsParseInt_377066____129f4577d3 = False
def fn_t2p_rt_core_ts_jsParseInt_377066____129f4577d3(state, local_t2p_l3284_e369f983cb_0, local_t2p_l3285_c56f8236ee_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsParseInt_377066____129f4577d3"
    if not _by_value:
        local_t2p_l3284_e369f983cb_0 = local_t2p_l3284_e369f983cb_0._value if not local_t2p_l3284_e369f983cb_0._state else local_t2p_l3284_e369f983cb_0.get()
        local_t2p_l3285_c56f8236ee_1 = local_t2p_l3285_c56f8236ee_1._value if not local_t2p_l3285_c56f8236ee_1._state else local_t2p_l3285_c56f8236ee_1.get()
    global _linked_fn_t2p_rt_core_ts_jsParseInt_377066____129f4577d3, unit_8bbb157562b1, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsParseInt_377066____129f4577d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsParseInt_377066____129f4577d3 = True
    try:
        value_3 = local_t2p_l3284_e369f983cb_0
        value_4 = value_3.encode('utf-16-le')
        def value_5(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_6 = value_5(value_4)
        local_t2p_l3286_ba44afa505_6 = _Cell(value_6)
        value_8 = local_t2p_l3286_ba44afa505_6
        value_9 = value_8
        local_t2p_l3287_9701f60321_9 = value_9
        local_t2p_l3288_8952e1f7b5_10 = 0.0
        while True:
            value_12 = local_t2p_l3288_8952e1f7b5_10
            value_13 = local_t2p_l3287_9701f60321_9
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = len(value_14.cells)
            value_16 = int(value_15) & ((1 << 64) - 1)
            value_17 = float(value_16)
            value_18 = value_12 < value_17
            value_19 = value_18
            if value_18:
                value_20 = local_t2p_l3287_9701f60321_9
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l3288_8952e1f7b5_10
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
                value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_25, True)
                value_19 = value_26
            value_27 = value_19
            if not value_27:
                break
            try:
                value_28 = local_t2p_l3288_8952e1f7b5_10
                value_29 = value_28 + 1.0
                local_t2p_l3288_8952e1f7b5_10 = value_29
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
        local_t2p_l3289_9e43a8427a_29 = 1.0
        value_31 = local_t2p_l3288_8952e1f7b5_10
        value_32 = local_t2p_l3287_9701f60321_9
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = len(value_33.cells)
        value_35 = int(value_34) & ((1 << 64) - 1)
        value_36 = float(value_35)
        value_37 = value_31 < value_36
        value_38 = value_37
        if value_37:
            value_39 = local_t2p_l3287_9701f60321_9
            if value_39 is None:
                raise PortableFault(1, None)
            value_40 = value_39._value if not value_39._state else value_39.get()
            value_41 = local_t2p_l3288_8952e1f7b5_10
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
                value_47 = local_t2p_l3287_9701f60321_9
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = local_t2p_l3288_8952e1f7b5_10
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
            value_54 = local_t2p_l3287_9701f60321_9
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = local_t2p_l3288_8952e1f7b5_10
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
            value_60 = value_59 == 45.0
            if value_60:
                value_61 = -(1.0)
                local_t2p_l3289_9e43a8427a_29 = value_61
            else:
                pass
            value_62 = local_t2p_l3288_8952e1f7b5_10
            value_63 = value_62 + 1.0
            local_t2p_l3288_8952e1f7b5_10 = value_63
        else:
            pass
        value_64 = local_t2p_l3285_c56f8236ee_1
        value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToInt32_377934____c93e17ce48(state, value_64, True)
        local_t2p_l3290_a0e75e4445_65 = value_65
        local_t2p_l3291_be3d168630_66 = True
        value_68 = local_t2p_l3290_a0e75e4445_65
        value_69 = value_68 != 0.0
        if value_69:
            value_70 = local_t2p_l3290_a0e75e4445_65
            value_71 = value_70 < 2.0
            value_72 = value_71
            if not value_71:
                value_73 = local_t2p_l3290_a0e75e4445_65
                value_74 = value_73 > 36.0
                value_72 = value_74
            if value_72:
                if 0.0 == 0.0:
                    value_75 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                else:
                    value_75 = 0.0 / 0.0
                return value_75
            else:
                pass
            value_76 = local_t2p_l3290_a0e75e4445_65
            value_77 = value_76 != 16.0
            if value_77:
                local_t2p_l3291_be3d168630_66 = False
            else:
                pass
        else:
            local_t2p_l3290_a0e75e4445_65 = 10.0
        value_78 = local_t2p_l3291_be3d168630_66
        value_79 = value_78
        if value_78:
            value_80 = local_t2p_l3288_8952e1f7b5_10
            value_81 = value_80 + 1.0
            value_82 = local_t2p_l3287_9701f60321_9
            if value_82 is None:
                raise PortableFault(1, None)
            value_83 = value_82._value if not value_82._state else value_82.get()
            value_84 = len(value_83.cells)
            value_85 = int(value_84) & ((1 << 64) - 1)
            value_86 = float(value_85)
            value_87 = value_81 < value_86
            value_79 = value_87
        value_88 = value_79
        if value_79:
            value_89 = local_t2p_l3287_9701f60321_9
            if value_89 is None:
                raise PortableFault(1, None)
            value_90 = value_89._value if not value_89._state else value_89.get()
            value_91 = local_t2p_l3288_8952e1f7b5_10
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
            value_95 = value_94 == 48.0
            value_88 = value_95
        value_96 = value_88
        if value_88:
            value_97 = local_t2p_l3287_9701f60321_9
            if value_97 is None:
                raise PortableFault(1, None)
            value_98 = value_97._value if not value_97._state else value_97.get()
            value_99 = local_t2p_l3288_8952e1f7b5_10
            value_100 = value_99 + 1.0
            value_101 = value_100
            if math.isnan(value_101):
                value_101 = 0
            elif math.isinf(value_101):
                value_101 = ((1 << 64) - 1) if value_101 > 0 else 0
            else:
                value_101 = int(value_101)
            value_102 = int(value_101) & ((1 << 64) - 1)
            if value_102 < 0 or value_102 >= len(value_98.cells):
                raise PortableFault(1, None)
            value_103 = value_98.cells[value_102]
            value_103 = value_103._value if not value_103._state else value_103.get()
            value_104 = value_103 == 120.0
            value_105 = value_104
            if not value_104:
                value_106 = local_t2p_l3287_9701f60321_9
                if value_106 is None:
                    raise PortableFault(1, None)
                value_107 = value_106._value if not value_106._state else value_106.get()
                value_108 = local_t2p_l3288_8952e1f7b5_10
                value_109 = value_108 + 1.0
                value_110 = value_109
                if math.isnan(value_110):
                    value_110 = 0
                elif math.isinf(value_110):
                    value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                else:
                    value_110 = int(value_110)
                value_111 = int(value_110) & ((1 << 64) - 1)
                if value_111 < 0 or value_111 >= len(value_107.cells):
                    raise PortableFault(1, None)
                value_112 = value_107.cells[value_111]
                value_112 = value_112._value if not value_112._state else value_112.get()
                value_113 = value_112 == 88.0
                value_105 = value_113
            value_96 = value_105
        if value_96:
            value_114 = local_t2p_l3288_8952e1f7b5_10
            value_115 = value_114 + 2.0
            local_t2p_l3288_8952e1f7b5_10 = value_115
            local_t2p_l3290_a0e75e4445_65 = 16.0
        else:
            pass
        value_116 = local_t2p_l3288_8952e1f7b5_10
        local_t2p_l3292_0ac763669d_116 = value_116
        while True:
            value_118 = local_t2p_l3288_8952e1f7b5_10
            value_119 = local_t2p_l3287_9701f60321_9
            if value_119 is None:
                raise PortableFault(1, None)
            value_120 = value_119._value if not value_119._state else value_119.get()
            value_121 = len(value_120.cells)
            value_122 = int(value_121) & ((1 << 64) - 1)
            value_123 = float(value_122)
            value_124 = value_118 < value_123
            value_125 = value_124
            if value_124:
                value_126 = local_t2p_l3287_9701f60321_9
                if value_126 is None:
                    raise PortableFault(1, None)
                value_127 = value_126._value if not value_126._state else value_126.get()
                value_128 = local_t2p_l3288_8952e1f7b5_10
                value_129 = value_128
                if math.isnan(value_129):
                    value_129 = 0
                elif math.isinf(value_129):
                    value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                else:
                    value_129 = int(value_129)
                value_130 = int(value_129) & ((1 << 64) - 1)
                if value_130 < 0 or value_130 >= len(value_127.cells):
                    raise PortableFault(1, None)
                value_131 = value_127.cells[value_130]
                value_131 = value_131._value if not value_131._state else value_131.get()
                value_132 = local_t2p_l3290_a0e75e4445_65
                value_133 = unit_8bbb157562b1.fn_t2p_rt_core_ts_digitValue_374058____f96b320a8e(state, value_131, value_132, True)
                value_134 = value_133 >= 0.0
                value_125 = value_134
            value_135 = value_125
            if not value_135:
                break
            try:
                value_136 = local_t2p_l3288_8952e1f7b5_10
                value_137 = value_136 + 1.0
                local_t2p_l3288_8952e1f7b5_10 = value_137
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
        value_138 = local_t2p_l3288_8952e1f7b5_10
        value_139 = local_t2p_l3292_0ac763669d_116
        value_140 = value_138 == value_139
        if value_140:
            if 0.0 == 0.0:
                value_141 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_141 = 0.0 / 0.0
            return value_141
        else:
            pass
        value_142 = local_t2p_l3290_a0e75e4445_65
        value_143 = value_142 == 10.0
        if value_143:
            value_145 = local_t2p_l3287_9701f60321_9
            if value_145 is None:
                raise PortableFault(1, None)
            value_146 = value_145._value if not value_145._state else value_145.get()
            value_147 = local_t2p_l3292_0ac763669d_116
            value_148 = value_147
            if math.isnan(value_148):
                value_148 = 0
            elif math.isinf(value_148):
                value_148 = ((1 << 64) - 1) if value_148 > 0 else 0
            else:
                value_148 = int(value_148)
            value_149 = int(value_148) & ((1 << 64) - 1)
            value_150 = local_t2p_l3288_8952e1f7b5_10
            value_151 = value_150
            if math.isnan(value_151):
                value_151 = 0
            elif math.isinf(value_151):
                value_151 = ((1 << 64) - 1) if value_151 > 0 else 0
            else:
                value_151 = int(value_151)
            value_152 = int(value_151) & ((1 << 64) - 1)
            if value_149 < 0 or value_152 < value_149 or value_152 > len(value_146.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_153 = bytearray()
            for value_154 in range(value_149, value_152):
                value_155 = value_146.cells[value_154]
                value_155 = value_155._value if not value_155._state else value_155.get()
                if not (0 <= value_155 <= 65535) or int(value_155) != value_155:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_156 = int(value_155)
                value_153.append(value_156 & 255)
                value_153.append(value_156 >> 8)
            try:
                value_157 = value_153.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            if not _t2p_decimal_literal(value_157):
                raise PortableFault(1, "t2p: internal: not a decimal literal")
            value_158 = float(value_157)
            value_144 = value_158
        else:
            value_159 = local_t2p_l3287_9701f60321_9
            value_160 = local_t2p_l3292_0ac763669d_116
            value_161 = local_t2p_l3288_8952e1f7b5_10
            value_162 = local_t2p_l3290_a0e75e4445_65
            value_163 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc(state, value_159, value_160, value_161, value_162, True)
            value_144 = value_163
        local_t2p_l3293_21507ef8c5_163 = value_144
        value_165 = local_t2p_l3289_9e43a8427a_29
        value_166 = local_t2p_l3293_21507ef8c5_163
        value_167 = value_165 * value_166
        return value_167
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_floorNumber_378495____427df9161a = False
def fn_t2p_rt_core_ts_floorNumber_378495____427df9161a(state, local_t2p_l3299_adbb96c145_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_floorNumber_378495____427df9161a"
    if not _by_value:
        local_t2p_l3299_adbb96c145_0 = local_t2p_l3299_adbb96c145_0._value if not local_t2p_l3299_adbb96c145_0._state else local_t2p_l3299_adbb96c145_0.get()
    global _linked_fn_t2p_rt_core_ts_floorNumber_378495____427df9161a, unit_192377749bcf
    if not _linked_fn_t2p_rt_core_ts_floorNumber_378495____427df9161a:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_core_ts_floorNumber_378495____427df9161a = True
    try:
        value_2 = local_t2p_l3299_adbb96c145_0
        value_3 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_2, True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c = False
def fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c(state, local_t2p_l3317_e2ce9b9b63_0, local_t2p_l3318_b6e4c7e105_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c"
    if not _by_value:
        local_t2p_l3318_b6e4c7e105_1 = local_t2p_l3318_b6e4c7e105_1._value if not local_t2p_l3318_b6e4c7e105_1._state else local_t2p_l3318_b6e4c7e105_1.get()
    global _linked_fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c = True
    try:
        value_3 = local_t2p_l3318_b6e4c7e105_1
        value_4 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberArg_379037____9d289b7155(state, value_3, 0.0, True)
        local_t2p_l3319_f8c299f28e_4 = value_4
        value_6 = local_t2p_l3319_f8c299f28e_4
        value_7 = value_6 > 0.0
        if value_7:
            value_8 = 1.0
            value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_8,))
            return value_9
        else:
            pass
        value_10 = local_t2p_l3319_f8c299f28e_4
        value_11 = value_10 < 0.0
        if value_11:
            value_12 = -(1.0)
            value_13 = value_12
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_13,))
            return value_14
        else:
            pass
        value_15 = local_t2p_l3319_f8c299f28e_4
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_precise_382142____85d8747b96 = False
def fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, local_t2p_l3342_12ec423b7e_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_precise_382142____85d8747b96"
    if not _by_value:
        local_t2p_l3342_12ec423b7e_0 = local_t2p_l3342_12ec423b7e_0._value if not local_t2p_l3342_12ec423b7e_0._state else local_t2p_l3342_12ec423b7e_0.get()
    global _linked_fn_t2p_rt_core_ts_precise_382142____85d8747b96, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_precise_382142____85d8747b96:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_precise_382142____85d8747b96 = True
    try:
        value_2 = local_t2p_l3342_12ec423b7e_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ExtendedNumber_382091____516e031c32(value_2, 0.0)
        local_t2p_l3343_17f29730df_3 = _Cell(value_3)
        value_5 = local_t2p_l3343_17f29730df_3
        value_6 = value_5
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_parseIntCall_392532____5adafd2d0e = False
def fn_t2p_rt_core_ts_parseIntCall_392532____5adafd2d0e(state, local_t2p_l3457_b763ec8194_0, local_t2p_l3458_696b705923_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_parseIntCall_392532____5adafd2d0e"
    if not _by_value:
        local_t2p_l3458_696b705923_1 = local_t2p_l3458_696b705923_1._value if not local_t2p_l3458_696b705923_1._state else local_t2p_l3458_696b705923_1.get()
    global _linked_fn_t2p_rt_core_ts_parseIntCall_392532____5adafd2d0e, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_parseIntCall_392532____5adafd2d0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_parseIntCall_392532____5adafd2d0e = True
    try:
        value_3 = local_t2p_l3458_696b705923_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_4, True)
        value_6 = local_t2p_l3458_696b705923_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 1.0, True)
        value_8 = fn_t2p_rt_core_ts_jsParseInt_377066____129f4577d3(state, value_5, value_7, True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2 = False
def fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2(state, local_t2p_l3464_8349e618b6_0, local_t2p_l3465_85793c6c64_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2"
    if not _by_value:
        local_t2p_l3465_85793c6c64_1 = local_t2p_l3465_85793c6c64_1._value if not local_t2p_l3465_85793c6c64_1._state else local_t2p_l3465_85793c6c64_1.get()
    global _linked_fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2 = True
    try:
        value_3 = local_t2p_l3465_85793c6c64_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_4, True)
        local_t2p_l3466_787f682176_5 = value_5
        value_7 = local_t2p_l3466_787f682176_5
        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_isFiniteNumber_378247____5932b362cb(state, value_7, True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408919____3b9b4ce554 = False
def fn_t2p_rt_core_ts_t2p_top_408919____3b9b4ce554(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408919____3b9b4ce554"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408919____3b9b4ce554, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408919____3b9b4ce554:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_408919____3b9b4ce554 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053), (state, ))
        value_3 = value_2()
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "toFixed", 1.0, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "toFixed", value_4, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_409112____26ae2fe809 = False
def fn_t2p_rt_core_ts_t2p_top_409112____26ae2fe809(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409112____26ae2fe809"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409112____26ae2fe809, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409112____26ae2fe809:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_409112____26ae2fe809 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_1, "Boolean.prototype", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1 = False
def fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1(state, local_t2p_l3561_a47e64c0b1_0, local_t2p_l3562_9e34bd2753_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1"
    if not _by_value:
        local_t2p_l3561_a47e64c0b1_0 = local_t2p_l3561_a47e64c0b1_0._value if not local_t2p_l3561_a47e64c0b1_0._state else local_t2p_l3561_a47e64c0b1_0.get()
        local_t2p_l3562_9e34bd2753_1 = local_t2p_l3562_9e34bd2753_1._value if not local_t2p_l3562_9e34bd2753_1._state else local_t2p_l3562_9e34bd2753_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1 = True
    try:
        value_3 = local_t2p_l3561_a47e64c0b1_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_3, True)
        local_t2p_l3563_01dfb641a8_4 = _Cell(value_4)
        value_6 = local_t2p_l3563_01dfb641a8_4._value if not local_t2p_l3563_01dfb641a8_4._state else local_t2p_l3563_01dfb641a8_4.get()
        value_7 = value_6.tag
        value_8 = value_7 != 7
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l3563_01dfb641a8_4._value if not local_t2p_l3563_01dfb641a8_4._state else local_t2p_l3563_01dfb641a8_4.get()
            value_11 = value_10.tag
            value_12 = value_11 != 4
            value_9 = value_12
        if value_9:
            value_13 = local_t2p_l3563_01dfb641a8_4._value if not local_t2p_l3563_01dfb641a8_4._state else local_t2p_l3563_01dfb641a8_4.get()
            value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_boxedPrimitive_363202____c8644fe4b1(state, value_13, True)
            local_t2p_l3563_01dfb641a8_4._value = value_14
            local_t2p_l3563_01dfb641a8_4._state = 0
        else:
            pass
        value_15 = local_t2p_l3563_01dfb641a8_4._value if not local_t2p_l3563_01dfb641a8_4._state else local_t2p_l3563_01dfb641a8_4.get()
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "length", True)
        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_16, True)
        local_t2p_l3564_6062cf8774_17 = value_17
        value_19 = local_t2p_l3564_6062cf8774_17
        value_20 = value_19 < 0.0
        if value_20:
            local_t2p_l3564_6062cf8774_17 = 0.0
        else:
            pass
        value_21 = local_t2p_l3564_6062cf8774_17
        value_22 = value_21 > 9007199254740991.0
        if value_22:
            local_t2p_l3564_6062cf8774_17 = 9007199254740991.0
        else:
            pass
        value_23 = local_t2p_l3562_9e34bd2753_1
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 0.0, True)
        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_24, True)
        local_t2p_l3565_edc7bc94bb_25 = value_25
        value_27 = local_t2p_l3565_edc7bc94bb_25
        value_28 = value_27 < 0.0
        if value_28:
            value_30 = local_t2p_l3564_6062cf8774_17
            value_31 = local_t2p_l3565_edc7bc94bb_25
            value_32 = value_30 + value_31
            value_29 = value_32
        else:
            value_33 = local_t2p_l3565_edc7bc94bb_25
            value_29 = value_33
        local_t2p_l3566_2e9f5dc92c_33 = value_29
        value_35 = local_t2p_l3566_2e9f5dc92c_33
        value_36 = value_35 < 0.0
        value_37 = value_36
        if not value_36:
            value_38 = local_t2p_l3566_2e9f5dc92c_33
            value_39 = local_t2p_l3564_6062cf8774_17
            value_40 = value_38 >= value_39
            value_37 = value_40
        if value_37:
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_41
        else:
            pass
        value_42 = local_t2p_l3563_01dfb641a8_4._value if not local_t2p_l3563_01dfb641a8_4._state else local_t2p_l3563_01dfb641a8_4.get()
        value_43 = local_t2p_l3566_2e9f5dc92c_33
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_42, value_43, True)
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_t2p_static_fn_69688____d3eced280f(state, local_t2p_l3571_8576c99ce4_0, local_t2p_l3572_054189089b_1, local_t2p_l3573_88326ceb44_2, local_t2p_l3574_14e620f517_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_69688____d3eced280f"
    if not _by_value:
        local_t2p_l3571_8576c99ce4_0 = local_t2p_l3571_8576c99ce4_0._value if not local_t2p_l3571_8576c99ce4_0._state else local_t2p_l3571_8576c99ce4_0.get()
        local_t2p_l3572_054189089b_1 = local_t2p_l3572_054189089b_1._value if not local_t2p_l3572_054189089b_1._state else local_t2p_l3572_054189089b_1.get()
        local_t2p_l3573_88326ceb44_2 = local_t2p_l3573_88326ceb44_2._value if not local_t2p_l3573_88326ceb44_2._state else local_t2p_l3573_88326ceb44_2.get()
        local_t2p_l3574_14e620f517_3 = local_t2p_l3574_14e620f517_3._value if not local_t2p_l3574_14e620f517_3._state else local_t2p_l3574_14e620f517_3.get()
    try:
        value_5 = local_t2p_l3571_8576c99ce4_0
        value_6 = local_t2p_l3572_054189089b_1
        value_7 = local_t2p_l3573_88326ceb44_2
        value_8 = local_t2p_l3574_14e620f517_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_9 = value_5.invoke(value_6, value_7, value_8)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_activeErrorFactory_3788___534618f2a2 = False
def fn_t2p_rt_core_ts_activeErrorFactory_3788___534618f2a2(state):
    "Generated function: fn_t2p_rt_core_ts_activeErrorFactory_3788___534618f2a2"
    global _linked_fn_t2p_rt_core_ts_activeErrorFactory_3788___534618f2a2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_activeErrorFactory_3788___534618f2a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_activeErrorFactory_3788___534618f2a2 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_syntaxErrorClassCache_147_ebd8d9bfb1 = False
def fn_t2p_rt_core_ts_syntaxErrorClassCache_147_ebd8d9bfb1(state):
    "Generated function: fn_t2p_rt_core_ts_syntaxErrorClassCache_147_ebd8d9bfb1"
    global _linked_fn_t2p_rt_core_ts_syntaxErrorClassCache_147_ebd8d9bfb1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_syntaxErrorClassCache_147_ebd8d9bfb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_syntaxErrorClassCache_147_ebd8d9bfb1 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_mapClassCache_14906___ini_bc6f6e9f07 = False
def fn_t2p_rt_core_ts_mapClassCache_14906___ini_bc6f6e9f07(state):
    "Generated function: fn_t2p_rt_core_ts_mapClassCache_14906___ini_bc6f6e9f07"
    global _linked_fn_t2p_rt_core_ts_mapClassCache_14906___ini_bc6f6e9f07, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapClassCache_14906___ini_bc6f6e9f07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapClassCache_14906___ini_bc6f6e9f07 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

def fn_t2p_rt_core_ts_nativeAllocators_83630____a0f1f33e64(state):
    "Generated function: fn_t2p_rt_core_ts_nativeAllocators_83630____a0f1f33e64"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_absentStack_106089___init_2f29015dc3 = False
def fn_t2p_rt_core_ts_absentStack_106089___init_2f29015dc3(state):
    "Generated function: fn_t2p_rt_core_ts_absentStack_106089___init_2f29015dc3"
    global _linked_fn_t2p_rt_core_ts_absentStack_106089___init_2f29015dc3, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_absentStack_106089___init_2f29015dc3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_absentStack_106089___init_2f29015dc3 = True
    try:
        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_3 = _Vector([], 0)
        local_t2p_l12_ce5cecb714_3 = _Cell(value_3)
        value_5 = local_t2p_l12_ce5cecb714_3
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ErrorStackSlot_105922____12915f3b74(False, value_1, value_2, value_6)
        local_t2p_l13_7c5e0b83ce_7 = _Cell(value_7)
        value_9 = local_t2p_l13_7c5e0b83ce_7
        value_10 = value_9
        return value_10
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_casedRanges_189385___init_5173c48d1a(state):
    "Generated function: fn_t2p_rt_core_ts_casedRanges_189385___init_5173c48d1a"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l21_5df930dc86_1 = _Cell(value_1)
        value_3 = local_t2p_l21_5df930dc86_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_joiningArrays_198200___in_906370a133(state):
    "Generated function: fn_t2p_rt_core_ts_joiningArrays_198200___in_906370a133"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l23_70c7383ef8_1 = _Cell(value_1)
        value_3 = local_t2p_l23_70c7383ef8_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272702_done___ini_6f9c444a31 = False
def fn_t2p_rt_core_ts_t2p_top_272702_done___ini_6f9c444a31(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272702_done___ini_6f9c444a31"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272702_done___ini_6f9c444a31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272702_done___ini_6f9c444a31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_272702_done___ini_6f9c444a31 = True
    try:
        value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_272702____d2e24887e3(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakMapClassCache_290971__c4ab40f3e5 = False
def fn_t2p_rt_core_ts_weakMapClassCache_290971__c4ab40f3e5(state):
    "Generated function: fn_t2p_rt_core_ts_weakMapClassCache_290971__c4ab40f3e5"
    global _linked_fn_t2p_rt_core_ts_weakMapClassCache_290971__c4ab40f3e5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakMapClassCache_290971__c4ab40f3e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakMapClassCache_290971__c4ab40f3e5 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

def fn_t2p_rt_core_ts_t2p_top_409112_done___ini_2fc1b179b0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409112_done___ini_2fc1b179b0"
    try:
        value_1 = fn_t2p_rt_core_ts_t2p_top_409112____26ae2fe809(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
