# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_jsx_ts_word_4152____1da275f42e(state, local_t2p_l2_2f5406a576_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_jsx_ts_word_4152____1da275f42e"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
    _leaf_result = None
    value_2 = local_t2p_l2_2f5406a576_0
    value_3 = value_2 >= 48.0
    value_4 = value_3
    if value_3:
        value_5 = local_t2p_l2_2f5406a576_0
        value_6 = value_5 <= 57.0
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l2_2f5406a576_0
        value_9 = value_8 >= 65.0
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l2_2f5406a576_0
            value_12 = value_11 <= 90.0
            value_10 = value_12
        value_7 = value_10
    value_13 = value_7
    if not value_7:
        value_14 = local_t2p_l2_2f5406a576_0
        value_15 = value_14 >= 97.0
        value_16 = value_15
        if value_15:
            value_17 = local_t2p_l2_2f5406a576_0
            value_18 = value_17 <= 122.0
            value_16 = value_18
        value_13 = value_16
    value_19 = value_13
    if not value_13:
        value_20 = local_t2p_l2_2f5406a576_0
        value_21 = value_20 == 95.0
        value_19 = value_21
    _leaf_result = value_19
    return _leaf_result

def fn_t2p_rt_jsx_ts_digit_4275____d6a7c32493(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_jsx_ts_digit_4275____d6a7c32493"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
        local_t2p_l4_683efe3e44_1 = local_t2p_l4_683efe3e44_1._value if not local_t2p_l4_683efe3e44_1._state else local_t2p_l4_683efe3e44_1.get()
    try:
        value_3 = local_t2p_l3_4724bf89c3_0
        value_4 = value_3 >= 48.0
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l3_4724bf89c3_0
            value_7 = value_6 <= 57.0
            value_5 = value_7
        if value_5:
            value_8 = local_t2p_l3_4724bf89c3_0
            value_9 = value_8 - 48.0
            return value_9
        else:
            pass
        value_10 = local_t2p_l4_683efe3e44_1
        value_11 = value_10 == 16.0
        value_12 = value_11
        if value_11:
            value_13 = local_t2p_l3_4724bf89c3_0
            value_14 = value_13 >= 65.0
            value_12 = value_14
        value_15 = value_12
        if value_12:
            value_16 = local_t2p_l3_4724bf89c3_0
            value_17 = value_16 <= 70.0
            value_15 = value_17
        if value_15:
            value_18 = local_t2p_l3_4724bf89c3_0
            value_19 = value_18 - 65.0
            value_20 = value_19 + 10.0
            return value_20
        else:
            pass
        value_21 = local_t2p_l4_683efe3e44_1
        value_22 = value_21 == 16.0
        value_23 = value_22
        if value_22:
            value_24 = local_t2p_l3_4724bf89c3_0
            value_25 = value_24 >= 97.0
            value_23 = value_25
        value_26 = value_23
        if value_23:
            value_27 = local_t2p_l3_4724bf89c3_0
            value_28 = value_27 <= 102.0
            value_26 = value_28
        if value_26:
            value_29 = local_t2p_l3_4724bf89c3_0
            value_30 = value_29 - 97.0
            value_31 = value_30 + 10.0
            return value_31
        else:
            pass
        value_32 = -(1.0)
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_jsx_ts_named_4500____594c480915(state, local_t2p_l5_b0cb50bf84_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_jsx_ts_named_4500____594c480915"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
    try:
        local_t2p_l6_67104717c4_1 = 0.0
        while True:
            value_3 = local_t2p_l6_67104717c4_1
            value_4 = state.global_t2p_rt_jsx_ts_entityNames_553____3ae3466f1e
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
                value_11 = state.global_t2p_rt_jsx_ts_entityNames_553____3ae3466f1e
                value_11 = value_11._value if not value_11._state else value_11.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = local_t2p_l6_67104717c4_1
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
                value_17 = local_t2p_l5_b0cb50bf84_0
                value_18 = value_16 == value_17
                if value_18:
                    value_19 = state.global_t2p_rt_jsx_ts_entityValues_2764____4357b20484
                    value_19 = value_19._value if not value_19._state else value_19.get()
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19._value if not value_19._state else value_19.get()
                    value_21 = local_t2p_l6_67104717c4_1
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
                    return value_24
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_25 = local_t2p_l6_67104717c4_1
                value_26 = value_25 + 1.0
                local_t2p_l6_67104717c4_1 = value_26
            except _Continue:
                continue
            except _Break:
                break
        value_27 = -(1.0)
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_jsx_ts_appendScalar_4660____ed7132a75a = False
def fn_t2p_rt_jsx_ts_appendScalar_4660____ed7132a75a(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_jsx_ts_appendScalar_4660____ed7132a75a"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
    global _linked_fn_t2p_rt_jsx_ts_appendScalar_4660____ed7132a75a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_jsx_ts_appendScalar_4660____ed7132a75a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_jsx_ts_appendScalar_4660____ed7132a75a = True
    try:
        value_3 = local_t2p_l8_73d7c64049_1
        value_4 = value_3 < 0.0
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l8_73d7c64049_1
            value_7 = value_6 > 1114111.0
            value_5 = value_7
        if value_5:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: JSX character reference is outside the Unicode range", True)
        else:
            pass
        value_9 = local_t2p_l8_73d7c64049_1
        value_10 = value_9 < 65536.0
        if value_10:
            value_11 = local_t2p_l7_cf2c831fd4_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = local_t2p_l8_73d7c64049_1
            value_14 = value_12.capacity
            try:
                value_12.cells.append(_Cell(value_13))
                value_15 = len(value_12.cells)
                value_12.capacity = value_14 if value_15 <= value_14 else max(value_15, max(1, value_14 * 2))
                if value_12.capacity != value_14:
                    value_12.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            value_16 = local_t2p_l8_73d7c64049_1
            value_17 = value_16 - 65536.0
            local_t2p_l9_48b1474cb7_17 = value_17
            value_19 = local_t2p_l7_cf2c831fd4_0
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = local_t2p_l9_48b1474cb7_17
            value_22 = local_t2p_l9_48b1474cb7_17
            if 1024.0 == 0.0:
                value_23 = float('nan')
            else:
                try:
                    value_23 = math.fmod(value_22, 1024.0)
                except ValueError:
                    value_23 = float('nan')
            value_24 = value_21 - value_23
            if 1024.0 == 0.0:
                value_25 = float('nan') if value_24 == 0.0 or math.isnan(value_24) else math.copysign(float('inf'), value_24 * math.copysign(1.0, 1024.0))
            else:
                value_25 = value_24 / 1024.0
            value_26 = value_25 + 55296.0
            value_27 = value_20.capacity
            try:
                value_20.cells.append(_Cell(value_26))
                value_28 = len(value_20.cells)
                value_20.capacity = value_27 if value_28 <= value_27 else max(value_28, max(1, value_27 * 2))
                if value_20.capacity != value_27:
                    value_20.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_29 = local_t2p_l7_cf2c831fd4_0
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = local_t2p_l9_48b1474cb7_17
            if 1024.0 == 0.0:
                value_32 = float('nan')
            else:
                try:
                    value_32 = math.fmod(value_31, 1024.0)
                except ValueError:
                    value_32 = float('nan')
            value_33 = value_32 + 56320.0
            value_34 = value_30.capacity
            try:
                value_30.cells.append(_Cell(value_33))
                value_35 = len(value_30.cells)
                value_30.capacity = value_34 if value_35 <= value_34 else max(value_35, max(1, value_34 * 2))
                if value_30.capacity != value_34:
                    value_30.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_jsx_ts_decode_5005____ae30918e1b(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, local_t2p_l13_7c5e0b83ce_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_jsx_ts_decode_5005____ae30918e1b"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
        local_t2p_l11_3de17e38ad_1 = local_t2p_l11_3de17e38ad_1._value if not local_t2p_l11_3de17e38ad_1._state else local_t2p_l11_3de17e38ad_1.get()
        local_t2p_l12_ce5cecb714_2 = local_t2p_l12_ce5cecb714_2._value if not local_t2p_l12_ce5cecb714_2._state else local_t2p_l12_ce5cecb714_2.get()
        local_t2p_l13_7c5e0b83ce_3 = local_t2p_l13_7c5e0b83ce_3._value if not local_t2p_l13_7c5e0b83ce_3._state else local_t2p_l13_7c5e0b83ce_3.get()
    try:
        value_5 = local_t2p_l11_3de17e38ad_1
        local_t2p_l14_1e0578a88a_5 = value_5
        while True:
            value_7 = local_t2p_l14_1e0578a88a_5
            value_8 = local_t2p_l12_ce5cecb714_2
            value_9 = value_7 < value_8
            value_10 = value_9
            if not value_10:
                break
            try:
                value_11 = local_t2p_l14_1e0578a88a_5
                value_12 = value_11 + 1.0
                local_t2p_l15_c11a0aeb31_12 = value_12
                value_14 = -(1.0)
                local_t2p_l16_0ee134e0ea_14 = value_14
                value_16 = local_t2p_l10_bfb1783f2d_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l14_1e0578a88a_5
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
                value_22 = value_21 == 38.0
                value_23 = value_22
                if value_22:
                    value_24 = local_t2p_l15_c11a0aeb31_12
                    value_25 = local_t2p_l12_ce5cecb714_2
                    value_26 = value_24 < value_25
                    value_23 = value_26
                if value_23:
                    value_27 = local_t2p_l10_bfb1783f2d_0
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = local_t2p_l15_c11a0aeb31_12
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
                    value_33 = value_32 == 35.0
                    if value_33:
                        value_34 = local_t2p_l15_c11a0aeb31_12
                        value_35 = value_34 + 1.0
                        local_t2p_l15_c11a0aeb31_12 = value_35
                        local_t2p_l17_abcbcd630c_35 = 10.0
                        value_37 = local_t2p_l15_c11a0aeb31_12
                        value_38 = local_t2p_l12_ce5cecb714_2
                        value_39 = value_37 < value_38
                        value_40 = value_39
                        if value_39:
                            value_41 = local_t2p_l10_bfb1783f2d_0
                            if value_41 is None:
                                raise PortableFault(1, None)
                            value_42 = value_41._value if not value_41._state else value_41.get()
                            value_43 = local_t2p_l15_c11a0aeb31_12
                            value_44 = value_43
                            if math.isnan(value_44):
                                value_44 = 0
                            elif math.isinf(value_44):
                                value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                            else:
                                value_44 = int(value_44)
                            value_45 = int(value_44) & ((1 << 64) - 1)
                            if value_45 < 0 or value_45 >= len(value_42.cells):
                                raise PortableFault(1, None)
                            value_46 = value_42.cells[value_45]
                            value_46 = value_46._value if not value_46._state else value_46.get()
                            value_47 = value_46 == 120.0
                            value_40 = value_47
                        if value_40:
                            local_t2p_l17_abcbcd630c_35 = 16.0
                            value_48 = local_t2p_l15_c11a0aeb31_12
                            value_49 = value_48 + 1.0
                            local_t2p_l15_c11a0aeb31_12 = value_49
                        else:
                            pass
                        value_50 = local_t2p_l15_c11a0aeb31_12
                        local_t2p_l18_8601e4b9fd_50 = value_50
                        local_t2p_l19_4c1a73dcb3_51 = 0.0
                        while True:
                            value_53 = local_t2p_l15_c11a0aeb31_12
                            value_54 = local_t2p_l12_ce5cecb714_2
                            value_55 = value_53 < value_54
                            value_56 = value_55
                            if value_55:
                                value_57 = local_t2p_l10_bfb1783f2d_0
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57._value if not value_57._state else value_57.get()
                                value_59 = local_t2p_l15_c11a0aeb31_12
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
                                value_63 = local_t2p_l17_abcbcd630c_35
                                value_64 = fn_t2p_rt_jsx_ts_digit_4275____d6a7c32493(state, value_62, value_63, True)
                                value_65 = value_64 >= 0.0
                                value_56 = value_65
                            value_66 = value_56
                            if not value_66:
                                break
                            try:
                                value_67 = local_t2p_l19_4c1a73dcb3_51
                                value_68 = local_t2p_l17_abcbcd630c_35
                                value_69 = value_67 * value_68
                                value_70 = local_t2p_l10_bfb1783f2d_0
                                if value_70 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_70._value if not value_70._state else value_70.get()
                                value_72 = local_t2p_l15_c11a0aeb31_12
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
                                value_76 = local_t2p_l17_abcbcd630c_35
                                value_77 = fn_t2p_rt_jsx_ts_digit_4275____d6a7c32493(state, value_75, value_76, True)
                                value_78 = value_69 + value_77
                                local_t2p_l19_4c1a73dcb3_51 = value_78
                                value_79 = local_t2p_l15_c11a0aeb31_12
                                value_80 = value_79 + 1.0
                                local_t2p_l15_c11a0aeb31_12 = value_80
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
                        value_81 = local_t2p_l15_c11a0aeb31_12
                        value_82 = local_t2p_l18_8601e4b9fd_50
                        value_83 = value_81 > value_82
                        value_84 = value_83
                        if value_83:
                            value_85 = local_t2p_l15_c11a0aeb31_12
                            value_86 = local_t2p_l12_ce5cecb714_2
                            value_87 = value_85 < value_86
                            value_84 = value_87
                        value_88 = value_84
                        if value_84:
                            value_89 = local_t2p_l10_bfb1783f2d_0
                            if value_89 is None:
                                raise PortableFault(1, None)
                            value_90 = value_89._value if not value_89._state else value_89.get()
                            value_91 = local_t2p_l15_c11a0aeb31_12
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
                            value_95 = value_94 == 59.0
                            value_88 = value_95
                        if value_88:
                            value_96 = local_t2p_l19_4c1a73dcb3_51
                            local_t2p_l16_0ee134e0ea_14 = value_96
                        else:
                            pass
                    else:
                        value_97 = local_t2p_l15_c11a0aeb31_12
                        local_t2p_l20_414de710bd_97 = value_97
                        while True:
                            value_99 = local_t2p_l15_c11a0aeb31_12
                            value_100 = local_t2p_l12_ce5cecb714_2
                            value_101 = value_99 < value_100
                            value_102 = value_101
                            if value_101:
                                value_103 = local_t2p_l10_bfb1783f2d_0
                                if value_103 is None:
                                    raise PortableFault(1, None)
                                value_104 = value_103._value if not value_103._state else value_103.get()
                                value_105 = local_t2p_l15_c11a0aeb31_12
                                value_106 = value_105
                                if math.isnan(value_106):
                                    value_106 = 0
                                elif math.isinf(value_106):
                                    value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                                else:
                                    value_106 = int(value_106)
                                value_107 = int(value_106) & ((1 << 64) - 1)
                                if value_107 < 0 or value_107 >= len(value_104.cells):
                                    raise PortableFault(1, None)
                                value_108 = value_104.cells[value_107]
                                value_108 = value_108._value if not value_108._state else value_108.get()
                                value_109 = fn_t2p_rt_jsx_ts_word_4152____1da275f42e(state, value_108, True)
                                value_102 = value_109
                            value_110 = value_102
                            if not value_110:
                                break
                            try:
                                value_111 = local_t2p_l15_c11a0aeb31_12
                                value_112 = value_111 + 1.0
                                local_t2p_l15_c11a0aeb31_12 = value_112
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
                        value_113 = local_t2p_l15_c11a0aeb31_12
                        value_114 = local_t2p_l20_414de710bd_97
                        value_115 = value_113 > value_114
                        value_116 = value_115
                        if value_115:
                            value_117 = local_t2p_l15_c11a0aeb31_12
                            value_118 = local_t2p_l12_ce5cecb714_2
                            value_119 = value_117 < value_118
                            value_116 = value_119
                        value_120 = value_116
                        if value_116:
                            value_121 = local_t2p_l10_bfb1783f2d_0
                            if value_121 is None:
                                raise PortableFault(1, None)
                            value_122 = value_121._value if not value_121._state else value_121.get()
                            value_123 = local_t2p_l15_c11a0aeb31_12
                            value_124 = value_123
                            if math.isnan(value_124):
                                value_124 = 0
                            elif math.isinf(value_124):
                                value_124 = ((1 << 64) - 1) if value_124 > 0 else 0
                            else:
                                value_124 = int(value_124)
                            value_125 = int(value_124) & ((1 << 64) - 1)
                            if value_125 < 0 or value_125 >= len(value_122.cells):
                                raise PortableFault(1, None)
                            value_126 = value_122.cells[value_125]
                            value_126 = value_126._value if not value_126._state else value_126.get()
                            value_127 = value_126 == 59.0
                            value_120 = value_127
                        if value_120:
                            value_128 = local_t2p_l10_bfb1783f2d_0
                            if value_128 is None:
                                raise PortableFault(1, None)
                            value_129 = value_128._value if not value_128._state else value_128.get()
                            value_130 = local_t2p_l20_414de710bd_97
                            value_131 = value_130
                            if math.isnan(value_131):
                                value_131 = 0
                            elif math.isinf(value_131):
                                value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                            else:
                                value_131 = int(value_131)
                            value_132 = int(value_131) & ((1 << 64) - 1)
                            value_133 = local_t2p_l15_c11a0aeb31_12
                            value_134 = value_133
                            if math.isnan(value_134):
                                value_134 = 0
                            elif math.isinf(value_134):
                                value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                            else:
                                value_134 = int(value_134)
                            value_135 = int(value_134) & ((1 << 64) - 1)
                            if value_132 < 0 or value_135 < value_132 or value_135 > len(value_129.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_136 = bytearray()
                            for value_137 in range(value_132, value_135):
                                value_138 = value_129.cells[value_137]
                                value_138 = value_138._value if not value_138._state else value_138.get()
                                if not (0 <= value_138 <= 65535) or int(value_138) != value_138:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_139 = int(value_138)
                                value_136.append(value_139 & 255)
                                value_136.append(value_139 >> 8)
                            try:
                                value_140 = value_136.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_141 = fn_t2p_rt_jsx_ts_named_4500____594c480915(state, value_140, True)
                            local_t2p_l16_0ee134e0ea_14 = value_141
                        else:
                            pass
                else:
                    pass
                value_142 = local_t2p_l16_0ee134e0ea_14
                value_143 = value_142 >= 0.0
                if value_143:
                    value_144 = local_t2p_l13_7c5e0b83ce_3
                    value_145 = local_t2p_l16_0ee134e0ea_14
                    value_146 = fn_t2p_rt_jsx_ts_appendScalar_4660____ed7132a75a(state, value_144, value_145, True)
                    value_147 = local_t2p_l15_c11a0aeb31_12
                    value_148 = value_147 + 1.0
                    local_t2p_l14_1e0578a88a_5 = value_148
                else:
                    value_149 = local_t2p_l13_7c5e0b83ce_3
                    if value_149 is None:
                        raise PortableFault(1, None)
                    value_150 = value_149._value if not value_149._state else value_149.get()
                    value_151 = local_t2p_l10_bfb1783f2d_0
                    if value_151 is None:
                        raise PortableFault(1, None)
                    value_152 = value_151._value if not value_151._state else value_151.get()
                    value_153 = local_t2p_l14_1e0578a88a_5
                    value_154 = value_153
                    if math.isnan(value_154):
                        value_154 = 0
                    elif math.isinf(value_154):
                        value_154 = ((1 << 64) - 1) if value_154 > 0 else 0
                    else:
                        value_154 = int(value_154)
                    value_155 = int(value_154) & ((1 << 64) - 1)
                    if value_155 < 0 or value_155 >= len(value_152.cells):
                        raise PortableFault(1, None)
                    value_156 = value_152.cells[value_155]
                    value_156 = value_156._value if not value_156._state else value_156.get()
                    value_157 = value_150.capacity
                    try:
                        value_150.cells.append(_Cell(value_156))
                        value_158 = len(value_150.cells)
                        value_150.capacity = value_157 if value_158 <= value_157 else max(value_158, max(1, value_157 * 2))
                        if value_150.capacity != value_157:
                            value_150.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_159 = local_t2p_l14_1e0578a88a_5
                    value_160 = value_159 + 1.0
                    local_t2p_l14_1e0578a88a_5 = value_160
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

def fn_t2p_rt_jsx_ts_lineBreak_5943____e311885797(state, local_t2p_l21_5df930dc86_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_jsx_ts_lineBreak_5943____e311885797"
    if not _by_value:
        local_t2p_l21_5df930dc86_0 = local_t2p_l21_5df930dc86_0._value if not local_t2p_l21_5df930dc86_0._state else local_t2p_l21_5df930dc86_0.get()
    _leaf_result = None
    value_2 = local_t2p_l21_5df930dc86_0
    value_3 = value_2 == 10.0
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l21_5df930dc86_0
        value_6 = value_5 == 13.0
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l21_5df930dc86_0
        value_9 = value_8 == 8232.0
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l21_5df930dc86_0
        value_12 = value_11 == 8233.0
        value_10 = value_12
    _leaf_result = value_10
    return _leaf_result

def fn_t2p_rt_jsx_ts_singleLineSpace_6048____74c4d8c366(state, local_t2p_l22_ac72df1520_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_jsx_ts_singleLineSpace_6048____74c4d8c366"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
    _leaf_result = None
    value_2 = local_t2p_l22_ac72df1520_0
    value_3 = value_2 == 32.0
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l22_ac72df1520_0
        value_6 = value_5 == 9.0
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l22_ac72df1520_0
        value_9 = value_8 == 11.0
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l22_ac72df1520_0
        value_12 = value_11 == 12.0
        value_10 = value_12
    value_13 = value_10
    if not value_10:
        value_14 = local_t2p_l22_ac72df1520_0
        value_15 = value_14 == 160.0
        value_13 = value_15
    value_16 = value_13
    if not value_13:
        value_17 = local_t2p_l22_ac72df1520_0
        value_18 = value_17 == 133.0
        value_16 = value_18
    value_19 = value_16
    if not value_16:
        value_20 = local_t2p_l22_ac72df1520_0
        value_21 = value_20 == 5760.0
        value_19 = value_21
    value_22 = value_19
    if not value_19:
        value_23 = local_t2p_l22_ac72df1520_0
        value_24 = value_23 >= 8192.0
        value_25 = value_24
        if value_24:
            value_26 = local_t2p_l22_ac72df1520_0
            value_27 = value_26 <= 8203.0
            value_25 = value_27
        value_22 = value_25
    value_28 = value_22
    if not value_22:
        value_29 = local_t2p_l22_ac72df1520_0
        value_30 = value_29 == 8239.0
        value_28 = value_30
    value_31 = value_28
    if not value_28:
        value_32 = local_t2p_l22_ac72df1520_0
        value_33 = value_32 == 8287.0
        value_31 = value_33
    value_34 = value_31
    if not value_31:
        value_35 = local_t2p_l22_ac72df1520_0
        value_36 = value_35 == 12288.0
        value_34 = value_36
    value_37 = value_34
    if not value_34:
        value_38 = local_t2p_l22_ac72df1520_0
        value_39 = value_38 == 65279.0
        value_37 = value_39
    _leaf_result = value_37
    return _leaf_result

_linked_fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5 = False
def fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, local_t2p_l23_70c7383ef8_0, _by_value=False):
    "Generated function: fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
    global _linked_fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5 = True
    try:
        value_2 = local_t2p_l23_70c7383ef8_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l24_80c640f929_5 = _Cell(value_5)
        value_7 = local_t2p_l24_80c640f929_5
        value_8 = value_7
        local_t2p_l25_e68f9c066f_8 = value_8
        value_10 = _Vector([], 0)
        local_t2p_l26_3953cfda15_10 = _Cell(value_10)
        value_12 = local_t2p_l26_3953cfda15_10
        value_13 = value_12
        local_t2p_l27_bbe1d21ecf_13 = value_13
        value_15 = local_t2p_l25_e68f9c066f_8
        value_16 = local_t2p_l25_e68f9c066f_8
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = len(value_17.cells)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = float(value_19)
        value_21 = value_20 - 1.0
        value_22 = local_t2p_l27_bbe1d21ecf_13
        value_23 = fn_t2p_rt_jsx_ts_decode_5005____ae30918e1b(state, value_15, 1.0, value_21, value_22, True)
        value_24 = local_t2p_l27_bbe1d21ecf_13
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = 0.0
        if math.isnan(value_26):
            value_26 = 0
        elif math.isinf(value_26):
            value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
        else:
            value_26 = int(value_26)
        value_27 = int(value_26) & ((1 << 64) - 1)
        value_28 = local_t2p_l27_bbe1d21ecf_13
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = len(value_29.cells)
        value_31 = int(value_30) & ((1 << 64) - 1)
        value_32 = float(value_31)
        value_33 = value_32
        if math.isnan(value_33):
            value_33 = 0
        elif math.isinf(value_33):
            value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
        else:
            value_33 = int(value_33)
        value_34 = int(value_33) & ((1 << 64) - 1)
        if value_27 < 0 or value_34 < value_27 or value_34 > len(value_25.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_35 = bytearray()
        for value_36 in range(value_27, value_34):
            value_37 = value_25.cells[value_36]
            value_37 = value_37._value if not value_37._state else value_37.get()
            if not (0 <= value_37 <= 65535) or int(value_37) != value_37:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_38 = int(value_37)
            value_35.append(value_38 & 255)
            value_35.append(value_38 >> 8)
        try:
            value_39 = value_35.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_40 = value_39
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        return value_41
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_jsx_ts_jsJsxText_6672____c2368315df = False
def fn_t2p_rt_jsx_ts_jsJsxText_6672____c2368315df(state, local_t2p_l28_fa5f01525c_0, _by_value=False):
    "Generated function: fn_t2p_rt_jsx_ts_jsJsxText_6672____c2368315df"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
    global _linked_fn_t2p_rt_jsx_ts_jsJsxText_6672____c2368315df, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_jsx_ts_jsJsxText_6672____c2368315df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_jsx_ts_jsJsxText_6672____c2368315df = True
    try:
        value_2 = local_t2p_l28_fa5f01525c_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l29_4c5d1997b2_5 = _Cell(value_5)
        value_7 = local_t2p_l29_4c5d1997b2_5
        value_8 = value_7
        local_t2p_l30_f4b3324412_8 = value_8
        value_10 = _Vector([], 0)
        local_t2p_l31_c45a39a612_10 = _Cell(value_10)
        value_12 = local_t2p_l31_c45a39a612_10
        value_13 = value_12
        local_t2p_l32_adacdc6612_13 = value_13
        local_t2p_l33_2273933e52_14 = False
        local_t2p_l34_ff37ecc8ca_15 = 0.0
        value_17 = -(1.0)
        local_t2p_l35_b2aa569bbd_17 = value_17
        local_t2p_l36_817f2a98e4_18 = 0.0
        while True:
            value_20 = local_t2p_l36_817f2a98e4_18
            value_21 = local_t2p_l30_f4b3324412_8
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = len(value_22.cells)
            value_24 = int(value_23) & ((1 << 64) - 1)
            value_25 = float(value_24)
            value_26 = value_20 < value_25
            value_27 = value_26
            if not value_27:
                break
            try:
                value_28 = local_t2p_l30_f4b3324412_8
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = local_t2p_l36_817f2a98e4_18
                value_31 = value_30
                if math.isnan(value_31):
                    value_31 = 0
                elif math.isinf(value_31):
                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                else:
                    value_31 = int(value_31)
                value_32 = int(value_31) & ((1 << 64) - 1)
                if value_32 < 0 or value_32 >= len(value_29.cells):
                    raise PortableFault(1, None)
                value_33 = value_29.cells[value_32]
                value_33 = value_33._value if not value_33._state else value_33.get()
                local_t2p_l37_91a9f6584d_33 = value_33
                value_35 = local_t2p_l37_91a9f6584d_33
                value_36 = fn_t2p_rt_jsx_ts_lineBreak_5943____e311885797(state, value_35, True)
                if value_36:
                    value_37 = local_t2p_l34_ff37ecc8ca_15
                    value_38 = -(1.0)
                    value_39 = value_37 != value_38
                    value_40 = value_39
                    if value_39:
                        value_41 = local_t2p_l35_b2aa569bbd_17
                        value_42 = -(1.0)
                        value_43 = value_41 != value_42
                        value_40 = value_43
                    if value_40:
                        value_44 = local_t2p_l33_2273933e52_14
                        if value_44:
                            value_45 = local_t2p_l32_adacdc6612_13
                            if value_45 is None:
                                raise PortableFault(1, None)
                            value_46 = value_45._value if not value_45._state else value_45.get()
                            value_47 = value_46.capacity
                            try:
                                value_46.cells.append(_Cell(32.0))
                                value_48 = len(value_46.cells)
                                value_46.capacity = value_47 if value_48 <= value_47 else max(value_48, max(1, value_47 * 2))
                                if value_46.capacity != value_47:
                                    value_46.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        else:
                            pass
                        value_49 = local_t2p_l30_f4b3324412_8
                        value_50 = local_t2p_l34_ff37ecc8ca_15
                        value_51 = local_t2p_l35_b2aa569bbd_17
                        value_52 = value_51 + 1.0
                        value_53 = local_t2p_l32_adacdc6612_13
                        value_54 = fn_t2p_rt_jsx_ts_decode_5005____ae30918e1b(state, value_49, value_50, value_52, value_53, True)
                        local_t2p_l33_2273933e52_14 = True
                    else:
                        pass
                    value_55 = -(1.0)
                    local_t2p_l34_ff37ecc8ca_15 = value_55
                else:
                    value_56 = local_t2p_l37_91a9f6584d_33
                    value_57 = fn_t2p_rt_jsx_ts_singleLineSpace_6048____74c4d8c366(state, value_56, True)
                    value_58 = not (value_57)
                    if value_58:
                        value_59 = local_t2p_l36_817f2a98e4_18
                        local_t2p_l35_b2aa569bbd_17 = value_59
                        value_60 = local_t2p_l34_ff37ecc8ca_15
                        value_61 = -(1.0)
                        value_62 = value_60 == value_61
                        if value_62:
                            value_63 = local_t2p_l36_817f2a98e4_18
                            local_t2p_l34_ff37ecc8ca_15 = value_63
                        else:
                            pass
                    else:
                        pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_64 = local_t2p_l36_817f2a98e4_18
                value_65 = value_64 + 1.0
                local_t2p_l36_817f2a98e4_18 = value_65
            except _Continue:
                continue
            except _Break:
                break
        value_66 = local_t2p_l34_ff37ecc8ca_15
        value_67 = -(1.0)
        value_68 = value_66 != value_67
        if value_68:
            value_69 = local_t2p_l33_2273933e52_14
            if value_69:
                value_70 = local_t2p_l32_adacdc6612_13
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70._value if not value_70._state else value_70.get()
                value_72 = value_71.capacity
                try:
                    value_71.cells.append(_Cell(32.0))
                    value_73 = len(value_71.cells)
                    value_71.capacity = value_72 if value_73 <= value_72 else max(value_73, max(1, value_72 * 2))
                    if value_71.capacity != value_72:
                        value_71.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            else:
                pass
            value_74 = local_t2p_l30_f4b3324412_8
            value_75 = local_t2p_l34_ff37ecc8ca_15
            value_76 = local_t2p_l30_f4b3324412_8
            if value_76 is None:
                raise PortableFault(1, None)
            value_77 = value_76._value if not value_76._state else value_76.get()
            value_78 = len(value_77.cells)
            value_79 = int(value_78) & ((1 << 64) - 1)
            value_80 = float(value_79)
            value_81 = local_t2p_l32_adacdc6612_13
            value_82 = fn_t2p_rt_jsx_ts_decode_5005____ae30918e1b(state, value_74, value_75, value_80, value_81, True)
            local_t2p_l33_2273933e52_14 = True
        else:
            pass
        value_83 = local_t2p_l33_2273933e52_14
        if value_83:
            value_85 = local_t2p_l32_adacdc6612_13
            if value_85 is None:
                raise PortableFault(1, None)
            value_86 = value_85._value if not value_85._state else value_85.get()
            value_87 = 0.0
            if math.isnan(value_87):
                value_87 = 0
            elif math.isinf(value_87):
                value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
            else:
                value_87 = int(value_87)
            value_88 = int(value_87) & ((1 << 64) - 1)
            value_89 = local_t2p_l32_adacdc6612_13
            if value_89 is None:
                raise PortableFault(1, None)
            value_90 = value_89._value if not value_89._state else value_89.get()
            value_91 = len(value_90.cells)
            value_92 = int(value_91) & ((1 << 64) - 1)
            value_93 = float(value_92)
            value_94 = value_93
            if math.isnan(value_94):
                value_94 = 0
            elif math.isinf(value_94):
                value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
            else:
                value_94 = int(value_94)
            value_95 = int(value_94) & ((1 << 64) - 1)
            if value_88 < 0 or value_95 < value_88 or value_95 > len(value_86.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_96 = bytearray()
            for value_97 in range(value_88, value_95):
                value_98 = value_86.cells[value_97]
                value_98 = value_98._value if not value_98._state else value_98.get()
                if not (0 <= value_98 <= 65535) or int(value_98) != value_98:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_99 = int(value_98)
                value_96.append(value_99 & 255)
                value_96.append(value_99 >> 8)
            try:
                value_100 = value_96.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_101 = value_100
            value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
            value_84 = value_102
        else:
            value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_84 = value_103
        return value_84
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
        local_t2p_l39_f5e4bdac94_1 = local_t2p_l39_f5e4bdac94_1._value if not local_t2p_l39_f5e4bdac94_1._state else local_t2p_l39_f5e4bdac94_1.get()
    try:
        value_3 = local_t2p_l39_f5e4bdac94_1
        value_4 = fn_t2p_rt_jsx_ts_jsJsxText_6672____c2368315df(state, value_3, True)
        local_t2p_l40_8779ef86a9_4 = value_4
        value_6 = local_t2p_l40_8779ef86a9_4
        value_7 = value_6.tag
        value_8 = value_7 != 0
        if value_8:
            value_9 = local_t2p_l38_1ba6fabe56_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = local_t2p_l40_8779ef86a9_4
            value_12 = value_10.capacity
            try:
                value_10.cells.append(_Cell(value_11))
                value_13 = len(value_10.cells)
                value_10.capacity = value_12 if value_13 <= value_12 else max(value_13, max(1, value_12 * 2))
                if value_10.capacity != value_12:
                    value_10.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_jsx_ts_entityNames_553___initiali_935751f928(state):
    "Generated function: fn_t2p_rt_jsx_ts_entityNames_553___initiali_935751f928"
    try:
        value_1 = [_Cell(item) for item in ("AElig", "Aacute", "Acirc", "Agrave", "Alpha", "Aring", "Atilde", "Auml", "Beta", "Ccedil", "Chi", "Dagger", "Delta", "ETH", "Eacute", "Ecirc", "Egrave", "Epsilon", "Eta", "Euml", "Gamma", "Iacute", "Icirc", "Igrave", "Iota", "Iuml", "Kappa", "Lambda", "Mu", "Ntilde", "Nu", "OElig", "Oacute", "Ocirc", "Ograve", "Omega", "Omicron", "Oslash", "Otilde", "Ouml", "Phi", "Pi", "Prime", "Psi", "Rho", "Scaron", "Sigma", "THORN", "Tau", "Theta", "Uacute", "Ucirc", "Ugrave", "Upsilon", "Uuml", "Xi", "Yacute", "Yuml", "Zeta", "aacute", "acirc", "acute", "aelig", "agrave", "alefsym", "alpha", "amp", "and", "ang", "apos", "aring", "asymp", "atilde", "auml", "bdquo", "beta", "brvbar", "bull", "cap", "ccedil", "cedil", "cent", "chi", "circ", "clubs", "cong", "copy", "crarr", "cup", "curren", "dArr", "dagger", "darr", "deg", "delta", "diams", "divide", "eacute", "ecirc", "egrave", "empty", "emsp", "ensp", "epsilon", "equiv", "eta", "eth", "euml", "euro", "exist", "fnof", "forall", "frac12", "frac14", "frac34", "frasl", "gamma", "ge", "gt", "hArr", "harr", "hearts", "hellip", "iacute", "icirc", "iexcl", "igrave", "image", "infin", "int", "iota", "iquest", "isin", "iuml", "kappa", "lArr", "lambda", "lang", "laquo", "larr", "lceil", "ldquo", "le", "lfloor", "lowast", "loz", "lrm", "lsaquo", "lsquo", "lt", "macr", "mdash", "micro", "middot", "minus", "mu", "nabla", "nbsp", "ndash", "ne", "ni", "not", "notin", "nsub", "ntilde", "nu", "oacute", "ocirc", "oelig", "ograve", "oline", "omega", "omicron", "oplus", "or", "ordf", "ordm", "oslash", "otilde", "otimes", "ouml", "para", "part", "permil", "perp", "phi", "pi", "piv", "plusmn", "pound", "prime", "prod", "prop", "psi", "quot", "rArr", "radic", "rang", "raquo", "rarr", "rceil", "rdquo", "real", "reg", "rfloor", "rho", "rlm", "rsaquo", "rsquo", "sbquo", "scaron", "sdot", "sect", "shy", "sigma", "sigmaf", "sim", "spades", "sub", "sube", "sum", "sup", "sup1", "sup2", "sup3", "supe", "szlig", "tau", "there4", "theta", "thetasym", "thinsp", "thorn", "tilde", "times", "trade", "uArr", "uacute", "uarr", "ucirc", "ugrave", "uml", "upsih", "upsilon", "uuml", "weierp", "xi", "yacute", "yen", "yuml", "zeta", "zwj", "zwnj",)]
        value_2 = _Vector(value_1, 253)
        local_t2p_l0_f2d30b3280_2 = _Cell(value_2)
        value_4 = local_t2p_l0_f2d30b3280_2
        value_5 = value_4
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_jsx_ts_entityValues_2764___initia_9f59772407(state):
    "Generated function: fn_t2p_rt_jsx_ts_entityValues_2764___initia_9f59772407"
    try:
        value_1 = [_Cell(item) for item in (198.0, 193.0, 194.0, 192.0, 913.0, 197.0, 195.0, 196.0, 914.0, 199.0, 935.0, 8225.0, 916.0, 208.0, 201.0, 202.0, 200.0, 917.0, 919.0, 203.0, 915.0, 205.0, 206.0, 204.0, 921.0, 207.0, 922.0, 923.0, 924.0, 209.0, 925.0, 338.0, 211.0, 212.0, 210.0, 937.0, 927.0, 216.0, 213.0, 214.0, 934.0, 928.0, 8243.0, 936.0, 929.0, 352.0, 931.0, 222.0, 932.0, 920.0, 218.0, 219.0, 217.0, 933.0, 220.0, 926.0, 221.0, 376.0, 918.0, 225.0, 226.0, 180.0, 230.0, 224.0, 8501.0, 945.0, 38.0, 8743.0, 8736.0, 39.0, 229.0, 8776.0, 227.0, 228.0, 8222.0, 946.0, 166.0, 8226.0, 8745.0, 231.0, 184.0, 162.0, 967.0, 710.0, 9827.0, 8773.0, 169.0, 8629.0, 8746.0, 164.0, 8659.0, 8224.0, 8595.0, 176.0, 948.0, 9830.0, 247.0, 233.0, 234.0, 232.0, 8709.0, 8195.0, 8194.0, 949.0, 8801.0, 951.0, 240.0, 235.0, 8364.0, 8707.0, 402.0, 8704.0, 189.0, 188.0, 190.0, 8260.0, 947.0, 8805.0, 62.0, 8660.0, 8596.0, 9829.0, 8230.0, 237.0, 238.0, 161.0, 236.0, 8465.0, 8734.0, 8747.0, 953.0, 191.0, 8712.0, 239.0, 954.0, 8656.0, 955.0, 9001.0, 171.0, 8592.0, 8968.0, 8220.0, 8804.0, 8970.0, 8727.0, 9674.0, 8206.0, 8249.0, 8216.0, 60.0, 175.0, 8212.0, 181.0, 183.0, 8722.0, 956.0, 8711.0, 160.0, 8211.0, 8800.0, 8715.0, 172.0, 8713.0, 8836.0, 241.0, 957.0, 243.0, 244.0, 339.0, 242.0, 8254.0, 969.0, 959.0, 8853.0, 8744.0, 170.0, 186.0, 248.0, 245.0, 8855.0, 246.0, 182.0, 8706.0, 8240.0, 8869.0, 966.0, 960.0, 982.0, 177.0, 163.0, 8242.0, 8719.0, 8733.0, 968.0, 34.0, 8658.0, 8730.0, 9002.0, 187.0, 8594.0, 8969.0, 8221.0, 8476.0, 174.0, 8971.0, 961.0, 8207.0, 8250.0, 8217.0, 8218.0, 353.0, 8901.0, 167.0, 173.0, 963.0, 962.0, 8764.0, 9824.0, 8834.0, 8838.0, 8721.0, 8835.0, 185.0, 178.0, 179.0, 8839.0, 223.0, 964.0, 8756.0, 952.0, 977.0, 8201.0, 254.0, 732.0, 215.0, 8482.0, 8657.0, 250.0, 8593.0, 251.0, 249.0, 168.0, 978.0, 965.0, 252.0, 8472.0, 958.0, 253.0, 165.0, 255.0, 950.0, 8205.0, 8204.0,)]
        value_2 = _Vector(value_1, 253)
        local_t2p_l1_135d58562b_2 = _Cell(value_2)
        value_4 = local_t2p_l1_135d58562b_2
        value_5 = value_4
        return value_5
        return None
    except _Return as returned:
        return returned.value
