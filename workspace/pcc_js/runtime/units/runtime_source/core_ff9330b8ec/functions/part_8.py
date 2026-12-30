# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff = False
def fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, local_t2p_l317_421895d534_0, local_t2p_l318_9016ab678c_1, local_t2p_l319_55f9447d0a_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff"
    if not _by_value:
        local_t2p_l317_421895d534_0 = local_t2p_l317_421895d534_0._value if not local_t2p_l317_421895d534_0._state else local_t2p_l317_421895d534_0.get()
        local_t2p_l318_9016ab678c_1 = local_t2p_l318_9016ab678c_1._value if not local_t2p_l318_9016ab678c_1._state else local_t2p_l318_9016ab678c_1.get()
        local_t2p_l319_55f9447d0a_2 = local_t2p_l319_55f9447d0a_2._value if not local_t2p_l319_55f9447d0a_2._state else local_t2p_l319_55f9447d0a_2.get()
    global _linked_fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff = True
    try:
        value_4 = local_t2p_l317_421895d534_0
        value_5 = local_t2p_l318_9016ab678c_1
        value_6 = local_t2p_l319_55f9447d0a_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetMode_44858____bcef6bff40(state, value_4, value_5, value_6, True, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, local_t2p_l340_8671252379_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf"
    if not _by_value:
        local_t2p_l340_8671252379_0 = local_t2p_l340_8671252379_0._value if not local_t2p_l340_8671252379_0._state else local_t2p_l340_8671252379_0.get()
    try:
        value_2 = local_t2p_l340_8671252379_0
        value_3 = len(value_2)
        value_4 = int(value_3) & ((1 << 64) - 1)
        value_5 = float(value_4)
        local_t2p_l341_e05c5baa67_5 = value_5
        value_7 = local_t2p_l341_e05c5baa67_5
        value_8 = value_7 == 0.0
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l341_e05c5baa67_5
            value_11 = value_10 > 10.0
            value_9 = value_11
        if value_9:
            value_12 = -(1.0)
            return value_12
        else:
            pass
        value_13 = local_t2p_l340_8671252379_0
        value_14 = value_13.encode('utf-16-le')
        def value_15(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_16 = value_15(value_14)
        local_t2p_l342_b343c6b969_16 = _Cell(value_16)
        value_18 = local_t2p_l342_b343c6b969_16
        value_19 = value_18
        local_t2p_l343_a5205c3b57_19 = value_19
        value_21 = local_t2p_l343_a5205c3b57_19
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = len(value_22.cells)
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = float(value_24)
        value_26 = local_t2p_l341_e05c5baa67_5
        value_27 = value_25 != value_26
        value_28 = value_27
        if not value_27:
            value_29 = local_t2p_l341_e05c5baa67_5
            value_30 = value_29 > 1.0
            value_31 = value_30
            if value_30:
                value_32 = local_t2p_l343_a5205c3b57_19
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = 0.0
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_33.cells):
                    raise PortableFault(1, None)
                value_36 = value_33.cells[value_35]
                value_36 = value_36._value if not value_36._state else value_36.get()
                value_37 = value_36 == 48.0
                value_31 = value_37
            value_28 = value_31
        if value_28:
            value_38 = -(1.0)
            return value_38
        else:
            pass
        local_t2p_l344_14dfc5db96_38 = 0.0
        local_t2p_l345_3f7dd99a61_39 = 0.0
        while True:
            value_41 = local_t2p_l345_3f7dd99a61_39
            value_42 = local_t2p_l341_e05c5baa67_5
            value_43 = value_41 < value_42
            value_44 = value_43
            if not value_44:
                break
            try:
                value_45 = local_t2p_l343_a5205c3b57_19
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = local_t2p_l345_3f7dd99a61_39
                value_48 = value_47
                if math.isnan(value_48):
                    value_48 = 0
                elif math.isinf(value_48):
                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                else:
                    value_48 = int(value_48)
                value_49 = int(value_48) & ((1 << 64) - 1)
                if value_49 < 0 or value_49 >= len(value_46.cells):
                    raise PortableFault(1, None)
                value_50 = value_46.cells[value_49]
                value_50 = value_50._value if not value_50._state else value_50.get()
                value_51 = value_50 - 48.0
                local_t2p_l346_6915abd1f2_51 = value_51
                value_53 = local_t2p_l346_6915abd1f2_51
                value_54 = value_53 < 0.0
                value_55 = value_54
                if not value_54:
                    value_56 = local_t2p_l346_6915abd1f2_51
                    value_57 = value_56 > 9.0
                    value_55 = value_57
                if value_55:
                    value_58 = -(1.0)
                    return value_58
                else:
                    pass
                value_59 = local_t2p_l344_14dfc5db96_38
                value_60 = value_59 * 10.0
                value_61 = local_t2p_l346_6915abd1f2_51
                value_62 = value_60 + value_61
                local_t2p_l344_14dfc5db96_38 = value_62
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_63 = local_t2p_l345_3f7dd99a61_39
                value_64 = value_63 + 1.0
                local_t2p_l345_3f7dd99a61_39 = value_64
            except _Continue:
                continue
            except _Break:
                break
        value_65 = local_t2p_l344_14dfc5db96_38
        value_66 = value_65 < 4294967295.0
        if value_66:
            value_68 = local_t2p_l344_14dfc5db96_38
            value_67 = value_68
        else:
            value_69 = -(1.0)
            value_67 = value_69
        return value_67
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsArraySetLength_59556____a2bf1b8afb = False
def fn_t2p_rt_core_ts_jsArraySetLength_59556____a2bf1b8afb(state, local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArraySetLength_59556____a2bf1b8afb"
    if not _by_value:
        local_t2p_l435_db9aa165d2_0 = local_t2p_l435_db9aa165d2_0._value if not local_t2p_l435_db9aa165d2_0._state else local_t2p_l435_db9aa165d2_0.get()
        local_t2p_l436_f9299e6a57_1 = local_t2p_l436_f9299e6a57_1._value if not local_t2p_l436_f9299e6a57_1._state else local_t2p_l436_f9299e6a57_1.get()
    global _linked_fn_t2p_rt_core_ts_jsArraySetLength_59556____a2bf1b8afb, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_jsArraySetLength_59556____a2bf1b8afb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_jsArraySetLength_59556____a2bf1b8afb = True
    try:
        value_3 = local_t2p_l435_db9aa165d2_0
        value_4 = local_t2p_l436_f9299e6a57_1
        value_5 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArraySetLengthMode_5966_33432a0f78(state, value_3, value_4, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayStoreDescriptor_6152_f333db5d5c = False
def fn_t2p_rt_core_ts_arrayStoreDescriptor_6152_f333db5d5c(state, local_t2p_l457_5c93c63624_0, local_t2p_l458_738c2d6f83_1, local_t2p_l459_f025a8fe43_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_arrayStoreDescriptor_6152_f333db5d5c"
    if not _by_value:
        local_t2p_l457_5c93c63624_0 = local_t2p_l457_5c93c63624_0._value if not local_t2p_l457_5c93c63624_0._state else local_t2p_l457_5c93c63624_0.get()
        local_t2p_l458_738c2d6f83_1 = local_t2p_l458_738c2d6f83_1._value if not local_t2p_l458_738c2d6f83_1._state else local_t2p_l458_738c2d6f83_1.get()
        local_t2p_l459_f025a8fe43_2 = local_t2p_l459_f025a8fe43_2._value if not local_t2p_l459_f025a8fe43_2._state else local_t2p_l459_f025a8fe43_2.get()
    global _linked_fn_t2p_rt_core_ts_arrayStoreDescriptor_6152_f333db5d5c, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayStoreDescriptor_6152_f333db5d5c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayStoreDescriptor_6152_f333db5d5c = True
    try:
        value_4 = local_t2p_l457_5c93c63624_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
        value_7 = _storage._copy_f170232bf178d6(value_6, False)
        local_t2p_l460_9b507ad7c4_7 = value_7
        value_9 = local_t2p_l460_9b507ad7c4_7
        value_10 = _storage._read_tag_f170232bf178d6(value_9, None)
        value_11 = value_10 != 3
        if value_11:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing array descriptor storage", True)
            return None
        else:
            pass
        value_13 = local_t2p_l458_738c2d6f83_1
        value_14 = local_t2p_l460_9b507ad7c4_7
        if value_14.tag != 3:
            raise PortableFault(1, None)
        value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = len(value_16.cells)
        value_18 = int(value_17) & ((1 << 64) - 1)
        value_19 = float(value_18)
        value_20 = value_13 < value_19
        value_21 = value_20
        if value_20:
            value_22 = local_t2p_l460_9b507ad7c4_7
            if value_22.tag != 3:
                raise PortableFault(1, None)
            value_23 = (value_22._payload[1] if type(value_22._payload) is tuple else value_22._payload[1].get())
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = local_t2p_l458_738c2d6f83_1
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
            value_21 = value_28
        local_t2p_l461_2459c399db_28 = value_21
        value_30 = local_t2p_l459_f025a8fe43_2
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
        value_33 = not (value_32)
        value_34 = value_33
        if value_33:
            value_35 = local_t2p_l459_f025a8fe43_2
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[5].get() if value_36._addressed & (1 << 5) else value_36._fields[5])
            value_34 = value_37
        value_38 = value_34
        if value_34:
            value_39 = local_t2p_l459_f025a8fe43_2
            if value_39 is None:
                raise PortableFault(1, None)
            value_40 = value_39._value if not value_39._state else value_39.get()
            value_41 = (value_40._fields[6].get() if value_40._addressed & (1 << 6) else value_40._fields[6])
            value_42 = local_t2p_l460_9b507ad7c4_7
            if value_42.tag != 3:
                raise PortableFault(1, None)
            value_43 = (value_42._payload[2] if type(value_42._payload) is tuple else value_42._payload[2].get())
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
            value_46 = not (value_45)
            value_47 = value_41 == value_46
            value_38 = value_47
        value_48 = value_38
        if value_38:
            value_49 = local_t2p_l459_f025a8fe43_2
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_51 = (value_50._fields[7].get() if value_50._addressed & (1 << 7) else value_50._fields[7])
            value_52 = local_t2p_l460_9b507ad7c4_7
            if value_52.tag != 3:
                raise PortableFault(1, None)
            value_53 = (value_52._payload[2] if type(value_52._payload) is tuple else value_52._payload[2].get())
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_55 = (value_54._fields[3].get() if value_54._addressed & (1 << 3) else value_54._fields[3])
            value_56 = not (value_55)
            value_57 = value_51 == value_56
            value_48 = value_57
        local_t2p_l462_8dbc4a143e_57 = value_48
        value_59 = local_t2p_l461_2459c399db_28
        value_60 = value_59
        if value_59:
            value_61 = local_t2p_l462_8dbc4a143e_57
            value_60 = value_61
        if value_60:
            value_62 = None
            try:
                value_64 = local_t2p_l460_9b507ad7c4_7
                if value_64.tag != 3:
                    raise PortableFault(1, None)
                value_65 = (value_64._payload[0] if type(value_64._payload) is tuple else value_64._payload[0].get())
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65._value if not value_65._state else value_65.get()
                value_63 = value_66
            except PortableFault as value_67:
                value_62 = value_67
                value_63 = None
            value_68 = local_t2p_l458_738c2d6f83_1
            value_69 = value_68
            if math.isnan(value_69):
                value_69 = 0
            elif math.isinf(value_69):
                value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
            else:
                value_69 = int(value_69)
            value_70 = int(value_69) & ((1 << 64) - 1)
            value_71 = local_t2p_l459_f025a8fe43_2
            if value_71 is None:
                raise PortableFault(1, None)
            value_72 = value_71._value if not value_71._state else value_71.get()
            value_73 = (value_72._fields[1].get() if value_72._addressed & (1 << 1) else value_72._fields[1])
            if value_62 is not None:
                raise value_62
            if value_70 < 0 or value_70 >= len(value_63.cells):
                raise PortableFault(1, None)
            value_63.cells[value_70].value = value_73
        else:
            value_74 = local_t2p_l462_8dbc4a143e_57
            value_75 = value_74
            if value_74:
                value_76 = local_t2p_l458_738c2d6f83_1
                value_77 = local_t2p_l460_9b507ad7c4_7
                if value_77.tag != 3:
                    raise PortableFault(1, None)
                value_78 = (value_77._payload[0] if type(value_77._payload) is tuple else value_77._payload[0].get())
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78._value if not value_78._state else value_78.get()
                value_80 = len(value_79.cells)
                value_81 = int(value_80) & ((1 << 64) - 1)
                value_82 = float(value_81)
                value_83 = value_76 <= value_82
                value_75 = value_83
            value_84 = value_75
            if value_75:
                value_85 = local_t2p_l457_5c93c63624_0
                value_86 = local_t2p_l458_738c2d6f83_1
                local_t2p_l463_04970c883d_86 = value_86
                value_88 = local_t2p_l463_04970c883d_86
                value_89 = value_88 == 0.0
                if value_89:
                    value_90 = "0"
                else:
                    value_91 = local_t2p_l463_04970c883d_86
                    value_92 = _t2p_float_text(value_91, 64, "Decimal")
                    value_90 = value_92
                value_93 = value_90
                value_94 = "" + value_93
                value_95 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_85, value_94, True)
                value_96 = value_95 < 0.0
                value_84 = value_96
            if value_84:
                value_97 = local_t2p_l458_738c2d6f83_1
                value_98 = local_t2p_l460_9b507ad7c4_7
                if value_98.tag != 3:
                    raise PortableFault(1, None)
                value_99 = (value_98._payload[0] if type(value_98._payload) is tuple else value_98._payload[0].get())
                if value_99 is None:
                    raise PortableFault(1, None)
                value_100 = value_99._value if not value_99._state else value_99.get()
                value_101 = len(value_100.cells)
                value_102 = int(value_101) & ((1 << 64) - 1)
                value_103 = float(value_102)
                value_104 = value_97 == value_103
                if value_104:
                    value_105 = local_t2p_l460_9b507ad7c4_7
                    if value_105.tag != 3:
                        raise PortableFault(1, None)
                    value_106 = (value_105._payload[0] if type(value_105._payload) is tuple else value_105._payload[0].get())
                    if value_106 is None:
                        raise PortableFault(1, None)
                    value_107 = value_106._value if not value_106._state else value_106.get()
                    value_108 = local_t2p_l459_f025a8fe43_2
                    if value_108 is None:
                        raise PortableFault(1, None)
                    value_109 = value_108._value if not value_108._state else value_108.get()
                    value_110 = (value_109._fields[1].get() if value_109._addressed & (1 << 1) else value_109._fields[1])
                    value_111 = value_107.capacity
                    try:
                        value_107.cells.append(_Cell(value_110))
                        value_112 = len(value_107.cells)
                        value_107.capacity = value_111 if value_112 <= value_111 else max(value_112, max(1, value_111 * 2))
                        if value_107.capacity != value_111:
                            value_107.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_113 = local_t2p_l460_9b507ad7c4_7
                    if value_113.tag != 3:
                        raise PortableFault(1, None)
                    value_114 = (value_113._payload[1] if type(value_113._payload) is tuple else value_113._payload[1].get())
                    if value_114 is None:
                        raise PortableFault(1, None)
                    value_115 = value_114._value if not value_114._state else value_114.get()
                    value_116 = value_115.capacity
                    try:
                        value_115.cells.append(_Cell(True))
                        value_117 = len(value_115.cells)
                        value_115.capacity = value_116 if value_117 <= value_116 else max(value_117, max(1, value_116 * 2))
                        if value_115.capacity != value_116:
                            value_115.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_118 = None
                    try:
                        value_120 = local_t2p_l460_9b507ad7c4_7
                        if value_120.tag != 3:
                            raise PortableFault(1, None)
                        value_121 = (value_120._payload[0] if type(value_120._payload) is tuple else value_120._payload[0].get())
                        if value_121 is None:
                            raise PortableFault(1, None)
                        value_122 = value_121._value if not value_121._state else value_121.get()
                        value_119 = value_122
                    except PortableFault as value_123:
                        value_118 = value_123
                        value_119 = None
                    value_124 = local_t2p_l458_738c2d6f83_1
                    value_125 = value_124
                    if math.isnan(value_125):
                        value_125 = 0
                    elif math.isinf(value_125):
                        value_125 = ((1 << 64) - 1) if value_125 > 0 else 0
                    else:
                        value_125 = int(value_125)
                    value_126 = int(value_125) & ((1 << 64) - 1)
                    value_127 = local_t2p_l459_f025a8fe43_2
                    if value_127 is None:
                        raise PortableFault(1, None)
                    value_128 = value_127._value if not value_127._state else value_127.get()
                    value_129 = (value_128._fields[1].get() if value_128._addressed & (1 << 1) else value_128._fields[1])
                    if value_118 is not None:
                        raise value_118
                    if value_126 < 0 or value_126 >= len(value_119.cells):
                        raise PortableFault(1, None)
                    value_119.cells[value_126].value = value_129
                    value_130 = None
                    try:
                        value_132 = local_t2p_l460_9b507ad7c4_7
                        if value_132.tag != 3:
                            raise PortableFault(1, None)
                        value_133 = (value_132._payload[1] if type(value_132._payload) is tuple else value_132._payload[1].get())
                        if value_133 is None:
                            raise PortableFault(1, None)
                        value_134 = value_133._value if not value_133._state else value_133.get()
                        value_131 = value_134
                    except PortableFault as value_135:
                        value_130 = value_135
                        value_131 = None
                    value_136 = local_t2p_l458_738c2d6f83_1
                    value_137 = value_136
                    if math.isnan(value_137):
                        value_137 = 0
                    elif math.isinf(value_137):
                        value_137 = ((1 << 64) - 1) if value_137 > 0 else 0
                    else:
                        value_137 = int(value_137)
                    value_138 = int(value_137) & ((1 << 64) - 1)
                    if value_130 is not None:
                        raise value_130
                    if value_138 < 0 or value_138 >= len(value_131.cells):
                        raise PortableFault(1, None)
                    value_131.cells[value_138].value = True
            else:
                value_139 = local_t2p_l461_2459c399db_28
                if value_139:
                    value_140 = None
                    try:
                        value_142 = local_t2p_l460_9b507ad7c4_7
                        if value_142.tag != 3:
                            raise PortableFault(1, None)
                        value_143 = (value_142._payload[1] if type(value_142._payload) is tuple else value_142._payload[1].get())
                        if value_143 is None:
                            raise PortableFault(1, None)
                        value_144 = value_143._value if not value_143._state else value_143.get()
                        value_141 = value_144
                    except PortableFault as value_145:
                        value_140 = value_145
                        value_141 = None
                    value_146 = local_t2p_l458_738c2d6f83_1
                    value_147 = value_146
                    if math.isnan(value_147):
                        value_147 = 0
                    elif math.isinf(value_147):
                        value_147 = ((1 << 64) - 1) if value_147 > 0 else 0
                    else:
                        value_147 = int(value_147)
                    value_148 = int(value_147) & ((1 << 64) - 1)
                    if value_140 is not None:
                        raise value_140
                    if value_148 < 0 or value_148 >= len(value_141.cells):
                        raise PortableFault(1, None)
                    value_141.cells[value_148].value = False
                    value_149 = None
                    try:
                        value_151 = local_t2p_l460_9b507ad7c4_7
                        if value_151.tag != 3:
                            raise PortableFault(1, None)
                        value_152 = (value_151._payload[0] if type(value_151._payload) is tuple else value_151._payload[0].get())
                        if value_152 is None:
                            raise PortableFault(1, None)
                        value_153 = value_152._value if not value_152._state else value_152.get()
                        value_150 = value_153
                    except PortableFault as value_154:
                        value_149 = value_154
                        value_150 = None
                    value_155 = local_t2p_l458_738c2d6f83_1
                    value_156 = value_155
                    if math.isnan(value_156):
                        value_156 = 0
                    elif math.isinf(value_156):
                        value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                    else:
                        value_156 = int(value_156)
                    value_157 = int(value_156) & ((1 << 64) - 1)
                    value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    if value_149 is not None:
                        raise value_149
                    if value_157 < 0 or value_157 >= len(value_150.cells):
                        raise PortableFault(1, None)
                    value_150.cells[value_157].value = value_158
                else:
                    pass
                value_159 = local_t2p_l457_5c93c63624_0
                value_160 = local_t2p_l458_738c2d6f83_1
                local_t2p_l464_06b95a23fa_160 = value_160
                value_162 = local_t2p_l464_06b95a23fa_160
                value_163 = value_162 == 0.0
                if value_163:
                    value_164 = "0"
                else:
                    value_165 = local_t2p_l464_06b95a23fa_160
                    value_166 = _t2p_float_text(value_165, 64, "Decimal")
                    value_164 = value_166
                value_167 = value_164
                value_168 = "" + value_167
                value_169 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_159, value_168, True)
                local_t2p_l465_674f3ec0aa_169 = value_169
                value_171 = local_t2p_l465_674f3ec0aa_169
                value_172 = value_171 < 0.0
                if value_172:
                    value_173 = local_t2p_l457_5c93c63624_0
                    if value_173 is None:
                        raise PortableFault(1, None)
                    value_174 = value_173._value if not value_173._state else value_173.get()
                    value_175 = (value_174._fields[3].get() if value_174._addressed & (1 << 3) else value_174._fields[3])
                    if value_175 is None:
                        raise PortableFault(1, None)
                    value_176 = value_175._value if not value_175._state else value_175.get()
                    value_177 = local_t2p_l459_f025a8fe43_2
                    value_178 = value_176.capacity
                    try:
                        value_176.cells.append(_Cell(value_177))
                        value_179 = len(value_176.cells)
                        value_176.capacity = value_178 if value_179 <= value_178 else max(value_179, max(1, value_178 * 2))
                        if value_176.capacity != value_178:
                            value_176.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_180 = None
                    try:
                        value_182 = local_t2p_l457_5c93c63624_0
                        if value_182 is None:
                            raise PortableFault(1, None)
                        value_183 = value_182._value if not value_182._state else value_182.get()
                        value_184 = (value_183._fields[3].get() if value_183._addressed & (1 << 3) else value_183._fields[3])
                        if value_184 is None:
                            raise PortableFault(1, None)
                        value_185 = value_184._value if not value_184._state else value_184.get()
                        value_181 = value_185
                    except PortableFault as value_186:
                        value_180 = value_186
                        value_181 = None
                    value_187 = local_t2p_l465_674f3ec0aa_169
                    value_188 = value_187
                    if math.isnan(value_188):
                        value_188 = 0
                    elif math.isinf(value_188):
                        value_188 = ((1 << 64) - 1) if value_188 > 0 else 0
                    else:
                        value_188 = int(value_188)
                    value_189 = int(value_188) & ((1 << 64) - 1)
                    value_190 = local_t2p_l459_f025a8fe43_2
                    if value_180 is not None:
                        raise value_180
                    if value_189 < 0 or value_189 >= len(value_181.cells):
                        raise PortableFault(1, None)
                    value_181.cells[value_189].value = value_190
                value_191 = None
                try:
                    value_193 = local_t2p_l460_9b507ad7c4_7
                    if value_193.tag != 3:
                        raise PortableFault(1, None)
                    value_194 = (value_193._payload[2] if type(value_193._payload) is tuple else value_193._payload[2].get())
                    if value_194 is None:
                        raise PortableFault(1, None)
                    value_195 = value_194._value if not value_194._state else value_194.get()
                    value_192 = value_195
                except PortableFault as value_196:
                    value_191 = value_196
                    value_192 = None
                if value_191 is not None:
                    raise value_191
                value_192._cell(1).value = False
        value_197 = local_t2p_l458_738c2d6f83_1
        value_198 = local_t2p_l460_9b507ad7c4_7
        if value_198.tag != 3:
            raise PortableFault(1, None)
        value_199 = (value_198._payload[2] if type(value_198._payload) is tuple else value_198._payload[2].get())
        if value_199 is None:
            raise PortableFault(1, None)
        value_200 = value_199._value if not value_199._state else value_199.get()
        value_201 = (value_200._fields[0].get() if value_200._addressed & (1 << 0) else value_200._fields[0])
        value_202 = value_197 >= value_201
        if value_202:
            value_203 = None
            try:
                value_205 = local_t2p_l460_9b507ad7c4_7
                if value_205.tag != 3:
                    raise PortableFault(1, None)
                value_206 = (value_205._payload[2] if type(value_205._payload) is tuple else value_205._payload[2].get())
                if value_206 is None:
                    raise PortableFault(1, None)
                value_207 = value_206._value if not value_206._state else value_206.get()
                value_204 = value_207
            except PortableFault as value_208:
                value_203 = value_208
                value_204 = None
            value_209 = local_t2p_l458_738c2d6f83_1
            value_210 = value_209 + 1.0
            if value_203 is not None:
                raise value_203
            value_204._cell(0).value = value_210
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb = False
def fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, local_t2p_l508_c00033ee7a_0, local_t2p_l509_30ff9f5cf5_1, local_t2p_l510_f728cb540b_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb"
    if not _by_value:
        local_t2p_l508_c00033ee7a_0 = local_t2p_l508_c00033ee7a_0._value if not local_t2p_l508_c00033ee7a_0._state else local_t2p_l508_c00033ee7a_0.get()
        local_t2p_l509_30ff9f5cf5_1 = local_t2p_l509_30ff9f5cf5_1._value if not local_t2p_l509_30ff9f5cf5_1._state else local_t2p_l509_30ff9f5cf5_1.get()
        local_t2p_l510_f728cb540b_2 = local_t2p_l510_f728cb540b_2._value if not local_t2p_l510_f728cb540b_2._state else local_t2p_l510_f728cb540b_2.get()
    global _linked_fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb = True
    try:
        value_4 = local_t2p_l508_c00033ee7a_0
        value_5 = local_t2p_l510_f728cb540b_2
        value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, value_4, value_5, True)
        local_t2p_l511_fda375da5f_6 = value_6
        value_8 = local_t2p_l511_fda375da5f_6
        value_9 = value_8.tag
        value_10 = value_9 == 7
        if value_10:
            value_11 = local_t2p_l511_fda375da5f_6
            if value_11.tag != 7:
                raise PortableFault(1, None)
            value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
            value_13 = local_t2p_l509_30ff9f5cf5_1
            value_14 = value_13
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
            value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_12, "length", value_15, False, False, True, True)
        else:
            pass
        value_17 = local_t2p_l511_fda375da5f_6
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__87dbf44289 = False
def fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__87dbf44289(state, local_t2p_l512_06d1e42187_0, local_t2p_l513_e75f8ec5d5_1, local_t2p_l514_a1b60fd3d9_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__87dbf44289"
    if not _by_value:
        local_t2p_l512_06d1e42187_0 = local_t2p_l512_06d1e42187_0._value if not local_t2p_l512_06d1e42187_0._state else local_t2p_l512_06d1e42187_0.get()
        local_t2p_l513_e75f8ec5d5_1 = local_t2p_l513_e75f8ec5d5_1._value if not local_t2p_l513_e75f8ec5d5_1._state else local_t2p_l513_e75f8ec5d5_1.get()
        local_t2p_l514_a1b60fd3d9_2 = local_t2p_l514_a1b60fd3d9_2._value if not local_t2p_l514_a1b60fd3d9_2._state else local_t2p_l514_a1b60fd3d9_2.get()
    global _linked_fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__87dbf44289, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__87dbf44289:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__87dbf44289 = True
    try:
        value_4 = local_t2p_l512_06d1e42187_0
        value_5 = local_t2p_l513_e75f8ec5d5_1
        def value_6():
            def invoke(argument0, argument1):
                return unit_232313f05355.fn_t2p_rt_core_ts_functionPrototypeCall_684_c402c576cc(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_6()
            return _Function(unit_232313f05355.fn_t2p_rt_core_ts_functionPrototypeCall_684_c402c576cc, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_functionPrototypeCall_684_c402c576cc), (state, ))
        value_7 = value_6()
        value_8 = fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, value_4, value_5, value_7, True)
        local_t2p_l515_5a7553e71f_8 = value_8
        value_10 = local_t2p_l515_5a7553e71f_8
        value_11 = value_10.tag
        value_12 = value_11 == 7
        if value_12:
            value_13 = None
            try:
                value_15 = local_t2p_l515_5a7553e71f_8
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
            value_19 = local_t2p_l512_06d1e42187_0
            value_20 = value_19
            value_21 = local_t2p_l514_a1b60fd3d9_2
            value_22 = _Cell(value_21)
            value_23 = local_t2p_l515_5a7553e71f_8
            value_24 = _Cell(value_23)
            def value_25(capture0, capture1):
                def invoke(argument2, argument3):
                    return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_static_fn_69688____d3eced280f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                def clone():
                    value_26 = capture0._value if not capture0._state else capture0.get()
                    value_27 = value_26.clone() if value_26 is not None else None
                    value_28 = _Cell(value_27)
                    value_29 = capture1._value if not capture1._state else capture1.get()
                    value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                    value_31 = _Cell(value_30)
                    return value_25(value_28, value_31)
                return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_static_fn_69688____d3eced280f, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_static_fn_69688____d3eced280f), (state, capture0, capture1,))
            value_32 = value_25(value_22, value_24)
            value_33 = value_32
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, (value_20, value_33,))
            if value_13 is not None:
                raise value_13
            value_14._cell(6).value = _storage._store_f170232bf178d6(value_14._cell(6).value, value_34)
        else:
            pass
        value_35 = local_t2p_l515_5a7553e71f_8
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2 = False
def fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, local_t2p_l550_f2642d36b1_0, local_t2p_l551_4aa9d21e64_1, local_t2p_l552_26016538c9_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2"
    if not _by_value:
        local_t2p_l550_f2642d36b1_0 = local_t2p_l550_f2642d36b1_0._value if not local_t2p_l550_f2642d36b1_0._state else local_t2p_l550_f2642d36b1_0.get()
        local_t2p_l551_4aa9d21e64_1 = local_t2p_l551_4aa9d21e64_1._value if not local_t2p_l551_4aa9d21e64_1._state else local_t2p_l551_4aa9d21e64_1.get()
        local_t2p_l552_26016538c9_2 = local_t2p_l552_26016538c9_2._value if not local_t2p_l552_26016538c9_2._state else local_t2p_l552_26016538c9_2.get()
    global _linked_fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2 = True
    try:
        value_4 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_8f5497e958
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = value_4
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_5,))
        value_7 = local_t2p_l550_f2642d36b1_0
        value_8 = value_7
        value_9 = local_t2p_l552_26016538c9_2
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(7, (value_8, value_10,))
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_6, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_13,))
        local_t2p_l553_2a47907632_14 = value_14
        value_16 = local_t2p_l553_2a47907632_14
        if value_16.tag != 7:
            raise PortableFault(1, None)
        value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
        value_18 = local_t2p_l550_f2642d36b1_0
        value_19 = local_t2p_l551_4aa9d21e64_1
        value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_17, value_18, value_19, True)
        value_21 = local_t2p_l553_2a47907632_14
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e = False
def fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e(state, local_t2p_l611_023b6f0a0f_0, local_t2p_l612_762577214f_1, local_t2p_l613_d8b1291d46_2, local_t2p_l614_a15f3c9119_3):
    "Generated function: fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e"
    global _linked_fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e = True
    try:
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: source generator iterator execution is not translated yet", True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce = False
def fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, local_t2p_l698_842daee19c_0, local_t2p_l699_7be156771c_1, local_t2p_l700_7aaa304b72_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce"
    if not _by_value:
        local_t2p_l698_842daee19c_0 = local_t2p_l698_842daee19c_0._value if not local_t2p_l698_842daee19c_0._state else local_t2p_l698_842daee19c_0.get()
        local_t2p_l699_7be156771c_1 = local_t2p_l699_7be156771c_1._value if not local_t2p_l699_7be156771c_1._state else local_t2p_l699_7be156771c_1.get()
        local_t2p_l700_7aaa304b72_2 = local_t2p_l700_7aaa304b72_2._value if not local_t2p_l700_7aaa304b72_2._state else local_t2p_l700_7aaa304b72_2.get()
    global _linked_fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce = True
    try:
        value_4 = local_t2p_l698_842daee19c_0
        value_5 = local_t2p_l699_7be156771c_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, value_5, True)
        value_7 = local_t2p_l698_842daee19c_0
        value_8 = local_t2p_l699_7be156771c_1
        value_9 = local_t2p_l700_7aaa304b72_2
        value_10 = fn_t2p_rt_core_ts_jsCallMember_91577____d48b081a7d(state, value_6, value_7, value_8, value_9, True)
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsCallMember_91577____d48b081a7d = False
def fn_t2p_rt_core_ts_jsCallMember_91577____d48b081a7d(state, local_t2p_l701_5f794eb7c4_0, local_t2p_l702_aeca9e656a_1, local_t2p_l703_80f3c30de0_2, local_t2p_l704_98633b8250_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsCallMember_91577____d48b081a7d"
    if not _by_value:
        local_t2p_l701_5f794eb7c4_0 = local_t2p_l701_5f794eb7c4_0._value if not local_t2p_l701_5f794eb7c4_0._state else local_t2p_l701_5f794eb7c4_0.get()
        local_t2p_l702_aeca9e656a_1 = local_t2p_l702_aeca9e656a_1._value if not local_t2p_l702_aeca9e656a_1._state else local_t2p_l702_aeca9e656a_1.get()
        local_t2p_l703_80f3c30de0_2 = local_t2p_l703_80f3c30de0_2._value if not local_t2p_l703_80f3c30de0_2._state else local_t2p_l703_80f3c30de0_2.get()
        local_t2p_l704_98633b8250_3 = local_t2p_l704_98633b8250_3._value if not local_t2p_l704_98633b8250_3._state else local_t2p_l704_98633b8250_3.get()
    global _linked_fn_t2p_rt_core_ts_jsCallMember_91577____d48b081a7d, unit_8bbb157562b1, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsCallMember_91577____d48b081a7d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsCallMember_91577____d48b081a7d = True
    try:
        value_5 = local_t2p_l701_5f794eb7c4_0
        value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_5, True)
        value_7 = not (value_6)
        if value_7:
            value_8 = local_t2p_l703_80f3c30de0_2
            value_9 = value_8 + " is not a function"
            value_10 = "" + value_9
            value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_10, True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l701_5f794eb7c4_0
        value_13 = local_t2p_l702_aeca9e656a_1
        value_14 = local_t2p_l704_98633b8250_3
        value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_12, value_13, value_14, True)
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_superConstructValue_98612_99a231c1e8 = False
def fn_t2p_rt_core_ts_superConstructValue_98612_99a231c1e8(state, local_t2p_l762_958dc011ef_0, local_t2p_l763_8a8c0ae1d2_1, local_t2p_l764_cc48d4c60a_2, local_t2p_l765_375e29e749_3, local_t2p_l766_b9767ceb6a_4, local_t2p_l767_4e0b331f2b_5, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_superConstructValue_98612_99a231c1e8"
    if not _by_value:
        local_t2p_l762_958dc011ef_0 = local_t2p_l762_958dc011ef_0._value if not local_t2p_l762_958dc011ef_0._state else local_t2p_l762_958dc011ef_0.get()
        local_t2p_l763_8a8c0ae1d2_1 = local_t2p_l763_8a8c0ae1d2_1._value if not local_t2p_l763_8a8c0ae1d2_1._state else local_t2p_l763_8a8c0ae1d2_1.get()
        local_t2p_l764_cc48d4c60a_2 = local_t2p_l764_cc48d4c60a_2._value if not local_t2p_l764_cc48d4c60a_2._state else local_t2p_l764_cc48d4c60a_2.get()
        local_t2p_l765_375e29e749_3 = local_t2p_l765_375e29e749_3._value if not local_t2p_l765_375e29e749_3._state else local_t2p_l765_375e29e749_3.get()
        local_t2p_l766_b9767ceb6a_4 = local_t2p_l766_b9767ceb6a_4._value if not local_t2p_l766_b9767ceb6a_4._state else local_t2p_l766_b9767ceb6a_4.get()
        local_t2p_l767_4e0b331f2b_5 = local_t2p_l767_4e0b331f2b_5._value if not local_t2p_l767_4e0b331f2b_5._state else local_t2p_l767_4e0b331f2b_5.get()
    global _linked_fn_t2p_rt_core_ts_superConstructValue_98612_99a231c1e8, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_superConstructValue_98612_99a231c1e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_superConstructValue_98612_99a231c1e8 = True
    try:
        value_7 = local_t2p_l762_958dc011ef_0
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_requireConstructBody_9305_ce9b454a20(state, value_7, True)
        value_9 = local_t2p_l765_375e29e749_3
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1(state, value_9, True)
        value_11 = local_t2p_l762_958dc011ef_0
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1(state, value_11, True)
        value_13 = local_t2p_l762_958dc011ef_0
        value_14 = value_13.tag
        value_15 = value_14 == 7
        if value_15:
            value_16 = local_t2p_l762_958dc011ef_0
            if value_16.tag != 7:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[6].get() if value_18._addressed & (1 << 6) else value_18._fields[6])
            value_20 = _storage._copy_f170232bf178d6(value_19, False)
            local_t2p_l768_78a200b398_20 = value_20
            value_22 = local_t2p_l768_78a200b398_20
            value_23 = _storage._read_tag_f170232bf178d6(value_22, None)
            value_24 = value_23 == 11
            if value_24:
                value_25 = local_t2p_l768_78a200b398_20
                if value_25.tag != 11:
                    raise PortableFault(1, None)
                value_26 = (value_25._payload[1] if type(value_25._payload) is tuple else value_25._payload[1].get())
                value_27 = local_t2p_l763_8a8c0ae1d2_1
                value_28 = local_t2p_l764_cc48d4c60a_2
                value_29 = local_t2p_l766_b9767ceb6a_4
                if value_26 is None:
                    raise PortableFault(1, None)
                value_30 = value_26.invoke(value_27, value_28, value_29)
                local_t2p_l769_9461ad846f_30 = value_30
                value_32 = local_t2p_l769_9461ad846f_30
                value_33 = value_32.tag
                value_34 = value_33 == 7
                if value_34:
                    value_36 = local_t2p_l769_9461ad846f_30
                    value_35 = value_36
                else:
                    value_37 = local_t2p_l763_8a8c0ae1d2_1
                    value_35 = value_37
                return value_35
            else:
                pass
            value_38 = local_t2p_l768_78a200b398_20
            value_39 = _storage._read_tag_f170232bf178d6(value_38, None)
            value_40 = value_39 == 10
            if value_40:
                value_41 = local_t2p_l768_78a200b398_20
                if value_41.tag != 10:
                    raise PortableFault(1, None)
                value_42 = (value_41._payload[2] if type(value_41._payload) is tuple else value_41._payload[2].get())
                value_43 = local_t2p_l763_8a8c0ae1d2_1
                value_44 = local_t2p_l764_cc48d4c60a_2
                if value_42 is None:
                    raise PortableFault(1, None)
                value_45 = value_42.invoke(value_43, value_44)
                local_t2p_l770_844ab64cac_45 = value_45
                value_47 = local_t2p_l770_844ab64cac_45
                value_48 = value_47.tag
                value_49 = value_48 == 7
                if value_49:
                    value_51 = local_t2p_l770_844ab64cac_45
                    value_50 = value_51
                else:
                    value_52 = local_t2p_l763_8a8c0ae1d2_1
                    value_50 = value_52
                return value_50
            else:
                pass
            value_53 = local_t2p_l768_78a200b398_20
            value_54 = _storage._read_tag_f170232bf178d6(value_53, None)
            value_55 = value_54 == 5
            if value_55:
                value_56 = local_t2p_l768_78a200b398_20
                if value_56.tag != 5:
                    raise PortableFault(1, None)
                value_57 = (value_56._payload[2] if type(value_56._payload) is tuple else value_56._payload[2].get())
                value_58 = not (value_57)
                if value_58:
                    value_59 = local_t2p_l768_78a200b398_20
                    if value_59.tag != 5:
                        raise PortableFault(1, None)
                    value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
                    value_61 = "Super constructor " + value_60
                    value_62 = value_61 + " of anonymous class is not a constructor"
                    value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_62, True)
                    value_64 = local_t2p_l763_8a8c0ae1d2_1
                    return value_64
                else:
                    pass
                value_65 = local_t2p_l767_4e0b331f2b_5
                value_66 = not (value_65)
                value_67 = value_66
                if value_66:
                    value_68 = local_t2p_l763_8a8c0ae1d2_1
                    value_69 = value_68.tag
                    value_70 = value_69 != 7
                    value_71 = value_70
                    if not value_70:
                        value_72 = local_t2p_l765_375e29e749_3
                        value_73 = value_72.tag
                        value_74 = value_73 != 7
                        value_71 = value_74
                    value_75 = value_71
                    if not value_71:
                        value_76 = local_t2p_l763_8a8c0ae1d2_1
                        if value_76.tag != 7:
                            raise PortableFault(1, None)
                        value_77 = (value_76._payload[0] if type(value_76._payload) is tuple else value_76._payload[0].get())
                        value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_77, True)
                        value_79 = local_t2p_l765_375e29e749_3
                        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_79, "prototype", True)
                        value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_78, value_80, True)
                        value_82 = not (value_81)
                        value_75 = value_82
                    value_67 = value_75
                if value_67:
                    value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: source function super construction under a further subclass needs its original newTarget", True)
                    return value_83
                else:
                    pass
                value_84 = local_t2p_l768_78a200b398_20
                if value_84.tag != 5:
                    raise PortableFault(1, None)
                value_85 = (value_84._payload[1] if type(value_84._payload) is tuple else value_84._payload[1].get())
                value_86 = local_t2p_l762_958dc011ef_0
                value_87 = local_t2p_l766_b9767ceb6a_4
                value_88 = local_t2p_l763_8a8c0ae1d2_1
                value_89 = local_t2p_l764_cc48d4c60a_2
                if value_85 is None:
                    raise PortableFault(1, None)
                value_90 = value_85.invoke(value_86, value_87, value_88, value_89)
                local_t2p_l771_ef86241590_90 = value_90
                value_92 = local_t2p_l771_ef86241590_90
                value_93 = value_92.tag
                value_94 = value_93 == 7
                if value_94:
                    value_96 = local_t2p_l771_ef86241590_90
                    value_95 = value_96
                else:
                    value_97 = local_t2p_l763_8a8c0ae1d2_1
                    value_95 = value_97
                return value_95
            else:
                pass
            value_98 = local_t2p_l768_78a200b398_20
            value_99 = _storage._read_tag_f170232bf178d6(value_98, None)
            value_100 = value_99 == 6
            if value_100:
                value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: function super construction needs its derived receiver/newTarget protocol", True)
                return value_101
            else:
                pass
            value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: this superclass needs its original construct/newTarget protocol", True)
            return value_102
        else:
            pass
        value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: nonconstructible superclass invocation needs its original diagnostic", True)
        return value_103
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf = False
def fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, local_t2p_l774_f1bfee5ad1_0, local_t2p_l775_706758f197_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf"
    if not _by_value:
        local_t2p_l774_f1bfee5ad1_0 = local_t2p_l774_f1bfee5ad1_0._value if not local_t2p_l774_f1bfee5ad1_0._state else local_t2p_l774_f1bfee5ad1_0.get()
        local_t2p_l775_706758f197_1 = local_t2p_l775_706758f197_1._value if not local_t2p_l775_706758f197_1._state else local_t2p_l775_706758f197_1.get()
    global _linked_fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf, unit_232313f05355, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf = True
    try:
        value_3 = local_t2p_l775_706758f197_1
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Right-hand side of 'instanceof' is not an object", True)
            return False
        else:
            pass
        value_7 = local_t2p_l775_706758f197_1
        value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "hasInstance", True)
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_7, value_8, True)
        local_t2p_l776_8a3d472d54_9 = value_9
        value_11 = local_t2p_l776_8a3d472d54_9
        value_12 = value_11.tag
        value_13 = value_12 != 0
        value_14 = value_13
        if value_13:
            value_15 = local_t2p_l776_8a3d472d54_9
            value_16 = value_15.tag
            value_17 = value_16 != 1
            value_14 = value_17
        if value_14:
            value_18 = local_t2p_l776_8a3d472d54_9
            value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_18, True)
            value_20 = local_t2p_l776_8a3d472d54_9
            value_21 = local_t2p_l775_706758f197_1
            value_22 = local_t2p_l774_f1bfee5ad1_0
            value_23 = _Cell(value_22)
            value_24 = _Vector([value_23], 1)
            local_t2p_l777_73013fae5a_24 = _Cell(value_24)
            value_26 = local_t2p_l777_73013fae5a_24
            value_27 = value_26
            value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_20, value_21, value_27, True)
            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
            return value_29
        else:
            pass
        value_30 = local_t2p_l774_f1bfee5ad1_0
        value_31 = local_t2p_l775_706758f197_1
        value_32 = unit_232313f05355.fn_t2p_rt_core_ts_ordinaryInstanceOf_101376_f49750cc91(state, value_30, value_31, True)
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c = False
def fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c(state):
    "Generated function: fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c"
    global _linked_fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c = True
    try:
        value_1 = state.global_t2p_rt_core_ts_suppressedErrorConstructo_843d9daa24
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_static_fn_112249____155000cc8d(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_static_fn_112249____155000cc8d, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_static_fn_112249____155000cc8d), (state, ))
            value_5 = value_4()
            def value_6():
                def invoke(argument0, argument1):
                    return unit_a3f5c78ce292.fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_6()
                return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07), (state, ))
            value_7 = value_6()
            value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, "SuppressedError", 3.0, value_5, value_7, True)
            local_t2p_l857_d26d744a14_8 = value_8
            value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
            value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "prototype", True)
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
            value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_11, value_12, True)
            local_t2p_l858_b94bc366e1_13 = value_13
            value_15 = local_t2p_l858_b94bc366e1_13
            value_16 = local_t2p_l857_d26d744a14_8
            value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_15, "constructor", value_16, False, True, True, True)
            value_18 = local_t2p_l858_b94bc366e1_13
            value_19 = "SuppressedError"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_18, "name", value_20, False, True, True, True)
            value_22 = local_t2p_l858_b94bc366e1_13
            value_23 = ""
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_22, "message", value_24, False, True, True, True)
            value_26 = local_t2p_l857_d26d744a14_8
            value_27 = value_26.tag
            value_28 = value_27 == 7
            if value_28:
                value_29 = None
                try:
                    value_31 = local_t2p_l857_d26d744a14_8
                    if value_31.tag != 7:
                        raise PortableFault(1, None)
                    value_32 = (value_31._payload[0] if type(value_31._payload) is tuple else value_31._payload[0].get())
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_30 = value_33
                except PortableFault as value_34:
                    value_29 = value_34
                    value_30 = None
                value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                if value_29 is not None:
                    raise value_29
                value_30._cell(0).value = value_35
                value_36 = local_t2p_l857_d26d744a14_8
                if value_36.tag != 7:
                    raise PortableFault(1, None)
                value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
                value_38 = local_t2p_l858_b94bc366e1_13
                value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_38, True)
                value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_37, "prototype", value_39, False, False, False, True)
            else:
                pass
            value_41 = local_t2p_l857_d26d744a14_8
            state.global_t2p_rt_core_ts_suppressedErrorConstructo_843d9daa24.value = value_41
        else:
            pass
        value_42 = state.global_t2p_rt_core_ts_suppressedErrorConstructo_843d9daa24
        value_42 = value_42._value if not value_42._state else value_42.get()
        return value_42
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521 = False
def fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, local_t2p_l988_22dce53925_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521"
    if not _by_value:
        local_t2p_l988_22dce53925_0 = local_t2p_l988_22dce53925_0._value if not local_t2p_l988_22dce53925_0._state else local_t2p_l988_22dce53925_0.get()
    global _linked_fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521 = True
    try:
        value_2 = local_t2p_l988_22dce53925_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l988_22dce53925_0
            if value_6.tag != 7:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
            value_10 = _storage._read_tag_f170232bf178d6(value_9, None)
            value_11 = value_10 == 1
            value_5 = value_11
        if value_5:
            value_12 = local_t2p_l988_22dce53925_0
            value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09(state, value_12, True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l988_22dce53925_0
        value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0(state, value_14, False, True)
        local_t2p_l989_7163d6439f_15 = value_15
        value_17 = _Vector([], 0)
        local_t2p_l990_71e5d6f3a1_17 = _Cell(value_17)
        value_19 = local_t2p_l990_71e5d6f3a1_17
        value_20 = value_19
        local_t2p_l991_c63456b38a_20 = value_20
        local_t2p_l992_84ffb169fd_21 = 0.0
        while True:
            value_23 = local_t2p_l992_84ffb169fd_21
            value_24 = local_t2p_l989_7163d6439f_15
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
                value_31 = local_t2p_l991_c63456b38a_20
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l989_7163d6439f_15
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = local_t2p_l992_84ffb169fd_21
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
                value_39 = value_38
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                value_41 = value_32.capacity
                try:
                    value_32.cells.append(_Cell(value_40))
                    value_42 = len(value_32.cells)
                    value_32.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                    if value_32.capacity != value_41:
                        value_32.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_43 = local_t2p_l992_84ffb169fd_21
                value_44 = value_43 + 1.0
                local_t2p_l992_84ffb169fd_21 = value_44
            except _Continue:
                continue
            except _Break:
                break
        value_45 = local_t2p_l988_22dce53925_0
        value_46 = value_45.tag
        value_47 = value_46 == 7
        if value_47:
            local_t2p_l993_41c02d6681_47 = 0.0
            while True:
                value_49 = local_t2p_l993_41c02d6681_47
                value_50 = local_t2p_l988_22dce53925_0
                if value_50.tag != 7:
                    raise PortableFault(1, None)
                value_51 = (value_50._payload[0] if type(value_50._payload) is tuple else value_50._payload[0].get())
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51._value if not value_51._state else value_51.get()
                value_53 = (value_52._fields[3].get() if value_52._addressed & (1 << 3) else value_52._fields[3])
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53._value if not value_53._state else value_53.get()
                value_55 = len(value_54.cells)
                value_56 = int(value_55) & ((1 << 64) - 1)
                value_57 = float(value_56)
                value_58 = value_49 < value_57
                value_59 = value_58
                if not value_59:
                    break
                try:
                    value_60 = local_t2p_l988_22dce53925_0
                    if value_60.tag != 7:
                        raise PortableFault(1, None)
                    value_61 = (value_60._payload[0] if type(value_60._payload) is tuple else value_60._payload[0].get())
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61._value if not value_61._state else value_61.get()
                    value_63 = (value_62._fields[3].get() if value_62._addressed & (1 << 3) else value_62._fields[3])
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63._value if not value_63._state else value_63.get()
                    value_65 = local_t2p_l993_41c02d6681_47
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
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68._value if not value_68._state else value_68.get()
                    value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                    local_t2p_l994_e408dcbc06_70 = value_70
                    value_72 = local_t2p_l994_e408dcbc06_70
                    value_73 = value_72.tag
                    value_74 = value_73 == 6
                    if value_74:
                        value_75 = local_t2p_l991_c63456b38a_20
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75._value if not value_75._state else value_75.get()
                        value_77 = local_t2p_l994_e408dcbc06_70
                        value_78 = value_76.capacity
                        try:
                            value_76.cells.append(_Cell(value_77))
                            value_79 = len(value_76.cells)
                            value_76.capacity = value_78 if value_79 <= value_78 else max(value_79, max(1, value_78 * 2))
                            if value_76.capacity != value_78:
                                value_76.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_80 = local_t2p_l993_41c02d6681_47
                    value_81 = value_80 + 1.0
                    local_t2p_l993_41c02d6681_47 = value_81
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_82 = local_t2p_l991_c63456b38a_20
        return value_82
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7 = False
def fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7(state, local_t2p_l1031_6529ea265b_0, local_t2p_l1032_ef2c76b35d_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7"
    if not _by_value:
        local_t2p_l1031_6529ea265b_0 = local_t2p_l1031_6529ea265b_0._value if not local_t2p_l1031_6529ea265b_0._state else local_t2p_l1031_6529ea265b_0.get()
    global _linked_fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7 = True
    try:
        value_3 = local_t2p_l1031_6529ea265b_0
        value_4 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_booleanValue_135510____990a6a93ee(state, value_3, "toString", True)
        local_t2p_l1033_2226c52d3e_4 = value_4
        value_6 = local_t2p_l1033_2226c52d3e_4
        value_7 = value_6.tag
        value_8 = value_7 == 2
        if value_8:
            value_10 = local_t2p_l1033_2226c52d3e_4
            if value_10.tag != 2:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            if value_11:
                value_12 = "true"
            else:
                value_12 = "false"
            value_13 = value_12
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
            value_9 = value_14
        else:
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_9 = value_15
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178 = False
def fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178(state, local_t2p_l1040_4a3a623d6b_0, local_t2p_l1041_ac7d1b4b58_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178"
    if not _by_value:
        local_t2p_l1040_4a3a623d6b_0 = local_t2p_l1040_4a3a623d6b_0._value if not local_t2p_l1040_4a3a623d6b_0._state else local_t2p_l1040_4a3a623d6b_0.get()
        local_t2p_l1041_ac7d1b4b58_1 = local_t2p_l1041_ac7d1b4b58_1._value if not local_t2p_l1041_ac7d1b4b58_1._state else local_t2p_l1041_ac7d1b4b58_1.get()
    global _linked_fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178 = True
    try:
        value_3 = local_t2p_l1040_4a3a623d6b_0
        value_4 = value_3.tag
        value_5 = value_4 == 3
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l1041_ac7d1b4b58_1
            value_8 = value_7.tag
            value_9 = value_8 == 3
            value_6 = value_9
        if value_6:
            value_10 = local_t2p_l1040_4a3a623d6b_0
            if value_10.tag != 3:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            value_12 = local_t2p_l1041_ac7d1b4b58_1
            if value_12.tag != 3:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            value_14 = value_11 == value_13
            value_15 = value_14
            if not value_14:
                value_16 = local_t2p_l1040_4a3a623d6b_0
                if value_16.tag != 3:
                    raise PortableFault(1, None)
                value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
                value_18 = local_t2p_l1040_4a3a623d6b_0
                if value_18.tag != 3:
                    raise PortableFault(1, None)
                value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
                value_20 = value_17 != value_19
                value_21 = value_20
                if value_20:
                    value_22 = local_t2p_l1041_ac7d1b4b58_1
                    if value_22.tag != 3:
                        raise PortableFault(1, None)
                    value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
                    value_24 = local_t2p_l1041_ac7d1b4b58_1
                    if value_24.tag != 3:
                        raise PortableFault(1, None)
                    value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
                    value_26 = value_23 != value_25
                    value_21 = value_26
                value_15 = value_21
            return value_15
        else:
            pass
        value_27 = local_t2p_l1040_4a3a623d6b_0
        value_28 = local_t2p_l1041_ac7d1b4b58_1
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPrimitiveEqual_116942___1296138085(state, value_27, value_28, True)
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a = False
def fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a(state, local_t2p_l1073_d3f4cd62d8_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a"
    if not _by_value:
        local_t2p_l1073_d3f4cd62d8_0 = local_t2p_l1073_d3f4cd62d8_0._value if not local_t2p_l1073_d3f4cd62d8_0._state else local_t2p_l1073_d3f4cd62d8_0.get()
    global _linked_fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a, unit_4d89f1d7a209, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a = True
    try:
        value_2 = local_t2p_l1073_d3f4cd62d8_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l1074_a84142884e_5 = _Cell(value_5)
        value_7 = local_t2p_l1074_a84142884e_5
        value_8 = value_7
        local_t2p_l1075_ffeb29e619_8 = value_8
        local_t2p_l1076_f52cbb6b74_9 = 0.0
        value_11 = local_t2p_l1075_ffeb29e619_8
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = len(value_12.cells)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        local_t2p_l1077_62f6da52b6_15 = value_15
        while True:
            value_17 = local_t2p_l1076_f52cbb6b74_9
            value_18 = local_t2p_l1077_62f6da52b6_15
            value_19 = value_17 < value_18
            value_20 = value_19
            if value_19:
                value_21 = local_t2p_l1075_ffeb29e619_8
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l1076_f52cbb6b74_9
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
                value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_26, True)
                value_20 = value_27
            value_28 = value_20
            if not value_28:
                break
            try:
                value_29 = local_t2p_l1076_f52cbb6b74_9
                value_30 = value_29 + 1.0
                local_t2p_l1076_f52cbb6b74_9 = value_30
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
            value_31 = local_t2p_l1077_62f6da52b6_15
            value_32 = local_t2p_l1076_f52cbb6b74_9
            value_33 = value_31 > value_32
            value_34 = value_33
            if value_33:
                value_35 = local_t2p_l1075_ffeb29e619_8
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = local_t2p_l1077_62f6da52b6_15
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
                value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_41, True)
                value_34 = value_42
            value_43 = value_34
            if not value_43:
                break
            try:
                value_44 = local_t2p_l1077_62f6da52b6_15
                value_45 = value_44 - 1.0
                local_t2p_l1077_62f6da52b6_15 = value_45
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
        value_46 = local_t2p_l1076_f52cbb6b74_9
        value_47 = local_t2p_l1077_62f6da52b6_15
        value_48 = value_46 == value_47
        if value_48:
            value_49 = _Cell(0.0)
            value_50 = _Vector([value_49], 1)
            local_t2p_l1078_67d9741ce8_50 = _Cell(value_50)
            value_52 = local_t2p_l1078_67d9741ce8_50
            value_53 = value_52
            value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintFromDigits_139385___cee58eaf79(state, False, value_53, True)
            return value_54
        else:
            pass
        local_t2p_l1079_9cc8432b89_54 = 10.0
        local_t2p_l1080_1e6d6bb388_55 = False
        value_57 = local_t2p_l1077_62f6da52b6_15
        value_58 = local_t2p_l1076_f52cbb6b74_9
        value_59 = value_57 - value_58
        value_60 = value_59 > 2.0
        value_61 = value_60
        if value_60:
            value_62 = local_t2p_l1075_ffeb29e619_8
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_64 = local_t2p_l1076_f52cbb6b74_9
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
            value_68 = value_67 == 48.0
            value_61 = value_68
        value_69 = value_61
        if value_61:
            value_70 = local_t2p_l1075_ffeb29e619_8
            if value_70 is None:
                raise PortableFault(1, None)
            value_71 = value_70._value if not value_70._state else value_70.get()
            value_72 = local_t2p_l1076_f52cbb6b74_9
            value_73 = value_72 + 1.0
            value_74 = value_73
            if math.isnan(value_74):
                value_74 = 0
            elif math.isinf(value_74):
                value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
            else:
                value_74 = int(value_74)
            value_75 = int(value_74) & ((1 << 64) - 1)
            if value_75 < 0 or value_75 >= len(value_71.cells):
                raise PortableFault(1, None)
            value_76 = value_71.cells[value_75]
            value_76 = value_76._value if not value_76._state else value_76.get()
            value_77 = value_76 == 120.0
            value_78 = value_77
            if not value_77:
                value_79 = local_t2p_l1075_ffeb29e619_8
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79._value if not value_79._state else value_79.get()
                value_81 = local_t2p_l1076_f52cbb6b74_9
                value_82 = value_81 + 1.0
                value_83 = value_82
                if math.isnan(value_83):
                    value_83 = 0
                elif math.isinf(value_83):
                    value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                else:
                    value_83 = int(value_83)
                value_84 = int(value_83) & ((1 << 64) - 1)
                if value_84 < 0 or value_84 >= len(value_80.cells):
                    raise PortableFault(1, None)
                value_85 = value_80.cells[value_84]
                value_85 = value_85._value if not value_85._state else value_85.get()
                value_86 = value_85 == 88.0
                value_78 = value_86
            value_69 = value_78
        if value_69:
            local_t2p_l1079_9cc8432b89_54 = 16.0
            value_87 = local_t2p_l1076_f52cbb6b74_9
            value_88 = value_87 + 2.0
            local_t2p_l1076_f52cbb6b74_9 = value_88
        else:
            value_89 = local_t2p_l1077_62f6da52b6_15
            value_90 = local_t2p_l1076_f52cbb6b74_9
            value_91 = value_89 - value_90
            value_92 = value_91 > 2.0
            value_93 = value_92
            if value_92:
                value_94 = local_t2p_l1075_ffeb29e619_8
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94._value if not value_94._state else value_94.get()
                value_96 = local_t2p_l1076_f52cbb6b74_9
                value_97 = value_96
                if math.isnan(value_97):
                    value_97 = 0
                elif math.isinf(value_97):
                    value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                else:
                    value_97 = int(value_97)
                value_98 = int(value_97) & ((1 << 64) - 1)
                if value_98 < 0 or value_98 >= len(value_95.cells):
                    raise PortableFault(1, None)
                value_99 = value_95.cells[value_98]
                value_99 = value_99._value if not value_99._state else value_99.get()
                value_100 = value_99 == 48.0
                value_93 = value_100
            value_101 = value_93
            if value_93:
                value_102 = local_t2p_l1075_ffeb29e619_8
                if value_102 is None:
                    raise PortableFault(1, None)
                value_103 = value_102._value if not value_102._state else value_102.get()
                value_104 = local_t2p_l1076_f52cbb6b74_9
                value_105 = value_104 + 1.0
                value_106 = value_105
                if math.isnan(value_106):
                    value_106 = 0
                elif math.isinf(value_106):
                    value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                else:
                    value_106 = int(value_106)
                value_107 = int(value_106) & ((1 << 64) - 1)
                if value_107 < 0 or value_107 >= len(value_103.cells):
                    raise PortableFault(1, None)
                value_108 = value_103.cells[value_107]
                value_108 = value_108._value if not value_108._state else value_108.get()
                value_109 = value_108 == 111.0
                value_110 = value_109
                if not value_109:
                    value_111 = local_t2p_l1075_ffeb29e619_8
                    if value_111 is None:
                        raise PortableFault(1, None)
                    value_112 = value_111._value if not value_111._state else value_111.get()
                    value_113 = local_t2p_l1076_f52cbb6b74_9
                    value_114 = value_113 + 1.0
                    value_115 = value_114
                    if math.isnan(value_115):
                        value_115 = 0
                    elif math.isinf(value_115):
                        value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                    else:
                        value_115 = int(value_115)
                    value_116 = int(value_115) & ((1 << 64) - 1)
                    if value_116 < 0 or value_116 >= len(value_112.cells):
                        raise PortableFault(1, None)
                    value_117 = value_112.cells[value_116]
                    value_117 = value_117._value if not value_117._state else value_117.get()
                    value_118 = value_117 == 79.0
                    value_110 = value_118
                value_101 = value_110
            if value_101:
                local_t2p_l1079_9cc8432b89_54 = 8.0
                value_119 = local_t2p_l1076_f52cbb6b74_9
                value_120 = value_119 + 2.0
                local_t2p_l1076_f52cbb6b74_9 = value_120
            else:
                value_121 = local_t2p_l1077_62f6da52b6_15
                value_122 = local_t2p_l1076_f52cbb6b74_9
                value_123 = value_121 - value_122
                value_124 = value_123 > 2.0
                value_125 = value_124
                if value_124:
                    value_126 = local_t2p_l1075_ffeb29e619_8
                    if value_126 is None:
                        raise PortableFault(1, None)
                    value_127 = value_126._value if not value_126._state else value_126.get()
                    value_128 = local_t2p_l1076_f52cbb6b74_9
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
                    value_132 = value_131 == 48.0
                    value_125 = value_132
                value_133 = value_125
                if value_125:
                    value_134 = local_t2p_l1075_ffeb29e619_8
                    if value_134 is None:
                        raise PortableFault(1, None)
                    value_135 = value_134._value if not value_134._state else value_134.get()
                    value_136 = local_t2p_l1076_f52cbb6b74_9
                    value_137 = value_136 + 1.0
                    value_138 = value_137
                    if math.isnan(value_138):
                        value_138 = 0
                    elif math.isinf(value_138):
                        value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                    else:
                        value_138 = int(value_138)
                    value_139 = int(value_138) & ((1 << 64) - 1)
                    if value_139 < 0 or value_139 >= len(value_135.cells):
                        raise PortableFault(1, None)
                    value_140 = value_135.cells[value_139]
                    value_140 = value_140._value if not value_140._state else value_140.get()
                    value_141 = value_140 == 98.0
                    value_142 = value_141
                    if not value_141:
                        value_143 = local_t2p_l1075_ffeb29e619_8
                        if value_143 is None:
                            raise PortableFault(1, None)
                        value_144 = value_143._value if not value_143._state else value_143.get()
                        value_145 = local_t2p_l1076_f52cbb6b74_9
                        value_146 = value_145 + 1.0
                        value_147 = value_146
                        if math.isnan(value_147):
                            value_147 = 0
                        elif math.isinf(value_147):
                            value_147 = ((1 << 64) - 1) if value_147 > 0 else 0
                        else:
                            value_147 = int(value_147)
                        value_148 = int(value_147) & ((1 << 64) - 1)
                        if value_148 < 0 or value_148 >= len(value_144.cells):
                            raise PortableFault(1, None)
                        value_149 = value_144.cells[value_148]
                        value_149 = value_149._value if not value_149._state else value_149.get()
                        value_150 = value_149 == 66.0
                        value_142 = value_150
                    value_133 = value_142
                if value_133:
                    local_t2p_l1079_9cc8432b89_54 = 2.0
                    value_151 = local_t2p_l1076_f52cbb6b74_9
                    value_152 = value_151 + 2.0
                    local_t2p_l1076_f52cbb6b74_9 = value_152
                else:
                    value_153 = local_t2p_l1075_ffeb29e619_8
                    if value_153 is None:
                        raise PortableFault(1, None)
                    value_154 = value_153._value if not value_153._state else value_153.get()
                    value_155 = local_t2p_l1076_f52cbb6b74_9
                    value_156 = value_155
                    if math.isnan(value_156):
                        value_156 = 0
                    elif math.isinf(value_156):
                        value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                    else:
                        value_156 = int(value_156)
                    value_157 = int(value_156) & ((1 << 64) - 1)
                    if value_157 < 0 or value_157 >= len(value_154.cells):
                        raise PortableFault(1, None)
                    value_158 = value_154.cells[value_157]
                    value_158 = value_158._value if not value_158._state else value_158.get()
                    value_159 = value_158 == 43.0
                    value_160 = value_159
                    if not value_159:
                        value_161 = local_t2p_l1075_ffeb29e619_8
                        if value_161 is None:
                            raise PortableFault(1, None)
                        value_162 = value_161._value if not value_161._state else value_161.get()
                        value_163 = local_t2p_l1076_f52cbb6b74_9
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
                        value_167 = value_166 == 45.0
                        value_160 = value_167
                    if value_160:
                        value_168 = local_t2p_l1075_ffeb29e619_8
                        if value_168 is None:
                            raise PortableFault(1, None)
                        value_169 = value_168._value if not value_168._state else value_168.get()
                        value_170 = local_t2p_l1076_f52cbb6b74_9
                        value_171 = value_170
                        if math.isnan(value_171):
                            value_171 = 0
                        elif math.isinf(value_171):
                            value_171 = ((1 << 64) - 1) if value_171 > 0 else 0
                        else:
                            value_171 = int(value_171)
                        value_172 = int(value_171) & ((1 << 64) - 1)
                        if value_172 < 0 or value_172 >= len(value_169.cells):
                            raise PortableFault(1, None)
                        value_173 = value_169.cells[value_172]
                        value_173 = value_173._value if not value_173._state else value_173.get()
                        value_174 = value_173 == 45.0
                        local_t2p_l1080_1e6d6bb388_55 = value_174
                        value_175 = local_t2p_l1076_f52cbb6b74_9
                        value_176 = value_175 + 1.0
                        local_t2p_l1076_f52cbb6b74_9 = value_176
                        value_177 = local_t2p_l1076_f52cbb6b74_9
                        value_178 = local_t2p_l1077_62f6da52b6_15
                        value_179 = value_177 == value_178
                        if value_179:
                            value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            return value_180
                        else:
                            pass
                    else:
                        pass
        value_181 = _Cell(0.0)
        value_182 = _Vector([value_181], 1)
        local_t2p_l1081_3a73078b19_182 = _Cell(value_182)
        value_184 = local_t2p_l1081_3a73078b19_182
        value_185 = value_184
        local_t2p_l1082_f5e6d694dc_185 = _Cell(value_185)
        value_187 = local_t2p_l1076_f52cbb6b74_9
        local_t2p_l1083_5432959034_187 = value_187
        while True:
            value_189 = local_t2p_l1083_5432959034_187
            value_190 = local_t2p_l1077_62f6da52b6_15
            value_191 = value_189 < value_190
            value_192 = value_191
            if not value_192:
                break
            try:
                value_193 = local_t2p_l1075_ffeb29e619_8
                if value_193 is None:
                    raise PortableFault(1, None)
                value_194 = value_193._value if not value_193._state else value_193.get()
                value_195 = local_t2p_l1083_5432959034_187
                value_196 = value_195
                if math.isnan(value_196):
                    value_196 = 0
                elif math.isinf(value_196):
                    value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                else:
                    value_196 = int(value_196)
                value_197 = int(value_196) & ((1 << 64) - 1)
                if value_197 < 0 or value_197 >= len(value_194.cells):
                    raise PortableFault(1, None)
                value_198 = value_194.cells[value_197]
                value_198 = value_198._value if not value_198._state else value_198.get()
                value_199 = local_t2p_l1079_9cc8432b89_54
                value_200 = unit_8bbb157562b1.fn_t2p_rt_core_ts_digitValue_374058____f96b320a8e(state, value_198, value_199, True)
                local_t2p_l1084_e30b5e190e_200 = value_200
                value_202 = local_t2p_l1084_e30b5e190e_200
                value_203 = value_202 < 0.0
                if value_203:
                    value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    return value_204
                else:
                    pass
                value_205 = local_t2p_l1082_f5e6d694dc_185._value if not local_t2p_l1082_f5e6d694dc_185._state else local_t2p_l1082_f5e6d694dc_185.get()
                value_206 = local_t2p_l1079_9cc8432b89_54
                value_207 = local_t2p_l1084_e30b5e190e_200
                value_208 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_digitsMultiplyAdd_140353__87f54dd02f(state, value_205, value_206, value_207, True)
                local_t2p_l1082_f5e6d694dc_185._value = value_208
                local_t2p_l1082_f5e6d694dc_185._state = 0
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_209 = local_t2p_l1083_5432959034_187
                value_210 = value_209 + 1.0
                local_t2p_l1083_5432959034_187 = value_210
            except _Continue:
                continue
            except _Break:
                break
        value_211 = local_t2p_l1080_1e6d6bb388_55
        value_212 = local_t2p_l1082_f5e6d694dc_185._value if not local_t2p_l1082_f5e6d694dc_185._state else local_t2p_l1082_f5e6d694dc_185.get()
        value_213 = unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintFromDigits_139385___cee58eaf79(state, value_211, value_212, True)
        return value_213
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a = False
def fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a(state, local_t2p_l1419_3bca362783_0, local_t2p_l1420_5cc24457d0_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a"
    if not _by_value:
        local_t2p_l1419_3bca362783_0 = local_t2p_l1419_3bca362783_0._value if not local_t2p_l1419_3bca362783_0._state else local_t2p_l1419_3bca362783_0.get()
        local_t2p_l1420_5cc24457d0_1 = local_t2p_l1420_5cc24457d0_1._value if not local_t2p_l1420_5cc24457d0_1._state else local_t2p_l1420_5cc24457d0_1.get()
    global _linked_fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a, unit_4d89f1d7a209, unit_73e301235121, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a = True
    try:
        value_3 = local_t2p_l1419_3bca362783_0
        value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_3, "concat", True)
        local_t2p_l1421_7a7f85c6ff_4 = value_4
        local_t2p_l1422_0c1ef68a4a_5 = 0.0
        while True:
            value_7 = local_t2p_l1422_0c1ef68a4a_5
            value_8 = local_t2p_l1420_5cc24457d0_1
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = len(value_9.cells)
            value_11 = int(value_10) & ((1 << 64) - 1)
            value_12 = float(value_11)
            value_13 = value_7 < value_12
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l1420_5cc24457d0_1
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = local_t2p_l1422_0c1ef68a4a_5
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
                value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_20, True)
                local_t2p_l1423_b61c97da51_21 = value_21
                local_t2p_l1424_668479c746_22 = 0.0
                while True:
                    value_24 = local_t2p_l1424_668479c746_22
                    value_25 = local_t2p_l1423_b61c97da51_21
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25._value if not value_25._state else value_25.get()
                    value_27 = len(value_26.cells)
                    value_28 = int(value_27) & ((1 << 64) - 1)
                    value_29 = float(value_28)
                    value_30 = value_24 < value_29
                    value_31 = value_30
                    if not value_31:
                        break
                    try:
                        value_32 = local_t2p_l1421_7a7f85c6ff_4
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32._value if not value_32._state else value_32.get()
                        value_34 = local_t2p_l1423_b61c97da51_21
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34._value if not value_34._state else value_34.get()
                        value_36 = local_t2p_l1424_668479c746_22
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
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_42 = local_t2p_l1424_668479c746_22
                        value_43 = value_42 + 1.0
                        local_t2p_l1424_668479c746_22 = value_43
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_44 = local_t2p_l1422_0c1ef68a4a_5
                value_45 = value_44 + 1.0
                local_t2p_l1422_0c1ef68a4a_5 = value_45
            except _Continue:
                continue
            except _Break:
                break
        value_46 = local_t2p_l1421_7a7f85c6ff_4
        value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStringOfUnits_161357____bcfe45a629(state, value_46, True)
        return value_47
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3 = False
def fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3(state, local_t2p_l1489_0387b22330_0, local_t2p_l1490_39ba8a5477_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3"
    if not _by_value:
        local_t2p_l1489_0387b22330_0 = local_t2p_l1489_0387b22330_0._value if not local_t2p_l1489_0387b22330_0._state else local_t2p_l1489_0387b22330_0.get()
        local_t2p_l1490_39ba8a5477_1 = local_t2p_l1490_39ba8a5477_1._value if not local_t2p_l1490_39ba8a5477_1._state else local_t2p_l1490_39ba8a5477_1.get()
    global _linked_fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3 = True
    try:
        value_3 = local_t2p_l1489_0387b22330_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_3, True)
        value_5 = local_t2p_l1490_39ba8a5477_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        local_t2p_l1491_dd7adf9f24_6 = value_6
        value_8 = local_t2p_l1491_dd7adf9f24_6
        value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolMethod_125185____93900da000(state, value_8, "replace", True)
        local_t2p_l1492_348720cefc_9 = value_9
        value_11 = local_t2p_l1492_348720cefc_9
        value_12 = value_11.tag
        value_13 = value_12 != 0
        if value_13:
            value_14 = local_t2p_l1492_348720cefc_9
            value_15 = local_t2p_l1491_dd7adf9f24_6
            value_16 = local_t2p_l1489_0387b22330_0
            value_17 = _Cell(value_16)
            value_18 = local_t2p_l1490_39ba8a5477_1
            value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
            value_20 = _Cell(value_19)
            value_21 = _Vector([value_17, value_20], 2)
            local_t2p_l1493_3e03d262cd_21 = _Cell(value_21)
            value_23 = local_t2p_l1493_3e03d262cd_21
            value_24 = value_23
            value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_14, value_15, value_24, True)
            return value_25
        else:
            pass
        value_26 = local_t2p_l1489_0387b22330_0
        value_27 = local_t2p_l1490_39ba8a5477_1
        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_replaceUnits_176448____21cf11f98e(state, value_26, value_27, "replace", False, True)
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringSearch_179238____55a718a262 = False
def fn_t2p_rt_core_ts_stringSearch_179238____55a718a262(state, local_t2p_l1511_ccf4a2c3c8_0, local_t2p_l1512_9bdb08a4b7_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringSearch_179238____55a718a262"
    if not _by_value:
        local_t2p_l1511_ccf4a2c3c8_0 = local_t2p_l1511_ccf4a2c3c8_0._value if not local_t2p_l1511_ccf4a2c3c8_0._state else local_t2p_l1511_ccf4a2c3c8_0.get()
        local_t2p_l1512_9bdb08a4b7_1 = local_t2p_l1512_9bdb08a4b7_1._value if not local_t2p_l1512_9bdb08a4b7_1._state else local_t2p_l1512_9bdb08a4b7_1.get()
    global _linked_fn_t2p_rt_core_ts_stringSearch_179238____55a718a262, unit_51fda80c043a, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringSearch_179238____55a718a262:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringSearch_179238____55a718a262 = True
    try:
        value_3 = local_t2p_l1511_ccf4a2c3c8_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_3, True)
        value_5 = local_t2p_l1512_9bdb08a4b7_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        local_t2p_l1513_dfad8940a9_6 = value_6
        value_8 = local_t2p_l1513_dfad8940a9_6
        value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolMethod_125185____93900da000(state, value_8, "search", True)
        local_t2p_l1514_fb6db232c5_9 = value_9
        value_11 = local_t2p_l1514_fb6db232c5_9
        value_12 = value_11.tag
        value_13 = value_12 != 0
        if value_13:
            value_14 = local_t2p_l1514_fb6db232c5_9
            value_15 = local_t2p_l1513_dfad8940a9_6
            value_16 = local_t2p_l1511_ccf4a2c3c8_0
            value_17 = _Cell(value_16)
            value_18 = _Vector([value_17], 1)
            local_t2p_l1515_03dadc0f6a_18 = _Cell(value_18)
            value_20 = local_t2p_l1515_03dadc0f6a_18
            value_21 = value_20
            value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_14, value_15, value_21, True)
            return value_22
        else:
            pass
        value_23 = local_t2p_l1511_ccf4a2c3c8_0
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_23, True)
        value_25 = value_24
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        local_t2p_l1516_06f61a9aa2_26 = value_26
        value_28 = state.global_t2p_rt_core_ts_regExpHooks_164387____6cb9f1ac72
        value_28 = value_28._value if not value_28._state else value_28.get()
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_32 = local_t2p_l1513_dfad8940a9_6
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_33], 1)
        local_t2p_l1517_e1e7112b94_34 = _Cell(value_34)
        value_36 = local_t2p_l1517_e1e7112b94_34
        value_37 = value_36
        if value_30 is None:
            raise PortableFault(1, None)
        value_38 = value_30.invoke(value_31, value_37)
        local_t2p_l1518_a18278d261_38 = value_38
        value_40 = local_t2p_l1518_a18278d261_38
        value_41 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "search", True)
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_41, True)
        value_43 = local_t2p_l1518_a18278d261_38
        value_44 = local_t2p_l1516_06f61a9aa2_26
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l1519_3a6d5b8c39_46 = _Cell(value_46)
        value_48 = local_t2p_l1519_3a6d5b8c39_46
        value_49 = value_48
        value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_42, value_43, value_49, True)
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_codePoints_188173____f64c827379(state, local_t2p_l1567_78e24b75a8_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_codePoints_188173____f64c827379"
    if not _by_value:
        local_t2p_l1567_78e24b75a8_0 = local_t2p_l1567_78e24b75a8_0._value if not local_t2p_l1567_78e24b75a8_0._state else local_t2p_l1567_78e24b75a8_0.get()
    try:
        value_2 = _Vector([], 0)
        local_t2p_l1568_1f96886123_2 = _Cell(value_2)
        value_4 = local_t2p_l1568_1f96886123_2
        value_5 = value_4
        local_t2p_l1569_796877d639_5 = value_5
        local_t2p_l1570_7c3e50e5c3_6 = 0.0
        while True:
            value_8 = local_t2p_l1570_7c3e50e5c3_6
            value_9 = local_t2p_l1567_78e24b75a8_0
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
                value_16 = local_t2p_l1567_78e24b75a8_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l1570_7c3e50e5c3_6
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
                local_t2p_l1571_b53a56d587_21 = value_21
                value_23 = local_t2p_l1571_b53a56d587_21
                value_24 = value_23 >= 55296.0
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l1571_b53a56d587_21
                    value_27 = value_26 <= 56319.0
                    value_25 = value_27
                value_28 = value_25
                if value_25:
                    value_29 = local_t2p_l1570_7c3e50e5c3_6
                    value_30 = value_29 + 1.0
                    value_31 = local_t2p_l1567_78e24b75a8_0
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = len(value_32.cells)
                    value_34 = int(value_33) & ((1 << 64) - 1)
                    value_35 = float(value_34)
                    value_36 = value_30 < value_35
                    value_28 = value_36
                value_37 = value_28
                if value_28:
                    value_38 = local_t2p_l1567_78e24b75a8_0
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = local_t2p_l1570_7c3e50e5c3_6
                    value_41 = value_40 + 1.0
                    value_42 = value_41
                    if math.isnan(value_42):
                        value_42 = 0
                    elif math.isinf(value_42):
                        value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                    else:
                        value_42 = int(value_42)
                    value_43 = int(value_42) & ((1 << 64) - 1)
                    if value_43 < 0 or value_43 >= len(value_39.cells):
                        raise PortableFault(1, None)
                    value_44 = value_39.cells[value_43]
                    value_44 = value_44._value if not value_44._state else value_44.get()
                    value_45 = value_44 >= 56320.0
                    value_37 = value_45
                value_46 = value_37
                if value_37:
                    value_47 = local_t2p_l1567_78e24b75a8_0
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = local_t2p_l1570_7c3e50e5c3_6
                    value_50 = value_49 + 1.0
                    value_51 = value_50
                    if math.isnan(value_51):
                        value_51 = 0
                    elif math.isinf(value_51):
                        value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                    else:
                        value_51 = int(value_51)
                    value_52 = int(value_51) & ((1 << 64) - 1)
                    if value_52 < 0 or value_52 >= len(value_48.cells):
                        raise PortableFault(1, None)
                    value_53 = value_48.cells[value_52]
                    value_53 = value_53._value if not value_53._state else value_53.get()
                    value_54 = value_53 <= 57343.0
                    value_46 = value_54
                if value_46:
                    value_55 = local_t2p_l1569_796877d639_5
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55._value if not value_55._state else value_55.get()
                    value_57 = local_t2p_l1571_b53a56d587_21
                    value_58 = value_57 - 55296.0
                    value_59 = value_58 * 1024.0
                    value_60 = local_t2p_l1567_78e24b75a8_0
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_62 = local_t2p_l1570_7c3e50e5c3_6
                    value_63 = value_62 + 1.0
                    value_64 = value_63
                    if math.isnan(value_64):
                        value_64 = 0
                    elif math.isinf(value_64):
                        value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                    else:
                        value_64 = int(value_64)
                    value_65 = int(value_64) & ((1 << 64) - 1)
                    if value_65 < 0 or value_65 >= len(value_61.cells):
                        raise PortableFault(1, None)
                    value_66 = value_61.cells[value_65]
                    value_66 = value_66._value if not value_66._state else value_66.get()
                    value_67 = value_66 - 56320.0
                    value_68 = value_59 + value_67
                    value_69 = value_68 + 65536.0
                    value_70 = value_56.capacity
                    try:
                        value_56.cells.append(_Cell(value_69))
                        value_71 = len(value_56.cells)
                        value_56.capacity = value_70 if value_71 <= value_70 else max(value_71, max(1, value_70 * 2))
                        if value_56.capacity != value_70:
                            value_56.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_72 = local_t2p_l1570_7c3e50e5c3_6
                    value_73 = value_72 + 1.0
                    local_t2p_l1570_7c3e50e5c3_6 = value_73
                else:
                    value_74 = local_t2p_l1569_796877d639_5
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74._value if not value_74._state else value_74.get()
                    value_76 = local_t2p_l1571_b53a56d587_21
                    value_77 = value_75.capacity
                    try:
                        value_75.cells.append(_Cell(value_76))
                        value_78 = len(value_75.cells)
                        value_75.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                        if value_75.capacity != value_77:
                            value_75.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_79 = local_t2p_l1570_7c3e50e5c3_6
                value_80 = value_79 + 1.0
                local_t2p_l1570_7c3e50e5c3_6 = value_80
            except _Continue:
                continue
            except _Break:
                break
        value_81 = local_t2p_l1569_796877d639_5
        return value_81
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_caseRows_189457____517e127cda = False
def fn_t2p_rt_core_ts_caseRows_189457____517e127cda(state, local_t2p_l1582_c8f5bd2fef_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_caseRows_189457____517e127cda"
    if not _by_value:
        local_t2p_l1582_c8f5bd2fef_0 = local_t2p_l1582_c8f5bd2fef_0._value if not local_t2p_l1582_c8f5bd2fef_0._state else local_t2p_l1582_c8f5bd2fef_0.get()
    global _linked_fn_t2p_rt_core_ts_caseRows_189457____517e127cda, unit_4d89f1d7a209, unit_716063a2aab9, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_caseRows_189457____517e127cda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import unicode_properties_b8dc53d8fd as unit_716063a2aab9
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_caseRows_189457____517e127cda = True
    try:
        value_2 = local_t2p_l1582_c8f5bd2fef_0
        if value_2:
            value_4 = state.global_t2p_rt_core_ts_uppercaseRows_189317____9307d9b5de
            value_4 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_4
        else:
            value_5 = state.global_t2p_rt_core_ts_lowercaseRows_189352____65617edaa4
            value_5 = value_5._value if not value_5._state else value_5.get()
            value_3 = value_5
        local_t2p_l1583_a645ce4491_5 = value_3
        value_7 = local_t2p_l1583_a645ce4491_5
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = len(value_8.cells)
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        value_12 = value_11 != 0.0
        if value_12:
            value_13 = local_t2p_l1583_a645ce4491_5
            return value_13
        else:
            pass
        value_14 = local_t2p_l1582_c8f5bd2fef_0
        if value_14:
            value_16 = state.global_t2p_rt_unicode_properties_ts_unicodeUppe_16bb16e18b
            value_16 = value_16._value if not value_16._state else value_16.get()
            value_15 = value_16
        else:
            value_17 = state.global_t2p_rt_unicode_properties_ts_unicodeLowe_a12578e6a9
            value_17 = value_17._value if not value_17._state else value_17.get()
            value_15 = value_17
        value_18 = local_t2p_l1583_a645ce4491_5
        value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDecodeUnicodeRows_18968_dc0a5e7d3d(state, value_15, value_18, True)
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_appendCase_190806____003dc5512e = False
def fn_t2p_rt_core_ts_appendCase_190806____003dc5512e(state, local_t2p_l1599_184872641d_0, local_t2p_l1600_5e2900c696_1, local_t2p_l1601_90253dd017_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_appendCase_190806____003dc5512e"
    if not _by_value:
        local_t2p_l1599_184872641d_0 = local_t2p_l1599_184872641d_0._value if not local_t2p_l1599_184872641d_0._state else local_t2p_l1599_184872641d_0.get()
        local_t2p_l1600_5e2900c696_1 = local_t2p_l1600_5e2900c696_1._value if not local_t2p_l1600_5e2900c696_1._state else local_t2p_l1600_5e2900c696_1.get()
        local_t2p_l1601_90253dd017_2 = local_t2p_l1601_90253dd017_2._value if not local_t2p_l1601_90253dd017_2._state else local_t2p_l1601_90253dd017_2.get()
    global _linked_fn_t2p_rt_core_ts_appendCase_190806____003dc5512e, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_appendCase_190806____003dc5512e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_appendCase_190806____003dc5512e = True
    try:
        local_t2p_l1602_96c3d7e989_3 = 0.0
        value_5 = local_t2p_l1600_5e2900c696_1
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = len(value_6.cells)
        value_8 = int(value_7) & ((1 << 64) - 1)
        value_9 = float(value_8)
        if 4.0 == 0.0:
            value_10 = float('nan') if value_9 == 0.0 or math.isnan(value_9) else math.copysign(float('inf'), value_9 * math.copysign(1.0, 4.0))
        else:
            value_10 = value_9 / 4.0
        local_t2p_l1603_f1dcd035a8_10 = value_10
        while True:
            value_12 = local_t2p_l1602_96c3d7e989_3
            value_13 = local_t2p_l1603_f1dcd035a8_10
            value_14 = value_12 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l1602_96c3d7e989_3
                value_17 = local_t2p_l1603_f1dcd035a8_10
                value_18 = local_t2p_l1602_96c3d7e989_3
                value_19 = value_17 - value_18
                value_20 = local_t2p_l1603_f1dcd035a8_10
                value_21 = local_t2p_l1602_96c3d7e989_3
                value_22 = value_20 - value_21
                if 2.0 == 0.0:
                    value_23 = float('nan')
                else:
                    try:
                        value_23 = math.fmod(value_22, 2.0)
                    except ValueError:
                        value_23 = float('nan')
                value_24 = value_19 - value_23
                if 2.0 == 0.0:
                    value_25 = float('nan') if value_24 == 0.0 or math.isnan(value_24) else math.copysign(float('inf'), value_24 * math.copysign(1.0, 2.0))
                else:
                    value_25 = value_24 / 2.0
                value_26 = value_16 + value_25
                local_t2p_l1604_f70011fe1b_26 = value_26
                value_28 = local_t2p_l1601_90253dd017_2
                value_29 = local_t2p_l1600_5e2900c696_1
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = local_t2p_l1604_f70011fe1b_26
                value_32 = 4.0 * value_31
                value_33 = value_32
                if math.isnan(value_33):
                    value_33 = 0
                elif math.isinf(value_33):
                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                else:
                    value_33 = int(value_33)
                value_34 = int(value_33) & ((1 << 64) - 1)
                if value_34 < 0 or value_34 >= len(value_30.cells):
                    raise PortableFault(1, None)
                value_35 = value_30.cells[value_34]
                value_35 = value_35._value if not value_35._state else value_35.get()
                value_36 = value_28 < value_35
                if value_36:
                    value_37 = local_t2p_l1604_f70011fe1b_26
                    local_t2p_l1603_f1dcd035a8_10 = value_37
                else:
                    value_38 = local_t2p_l1601_90253dd017_2
                    value_39 = local_t2p_l1600_5e2900c696_1
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = local_t2p_l1604_f70011fe1b_26
                    value_42 = 4.0 * value_41
                    value_43 = value_42
                    if math.isnan(value_43):
                        value_43 = 0
                    elif math.isinf(value_43):
                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                    else:
                        value_43 = int(value_43)
                    value_44 = int(value_43) & ((1 << 64) - 1)
                    if value_44 < 0 or value_44 >= len(value_40.cells):
                        raise PortableFault(1, None)
                    value_45 = value_40.cells[value_44]
                    value_45 = value_45._value if not value_45._state else value_45.get()
                    value_46 = value_38 > value_45
                    if value_46:
                        value_47 = local_t2p_l1604_f70011fe1b_26
                        value_48 = value_47 + 1.0
                        local_t2p_l1602_96c3d7e989_3 = value_48
                    else:
                        local_t2p_l1605_60750d9a57_48 = 1.0
                        while True:
                            value_50 = local_t2p_l1605_60750d9a57_48
                            value_51 = value_50 < 4.0
                            value_52 = value_51
                            if value_51:
                                value_53 = local_t2p_l1600_5e2900c696_1
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53._value if not value_53._state else value_53.get()
                                value_55 = local_t2p_l1604_f70011fe1b_26
                                value_56 = 4.0 * value_55
                                value_57 = local_t2p_l1605_60750d9a57_48
                                value_58 = value_56 + value_57
                                value_59 = value_58
                                if math.isnan(value_59):
                                    value_59 = 0
                                elif math.isinf(value_59):
                                    value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                else:
                                    value_59 = int(value_59)
                                value_60 = int(value_59) & ((1 << 64) - 1)
                                if value_60 < 0 or value_60 >= len(value_54.cells):
                                    raise PortableFault(1, None)
                                value_61 = value_54.cells[value_60]
                                value_61 = value_61._value if not value_61._state else value_61.get()
                                value_62 = value_61 != 0.0
                                value_52 = value_62
                            value_63 = value_52
                            if not value_63:
                                break
                            try:
                                value_64 = local_t2p_l1599_184872641d_0
                                value_65 = local_t2p_l1600_5e2900c696_1
                                if value_65 is None:
                                    raise PortableFault(1, None)
                                value_66 = value_65._value if not value_65._state else value_65.get()
                                value_67 = local_t2p_l1604_f70011fe1b_26
                                value_68 = 4.0 * value_67
                                value_69 = local_t2p_l1605_60750d9a57_48
                                value_70 = value_68 + value_69
                                value_71 = value_70
                                if math.isnan(value_71):
                                    value_71 = 0
                                elif math.isinf(value_71):
                                    value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                else:
                                    value_71 = int(value_71)
                                value_72 = int(value_71) & ((1 << 64) - 1)
                                if value_72 < 0 or value_72 >= len(value_66.cells):
                                    raise PortableFault(1, None)
                                value_73 = value_66.cells[value_72]
                                value_73 = value_73._value if not value_73._state else value_73.get()
                                value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_pushCodePoint_187879____b69742f87f(state, value_64, value_73, True)
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_75 = local_t2p_l1605_60750d9a57_48
                                value_76 = value_75 + 1.0
                                local_t2p_l1605_60750d9a57_48 = value_76
                            except _Continue:
                                continue
                            except _Break:
                                break
                        return None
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
        value_77 = local_t2p_l1599_184872641d_0
        value_78 = local_t2p_l1601_90253dd017_2
        value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_pushCodePoint_187879____b69742f87f(state, value_77, value_78, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsStringSplitBuiltin_1922_6eeb940fd5 = False
def fn_t2p_rt_core_ts_jsStringSplitBuiltin_1922_6eeb940fd5(state, local_t2p_l1621_5eca5aa561_0, local_t2p_l1622_fa4d1e5576_1, local_t2p_l1623_8aa01d5e3c_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsStringSplitBuiltin_1922_6eeb940fd5"
    if not _by_value:
        local_t2p_l1621_5eca5aa561_0 = local_t2p_l1621_5eca5aa561_0._value if not local_t2p_l1621_5eca5aa561_0._state else local_t2p_l1621_5eca5aa561_0.get()
        local_t2p_l1622_fa4d1e5576_1 = local_t2p_l1622_fa4d1e5576_1._value if not local_t2p_l1622_fa4d1e5576_1._state else local_t2p_l1622_fa4d1e5576_1.get()
        local_t2p_l1623_8aa01d5e3c_2 = local_t2p_l1623_8aa01d5e3c_2._value if not local_t2p_l1623_8aa01d5e3c_2._state else local_t2p_l1623_8aa01d5e3c_2.get()
    global _linked_fn_t2p_rt_core_ts_jsStringSplitBuiltin_1922_6eeb940fd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsStringSplitBuiltin_1922_6eeb940fd5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsStringSplitBuiltin_1922_6eeb940fd5 = True
    try:
        value_4 = local_t2p_l1621_5eca5aa561_0
        value_5 = local_t2p_l1622_fa4d1e5576_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1623_8aa01d5e3c_2
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_6, value_8], 2)
        local_t2p_l1624_6b6b94acf3_9 = _Cell(value_9)
        value_11 = local_t2p_l1624_6b6b94acf3_9
        value_12 = value_11
        value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b(state, value_4, value_12, True)
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd = False
def fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd(state, local_t2p_l1625_475a7b3033_0, local_t2p_l1626_4b7331ba58_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd"
    if not _by_value:
        local_t2p_l1625_475a7b3033_0 = local_t2p_l1625_475a7b3033_0._value if not local_t2p_l1625_475a7b3033_0._state else local_t2p_l1625_475a7b3033_0.get()
    global _linked_fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd = True
    try:
        value_3 = local_t2p_l1625_475a7b3033_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde(state, value_3, "toLocaleUpperCase", True, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f = False
def fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f(state, local_t2p_l1627_840b758a66_0, local_t2p_l1628_92e2eb1007_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f"
    if not _by_value:
        local_t2p_l1627_840b758a66_0 = local_t2p_l1627_840b758a66_0._value if not local_t2p_l1627_840b758a66_0._state else local_t2p_l1627_840b758a66_0.get()
    global _linked_fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f = True
    try:
        value_3 = local_t2p_l1627_840b758a66_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde(state, value_3, "toLocaleLowerCase", False, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0 = False
def fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0(state, local_t2p_l1644_911c238d9f_0, local_t2p_l1645_351ce8d156_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0"
    if not _by_value:
        local_t2p_l1645_351ce8d156_1 = local_t2p_l1645_351ce8d156_1._value if not local_t2p_l1645_351ce8d156_1._state else local_t2p_l1645_351ce8d156_1.get()
    global _linked_fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0 = True
    try:
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l1645_351ce8d156_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_6, True)
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l1646_078e8ba391_9 = _Cell(value_9)
        value_11 = local_t2p_l1646_078e8ba391_9
        value_12 = value_11
        value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_4, value_12, True)
        local_t2p_l1647_caa9f391ae_13 = value_13
        value_15 = local_t2p_l1647_caa9f391ae_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "raw", True)
        value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_16, True)
        local_t2p_l1648_8c5590b543_17 = value_17
        value_19 = local_t2p_l1648_8c5590b543_17
        value_20 = value_19.tag
        value_21 = value_20 == 4
        if value_21:
            value_23 = local_t2p_l1648_8c5590b543_17
            value_22 = value_23
        else:
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_25 = _Cell(value_24)
            value_26 = local_t2p_l1648_8c5590b543_17
            value_27 = _Cell(value_26)
            value_28 = _Vector([value_27], 1)
            local_t2p_l1649_35b3f8847f_28 = _Cell(value_28)
            value_30 = local_t2p_l1649_35b3f8847f_28
            value_31 = value_30
            value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_25, value_31, True)
            value_22 = value_32
        local_t2p_l1650_2056037574_32 = value_22
        value_34 = local_t2p_l1650_2056037574_32
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "length", True)
        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_35, True)
        local_t2p_l1651_c6cff4643a_36 = value_36
        value_38 = local_t2p_l1651_c6cff4643a_36
        value_39 = value_38 > 9007199254740991.0
        if value_39:
            local_t2p_l1651_c6cff4643a_36 = 9007199254740991.0
        else:
            pass
        local_t2p_l1652_9702237bc9_39 = ""
        local_t2p_l1653_8a65f493a7_40 = 0.0
        while True:
            value_42 = local_t2p_l1653_8a65f493a7_40
            value_43 = local_t2p_l1651_c6cff4643a_36
            value_44 = value_42 < value_43
            value_45 = value_44
            if not value_45:
                break
            try:
                value_46 = local_t2p_l1653_8a65f493a7_40
                value_47 = value_46 > 0.0
                value_48 = value_47
                if value_47:
                    value_49 = local_t2p_l1653_8a65f493a7_40
                    value_50 = local_t2p_l1645_351ce8d156_1
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50._value if not value_50._state else value_50.get()
                    value_52 = len(value_51.cells)
                    value_53 = int(value_52) & ((1 << 64) - 1)
                    value_54 = float(value_53)
                    value_55 = value_49 < value_54
                    value_48 = value_55
                if value_48:
                    value_56 = local_t2p_l1652_9702237bc9_39
                    value_57 = local_t2p_l1645_351ce8d156_1
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = local_t2p_l1653_8a65f493a7_40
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
                    value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_62, True)
                    value_64 = value_56 + value_63
                    local_t2p_l1652_9702237bc9_39 = value_64
                else:
                    pass
                value_65 = local_t2p_l1652_9702237bc9_39
                value_66 = local_t2p_l1650_2056037574_32
                value_67 = local_t2p_l1653_8a65f493a7_40
                local_t2p_l1654_2f434f69d8_67 = value_67
                value_69 = local_t2p_l1654_2f434f69d8_67
                value_70 = value_69 == 0.0
                if value_70:
                    value_71 = "0"
                else:
                    value_72 = local_t2p_l1654_2f434f69d8_67
                    value_73 = _t2p_float_text(value_72, 64, "Decimal")
                    value_71 = value_73
                value_74 = value_71
                value_75 = "" + value_74
                value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_66, value_75, True)
                value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_76, True)
                value_78 = value_65 + value_77
                local_t2p_l1652_9702237bc9_39 = value_78
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_79 = local_t2p_l1653_8a65f493a7_40
                value_80 = value_79 + 1.0
                local_t2p_l1653_8a65f493a7_40 = value_80
            except _Continue:
                continue
            except _Break:
                break
        value_81 = local_t2p_l1652_9702237bc9_39
        value_82 = value_81
        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
        return value_83
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayToString_198961____d45307805f = False
def fn_t2p_rt_core_ts_arrayToString_198961____d45307805f(state, local_t2p_l1700_2c73da1af7_0, local_t2p_l1701_d334225e2d_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayToString_198961____d45307805f"
    if not _by_value:
        local_t2p_l1700_2c73da1af7_0 = local_t2p_l1700_2c73da1af7_0._value if not local_t2p_l1700_2c73da1af7_0._state else local_t2p_l1700_2c73da1af7_0.get()
    global _linked_fn_t2p_rt_core_ts_arrayToString_198961____d45307805f, unit_8bbb157562b1, unit_a3f5c78ce292, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayToString_198961____d45307805f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayToString_198961____d45307805f = True
    try:
        value_3 = local_t2p_l1700_2c73da1af7_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "join", True)
        local_t2p_l1702_81478edeba_4 = value_4
        value_6 = local_t2p_l1702_81478edeba_4
        value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_6, True)
        if value_7:
            value_9 = local_t2p_l1702_81478edeba_4
            value_10 = local_t2p_l1700_2c73da1af7_0
            value_11 = _Vector([], 0)
            local_t2p_l1703_c1481a5fc4_11 = _Cell(value_11)
            value_13 = local_t2p_l1703_c1481a5fc4_11
            value_14 = value_13
            value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_9, value_10, value_14, True)
            value_8 = value_15
        else:
            value_16 = local_t2p_l1700_2c73da1af7_0
            value_17 = _Vector([], 0)
            local_t2p_l1704_1b585e45bc_17 = _Cell(value_17)
            value_19 = local_t2p_l1704_1b585e45bc_17
            value_20 = value_19
            value_21 = _Cell(value_20)
            value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b(state, value_16, value_21, True)
            value_8 = value_22
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1 = False
def fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1(state, local_t2p_l1825_e924b29b3d_0, local_t2p_l1826_6cd1953177_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1"
    if not _by_value:
        local_t2p_l1825_e924b29b3d_0 = local_t2p_l1825_e924b29b3d_0._value if not local_t2p_l1825_e924b29b3d_0._state else local_t2p_l1825_e924b29b3d_0.get()
        local_t2p_l1826_6cd1953177_1 = local_t2p_l1826_6cd1953177_1._value if not local_t2p_l1826_6cd1953177_1._state else local_t2p_l1826_6cd1953177_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1 = True
    try:
        value_3 = local_t2p_l1825_e924b29b3d_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1827_f7662526a7_4 = value_4
        value_6 = local_t2p_l1827_f7662526a7_4
        value_7 = value_6 == 0.0
        if value_7:
            value_8 = False
            value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
            return value_9
        else:
            pass
        value_10 = local_t2p_l1826_6cd1953177_1
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        local_t2p_l1828_cf725f22ef_11 = value_11
        value_13 = local_t2p_l1826_6cd1953177_1
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1827_f7662526a7_4
        value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c(state, value_14, value_15, 0.0, True)
        local_t2p_l1829_2c9532b21a_16 = value_16
        value_18 = local_t2p_l1829_2c9532b21a_16
        local_t2p_l1830_6c6df83558_18 = value_18
        while True:
            value_20 = local_t2p_l1830_6c6df83558_18
            value_21 = local_t2p_l1827_f7662526a7_4
            value_22 = value_20 < value_21
            value_23 = value_22
            if not value_23:
                break
            try:
                value_24 = local_t2p_l1825_e924b29b3d_0
                value_25 = local_t2p_l1830_6c6df83558_18
                value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_24, value_25, True)
                value_27 = local_t2p_l1828_cf725f22ef_11
                value_28 = fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178(state, value_26, value_27, True)
                if value_28:
                    value_29 = True
                    value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
                    return value_30
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_31 = local_t2p_l1830_6c6df83558_18
                value_32 = value_31 + 1.0
                local_t2p_l1830_6c6df83558_18 = value_32
            except _Continue:
                continue
            except _Break:
                break
        value_33 = False
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arraySplice_211067____638857031e = False
def fn_t2p_rt_core_ts_arraySplice_211067____638857031e(state, local_t2p_l1887_e8d24eeff2_0, local_t2p_l1888_4a70e2bfc5_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arraySplice_211067____638857031e"
    if not _by_value:
        local_t2p_l1887_e8d24eeff2_0 = local_t2p_l1887_e8d24eeff2_0._value if not local_t2p_l1887_e8d24eeff2_0._state else local_t2p_l1887_e8d24eeff2_0.get()
        local_t2p_l1888_4a70e2bfc5_1 = local_t2p_l1888_4a70e2bfc5_1._value if not local_t2p_l1888_4a70e2bfc5_1._state else local_t2p_l1888_4a70e2bfc5_1.get()
    global _linked_fn_t2p_rt_core_ts_arraySplice_211067____638857031e, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arraySplice_211067____638857031e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arraySplice_211067____638857031e = True
    try:
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l1887_e8d24eeff2_0
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_5, True)
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_7], 1)
        local_t2p_l1889_15e4a43fb1_8 = _Cell(value_8)
        value_10 = local_t2p_l1889_15e4a43fb1_8
        value_11 = value_10
        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_4, value_11, True)
        local_t2p_l1890_ed09ee3299_12 = value_12
        value_14 = local_t2p_l1890_ed09ee3299_12
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "length", True)
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_15, True)
        local_t2p_l1891_a5f4bf42ff_16 = value_16
        value_18 = local_t2p_l1891_a5f4bf42ff_16
        value_19 = value_18 < 0.0
        if value_19:
            local_t2p_l1891_a5f4bf42ff_16 = 0.0
        else:
            pass
        value_20 = local_t2p_l1891_a5f4bf42ff_16
        value_21 = value_20 > 9007199254740991.0
        if value_21:
            local_t2p_l1891_a5f4bf42ff_16 = 9007199254740991.0
        else:
            pass
        value_22 = local_t2p_l1888_4a70e2bfc5_1
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 0.0, True)
        value_24 = local_t2p_l1891_a5f4bf42ff_16
        value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c(state, value_23, value_24, 0.0, True)
        local_t2p_l1892_7e834fefd5_25 = value_25
        value_27 = local_t2p_l1888_4a70e2bfc5_1
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = len(value_28.cells)
        value_30 = int(value_29) & ((1 << 64) - 1)
        value_31 = float(value_30)
        value_32 = value_31 > 2.0
        if value_32:
            value_34 = local_t2p_l1888_4a70e2bfc5_1
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = len(value_35.cells)
            value_37 = int(value_36) & ((1 << 64) - 1)
            value_38 = float(value_37)
            value_39 = value_38 - 2.0
            value_33 = value_39
        else:
            value_33 = 0.0
        local_t2p_l1893_8b144a1ce0_39 = value_33
        local_t2p_l1894_2c10ac8920_40 = 0.0
        value_42 = local_t2p_l1888_4a70e2bfc5_1
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        value_44 = len(value_43.cells)
        value_45 = int(value_44) & ((1 << 64) - 1)
        value_46 = float(value_45)
        value_47 = value_46 == 1.0
        if value_47:
            value_48 = local_t2p_l1891_a5f4bf42ff_16
            value_49 = local_t2p_l1892_7e834fefd5_25
            value_50 = value_48 - value_49
            local_t2p_l1894_2c10ac8920_40 = value_50
        else:
            value_51 = local_t2p_l1888_4a70e2bfc5_1
            if value_51 is None:
                raise PortableFault(1, None)
            value_52 = value_51._value if not value_51._state else value_51.get()
            value_53 = len(value_52.cells)
            value_54 = int(value_53) & ((1 << 64) - 1)
            value_55 = float(value_54)
            value_56 = value_55 > 1.0
            if value_56:
                value_57 = local_t2p_l1888_4a70e2bfc5_1
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57._value if not value_57._state else value_57.get()
                value_59 = 1.0
                if math.isnan(value_59):
                    value_59 = 0
                elif math.isinf(value_59):
                    value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                else:
                    value_59 = int(value_59)
                value_60 = int(value_59) & ((1 << 64) - 1)
                if value_60 < 0 or value_60 >= len(value_58.cells):
                    raise PortableFault(1, None)
                value_61 = value_58.cells[value_60]
                value_61 = value_61._value if not value_61._state else value_61.get()
                value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_61, True)
                local_t2p_l1894_2c10ac8920_40 = value_62
                value_63 = local_t2p_l1894_2c10ac8920_40
                value_64 = value_63 < 0.0
                if value_64:
                    local_t2p_l1894_2c10ac8920_40 = 0.0
                else:
                    pass
                value_65 = local_t2p_l1894_2c10ac8920_40
                value_66 = local_t2p_l1891_a5f4bf42ff_16
                value_67 = local_t2p_l1892_7e834fefd5_25
                value_68 = value_66 - value_67
                value_69 = value_65 > value_68
                if value_69:
                    value_70 = local_t2p_l1891_a5f4bf42ff_16
                    value_71 = local_t2p_l1892_7e834fefd5_25
                    value_72 = value_70 - value_71
                    local_t2p_l1894_2c10ac8920_40 = value_72
                else:
                    pass
            else:
                pass
        value_73 = local_t2p_l1891_a5f4bf42ff_16
        value_74 = local_t2p_l1893_8b144a1ce0_39
        value_75 = value_73 + value_74
        value_76 = local_t2p_l1894_2c10ac8920_40
        value_77 = value_75 - value_76
        value_78 = value_77 > 9007199254740991.0
        if value_78:
            value_79 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Invalid array length", True)
            return value_79
        else:
            pass
        value_80 = local_t2p_l1890_ed09ee3299_12
        value_81 = local_t2p_l1894_2c10ac8920_40
        value_82 = unit_8bbb157562b1.fn_t2p_rt_core_ts_arraySpeciesCreate_199152_13b497f421(state, value_80, value_81, True)
        local_t2p_l1895_7046e2934f_82 = value_82
        local_t2p_l1896_d8e19aa529_83 = 0.0
        while True:
            value_85 = local_t2p_l1896_d8e19aa529_83
            value_86 = local_t2p_l1894_2c10ac8920_40
            value_87 = value_85 < value_86
            value_88 = value_87
            if not value_88:
                break
            try:
                value_89 = local_t2p_l1892_7e834fefd5_25
                value_90 = local_t2p_l1896_d8e19aa529_83
                value_91 = value_89 + value_90
                local_t2p_l1897_b3d2fb176d_91 = value_91
                value_93 = local_t2p_l1897_b3d2fb176d_91
                value_94 = value_93 == 0.0
                if value_94:
                    value_95 = "0"
                else:
                    value_96 = local_t2p_l1897_b3d2fb176d_91
                    value_97 = _t2p_float_text(value_96, 64, "Decimal")
                    value_95 = value_97
                value_98 = value_95
                value_99 = "" + value_98
                value_100 = value_99
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
                local_t2p_l1898_567562dcd4_101 = value_101
                value_103 = local_t2p_l1890_ed09ee3299_12
                value_104 = local_t2p_l1898_567562dcd4_101
                value_105 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_103, value_104, True)
                if value_105:
                    value_106 = local_t2p_l1895_7046e2934f_82
                    value_107 = local_t2p_l1896_d8e19aa529_83
                    local_t2p_l1899_e0223ac5aa_107 = value_107
                    value_109 = local_t2p_l1899_e0223ac5aa_107
                    value_110 = value_109 == 0.0
                    if value_110:
                        value_111 = "0"
                    else:
                        value_112 = local_t2p_l1899_e0223ac5aa_107
                        value_113 = _t2p_float_text(value_112, 64, "Decimal")
                        value_111 = value_113
                    value_114 = value_111
                    value_115 = "" + value_114
                    value_116 = value_115
                    value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                    value_118 = local_t2p_l1890_ed09ee3299_12
                    value_119 = local_t2p_l1898_567562dcd4_101
                    value_120 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_118, value_119, True)
                    value_121 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_106, value_117, value_120, True)
                else:
                    value_122 = local_t2p_l1895_7046e2934f_82
                    value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_missingArraySpeciesElemen_d6a630d534(state, value_122, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_124 = local_t2p_l1896_d8e19aa529_83
                value_125 = value_124 + 1.0
                local_t2p_l1896_d8e19aa529_83 = value_125
            except _Continue:
                continue
            except _Break:
                break
        value_126 = local_t2p_l1895_7046e2934f_82
        value_127 = local_t2p_l1894_2c10ac8920_40
        value_128 = value_127
        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_128,))
        value_130 = fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_126, "length", value_129, True)
        value_131 = local_t2p_l1890_ed09ee3299_12
        value_132 = local_t2p_l1891_a5f4bf42ff_16
        value_133 = local_t2p_l1892_7e834fefd5_25
        value_134 = local_t2p_l1894_2c10ac8920_40
        value_135 = local_t2p_l1893_8b144a1ce0_39
        value_136 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d(state, value_131, value_132, value_133, value_134, value_135, True)
        local_t2p_l1900_6b9eb2f883_136 = 0.0
        while True:
            value_138 = local_t2p_l1900_6b9eb2f883_136
            value_139 = local_t2p_l1893_8b144a1ce0_39
            value_140 = value_138 < value_139
            value_141 = value_140
            if not value_141:
                break
            try:
                value_142 = local_t2p_l1890_ed09ee3299_12
                value_143 = local_t2p_l1892_7e834fefd5_25
                value_144 = local_t2p_l1900_6b9eb2f883_136
                value_145 = value_143 + value_144
                value_146 = local_t2p_l1888_4a70e2bfc5_1
                if value_146 is None:
                    raise PortableFault(1, None)
                value_147 = value_146._value if not value_146._state else value_146.get()
                value_148 = local_t2p_l1900_6b9eb2f883_136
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
                value_153 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e(state, value_142, value_145, value_152, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_154 = local_t2p_l1900_6b9eb2f883_136
                value_155 = value_154 + 1.0
                local_t2p_l1900_6b9eb2f883_136 = value_155
            except _Continue:
                continue
            except _Break:
                break
        value_156 = local_t2p_l1890_ed09ee3299_12
        value_157 = local_t2p_l1891_a5f4bf42ff_16
        value_158 = local_t2p_l1894_2c10ac8920_40
        value_159 = value_157 - value_158
        value_160 = local_t2p_l1893_8b144a1ce0_39
        value_161 = value_159 + value_160
        value_162 = value_161
        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_162,))
        value_164 = fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_156, "length", value_163, True)
        value_165 = local_t2p_l1895_7046e2934f_82
        return value_165
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_sortCountAndMakeRun_21689_acced40dc3 = False
def fn_t2p_rt_core_ts_sortCountAndMakeRun_21689_acced40dc3(state, local_t2p_l1946_3867da3718_0, local_t2p_l1947_7d23d56ec0_1, local_t2p_l1948_3a6e1f72a0_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortCountAndMakeRun_21689_acced40dc3"
    if not _by_value:
        local_t2p_l1946_3867da3718_0 = local_t2p_l1946_3867da3718_0._value if not local_t2p_l1946_3867da3718_0._state else local_t2p_l1946_3867da3718_0.get()
        local_t2p_l1947_7d23d56ec0_1 = local_t2p_l1947_7d23d56ec0_1._value if not local_t2p_l1947_7d23d56ec0_1._state else local_t2p_l1947_7d23d56ec0_1.get()
        local_t2p_l1948_3a6e1f72a0_2 = local_t2p_l1948_3a6e1f72a0_2._value if not local_t2p_l1948_3a6e1f72a0_2._state else local_t2p_l1948_3a6e1f72a0_2.get()
    global _linked_fn_t2p_rt_core_ts_sortCountAndMakeRun_21689_acced40dc3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_sortCountAndMakeRun_21689_acced40dc3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_sortCountAndMakeRun_21689_acced40dc3 = True
    try:
        value_4 = local_t2p_l1946_3867da3718_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        local_t2p_l1949_63bca7a4ee_6 = value_6
        value_8 = local_t2p_l1947_7d23d56ec0_1
        value_9 = value_8 + 1.0
        local_t2p_l1950_d33c759ad1_9 = value_9
        value_11 = local_t2p_l1950_d33c759ad1_9
        value_12 = local_t2p_l1948_3a6e1f72a0_2
        value_13 = value_11 == value_12
        if value_13:
            return 1.0
        else:
            pass
        local_t2p_l1951_7cd0ef6037_13 = 2.0
        value_15 = local_t2p_l1949_63bca7a4ee_6
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = local_t2p_l1950_d33c759ad1_9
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
        local_t2p_l1952_f207d3ada9_20 = value_20
        value_22 = local_t2p_l1946_3867da3718_0
        value_23 = local_t2p_l1952_f207d3ada9_20
        value_24 = local_t2p_l1949_63bca7a4ee_6
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = local_t2p_l1950_d33c759ad1_9
        value_27 = value_26 - 1.0
        value_28 = value_27
        if math.isnan(value_28):
            value_28 = 0
        elif math.isinf(value_28):
            value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
        else:
            value_28 = int(value_28)
        value_29 = int(value_28) & ((1 << 64) - 1)
        if value_29 < 0 or value_29 >= len(value_25.cells):
            raise PortableFault(1, None)
        value_30 = value_25.cells[value_29]
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_22, value_23, value_30, True)
        value_32 = value_31 < 0.0
        local_t2p_l1953_75368baa4c_32 = value_32
        value_34 = local_t2p_l1952_f207d3ada9_20
        local_t2p_l1954_9e156839e7_34 = _Cell(value_34)
        value_36 = local_t2p_l1950_d33c759ad1_9
        value_37 = value_36 + 1.0
        local_t2p_l1955_a305959a88_37 = value_37
        while True:
            value_39 = local_t2p_l1955_a305959a88_37
            value_40 = local_t2p_l1948_3a6e1f72a0_2
            value_41 = value_39 < value_40
            value_42 = value_41
            if not value_42:
                break
            try:
                value_43 = local_t2p_l1949_63bca7a4ee_6
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43._value if not value_43._state else value_43.get()
                value_45 = local_t2p_l1955_a305959a88_37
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
                local_t2p_l1956_42b7cc1990_48 = value_48
                value_50 = local_t2p_l1946_3867da3718_0
                value_51 = local_t2p_l1956_42b7cc1990_48
                value_52 = local_t2p_l1954_9e156839e7_34._value if not local_t2p_l1954_9e156839e7_34._state else local_t2p_l1954_9e156839e7_34.get()
                value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_50, value_51, value_52, True)
                local_t2p_l1957_1d4b5b89c9_53 = value_53
                value_55 = local_t2p_l1953_75368baa4c_32
                if value_55:
                    value_56 = local_t2p_l1957_1d4b5b89c9_53
                    value_57 = value_56 >= 0.0
                    if value_57:
                        raise _Break()
                    else:
                        pass
                else:
                    value_58 = local_t2p_l1957_1d4b5b89c9_53
                    value_59 = value_58 < 0.0
                    if value_59:
                        raise _Break()
                    else:
                        pass
                value_60 = local_t2p_l1956_42b7cc1990_48
                local_t2p_l1954_9e156839e7_34._value = value_60
                local_t2p_l1954_9e156839e7_34._state = 0
                value_61 = local_t2p_l1951_7cd0ef6037_13
                value_62 = value_61 + 1.0
                local_t2p_l1951_7cd0ef6037_13 = value_62
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_63 = local_t2p_l1955_a305959a88_37
                value_64 = value_63 + 1.0
                local_t2p_l1955_a305959a88_37 = value_64
            except _Continue:
                continue
            except _Break:
                break
        value_65 = local_t2p_l1953_75368baa4c_32
        if value_65:
            value_66 = local_t2p_l1947_7d23d56ec0_1
            local_t2p_l1958_64a041347a_66 = value_66
            value_68 = local_t2p_l1947_7d23d56ec0_1
            value_69 = local_t2p_l1951_7cd0ef6037_13
            value_70 = value_68 + value_69
            value_71 = value_70 - 1.0
            local_t2p_l1959_956617fd9c_71 = value_71
            while True:
                value_73 = local_t2p_l1958_64a041347a_66
                value_74 = local_t2p_l1959_956617fd9c_71
                value_75 = value_73 < value_74
                value_76 = value_75
                if not value_76:
                    break
                try:
                    value_77 = local_t2p_l1949_63bca7a4ee_6
                    if value_77 is None:
                        raise PortableFault(1, None)
                    value_78 = value_77._value if not value_77._state else value_77.get()
                    value_79 = local_t2p_l1958_64a041347a_66
                    value_80 = value_79
                    if math.isnan(value_80):
                        value_80 = 0
                    elif math.isinf(value_80):
                        value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                    else:
                        value_80 = int(value_80)
                    value_81 = int(value_80) & ((1 << 64) - 1)
                    if value_81 < 0 or value_81 >= len(value_78.cells):
                        raise PortableFault(1, None)
                    value_82 = value_78.cells[value_81]
                    value_82 = value_82._value if not value_82._state else value_82.get()
                    local_t2p_l1960_1baf76544d_82 = value_82
                    value_84 = None
                    try:
                        value_86 = local_t2p_l1949_63bca7a4ee_6
                        if value_86 is None:
                            raise PortableFault(1, None)
                        value_87 = value_86._value if not value_86._state else value_86.get()
                        value_85 = value_87
                    except PortableFault as value_88:
                        value_84 = value_88
                        value_85 = None
                    value_89 = local_t2p_l1958_64a041347a_66
                    value_90 = value_89
                    if math.isnan(value_90):
                        value_90 = 0
                    elif math.isinf(value_90):
                        value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                    else:
                        value_90 = int(value_90)
                    value_91 = int(value_90) & ((1 << 64) - 1)
                    value_92 = local_t2p_l1949_63bca7a4ee_6
                    if value_92 is None:
                        raise PortableFault(1, None)
                    value_93 = value_92._value if not value_92._state else value_92.get()
                    value_94 = local_t2p_l1959_956617fd9c_71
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
                    value_98 = None
                    try:
                        value_100 = local_t2p_l1949_63bca7a4ee_6
                        if value_100 is None:
                            raise PortableFault(1, None)
                        value_101 = value_100._value if not value_100._state else value_100.get()
                        value_99 = value_101
                    except PortableFault as value_102:
                        value_98 = value_102
                        value_99 = None
                    value_103 = local_t2p_l1959_956617fd9c_71
                    value_104 = value_103
                    if math.isnan(value_104):
                        value_104 = 0
                    elif math.isinf(value_104):
                        value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                    else:
                        value_104 = int(value_104)
                    value_105 = int(value_104) & ((1 << 64) - 1)
                    value_106 = local_t2p_l1960_1baf76544d_82
                    if value_98 is not None:
                        raise value_98
                    if value_105 < 0 or value_105 >= len(value_99.cells):
                        raise PortableFault(1, None)
                    value_99.cells[value_105].value = value_106
                    value_107 = local_t2p_l1958_64a041347a_66
                    value_108 = value_107 + 1.0
                    local_t2p_l1958_64a041347a_66 = value_108
                    value_109 = local_t2p_l1959_956617fd9c_71
                    value_110 = value_109 - 1.0
                    local_t2p_l1959_956617fd9c_71 = value_110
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
        else:
            pass
        value_111 = local_t2p_l1951_7cd0ef6037_13
        return value_111
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a = False
def fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a(state, local_t2p_l2069_8a3b829e20_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a"
    if not _by_value:
        local_t2p_l2069_8a3b829e20_0 = local_t2p_l2069_8a3b829e20_0._value if not local_t2p_l2069_8a3b829e20_0._state else local_t2p_l2069_8a3b829e20_0.get()
    global _linked_fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a = True
    try:
        value_2 = local_t2p_l2069_8a3b829e20_0
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, "length", True)
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_3, True)
        local_t2p_l2070_dfad6d69bb_4 = value_4
        value_6 = local_t2p_l2070_dfad6d69bb_4
        value_7 = value_6 < 0.0
        if value_7:
            local_t2p_l2070_dfad6d69bb_4 = 0.0
        else:
            pass
        value_8 = local_t2p_l2070_dfad6d69bb_4
        value_9 = value_8 > 9007199254740991.0
        if value_9:
            local_t2p_l2070_dfad6d69bb_4 = 9007199254740991.0
        else:
            pass
        value_10 = local_t2p_l2070_dfad6d69bb_4
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_boundArguments_233595____e9ae2b4ee9(state, local_t2p_l2125_8e365ce96a_0, local_t2p_l2126_883c1cfee5_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_boundArguments_233595____e9ae2b4ee9"
    if not _by_value:
        local_t2p_l2125_8e365ce96a_0 = local_t2p_l2125_8e365ce96a_0._value if not local_t2p_l2125_8e365ce96a_0._state else local_t2p_l2125_8e365ce96a_0.get()
        local_t2p_l2126_883c1cfee5_1 = local_t2p_l2126_883c1cfee5_1._value if not local_t2p_l2126_883c1cfee5_1._state else local_t2p_l2126_883c1cfee5_1.get()
    try:
        value_3 = _Vector([], 0)
        local_t2p_l2127_9e69c2e225_3 = _Cell(value_3)
        value_5 = local_t2p_l2127_9e69c2e225_3
        value_6 = value_5
        local_t2p_l2128_b9cd7f34da_6 = value_6
        local_t2p_l2129_037c0c526d_7 = 0.0
        while True:
            value_9 = local_t2p_l2129_037c0c526d_7
            value_10 = local_t2p_l2125_8e365ce96a_0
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
                value_17 = local_t2p_l2128_b9cd7f34da_6
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l2125_8e365ce96a_0
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l2129_037c0c526d_7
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
                value_25 = value_18.capacity
                try:
                    value_18.cells.append(_Cell(value_24))
                    value_26 = len(value_18.cells)
                    value_18.capacity = value_25 if value_26 <= value_25 else max(value_26, max(1, value_25 * 2))
                    if value_18.capacity != value_25:
                        value_18.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_27 = local_t2p_l2129_037c0c526d_7
                value_28 = value_27 + 1.0
                local_t2p_l2129_037c0c526d_7 = value_28
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l2130_58ab0aff0d_28 = 0.0
        while True:
            value_30 = local_t2p_l2130_58ab0aff0d_28
            value_31 = local_t2p_l2126_883c1cfee5_1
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
                value_38 = local_t2p_l2128_b9cd7f34da_6
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = local_t2p_l2126_883c1cfee5_1
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = local_t2p_l2130_58ab0aff0d_28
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
                value_46 = value_39.capacity
                try:
                    value_39.cells.append(_Cell(value_45))
                    value_47 = len(value_39.cells)
                    value_39.capacity = value_46 if value_47 <= value_46 else max(value_47, max(1, value_46 * 2))
                    if value_39.capacity != value_46:
                        value_39.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_48 = local_t2p_l2130_58ab0aff0d_28
                value_49 = value_48 + 1.0
                local_t2p_l2130_58ab0aff0d_28 = value_49
            except _Continue:
                continue
            except _Break:
                break
        value_50 = local_t2p_l2128_b9cd7f34da_6
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_installRestrictedFunction_a5ada375bd = False
def fn_t2p_rt_core_ts_installRestrictedFunction_a5ada375bd(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_installRestrictedFunction_a5ada375bd"
    global _linked_fn_t2p_rt_core_ts_installRestrictedFunction_a5ada375bd, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_installRestrictedFunction_a5ada375bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_installRestrictedFunction_a5ada375bd = True
    try:
        value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
        value_4 = ""
        def value_5():
            def invoke(argument0, argument1):
                return unit_8bbb157562b1.fn_t2p_rt_core_ts_restrictedFunctionPropert_a62edf41f3(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_5()
            return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_restrictedFunctionPropert_a62edf41f3, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_restrictedFunctionPropert_a62edf41f3), (state, ))
        value_6 = value_5()
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(9, (value_4, value_7,))
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_8, True)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_10,))
        local_t2p_l2426_d559016a14_11 = value_11
        value_13 = local_t2p_l2426_d559016a14_11
        if value_13.tag != 7:
            raise PortableFault(1, None)
        value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
        value_15 = 0.0
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_15,))
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_14, "length", value_16, False, False, False, True)
        value_18 = local_t2p_l2426_d559016a14_11
        if value_18.tag != 7:
            raise PortableFault(1, None)
        value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
        value_20 = ""
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_19, "name", value_21, False, False, False, True)
        value_23 = None
        try:
            value_25 = local_t2p_l2426_d559016a14_11
            if value_25.tag != 7:
                raise PortableFault(1, None)
            value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_24 = value_27
        except PortableFault as value_28:
            value_23 = value_28
            value_24 = None
        if value_23 is not None:
            raise value_23
        value_24._cell(9).value = False
        value_29 = local_t2p_l2426_d559016a14_11
        state.global_t2p_rt_core_ts_restrictedFunctionThrower_b8fc61d7f6.value = value_29
        value_30 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = local_t2p_l2426_d559016a14_11
        value_32 = local_t2p_l2426_d559016a14_11
        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_30, "caller", value_31, value_32, False, True)
        value_34 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_34 = value_34._value if not value_34._state else value_34.get()
        value_35 = local_t2p_l2426_d559016a14_11
        value_36 = local_t2p_l2426_d559016a14_11
        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_34, "arguments", value_35, value_36, False, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272569____02a571ea68 = False
def fn_t2p_rt_core_ts_t2p_top_272569____02a571ea68(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272569____02a571ea68"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272569____02a571ea68, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272569____02a571ea68:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272569____02a571ea68 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_73e301235121.fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_73e301235121.fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "push", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273021____8b11b2fd7f = False
def fn_t2p_rt_core_ts_t2p_top_273021____8b11b2fd7f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273021____8b11b2fd7f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273021____8b11b2fd7f, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273021____8b11b2fd7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273021____8b11b2fd7f = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayFlatMap_201758____34a743015c(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayFlatMap_201758____34a743015c, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayFlatMap_201758____34a743015c), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "flatMap", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273303____af64a50b22 = False
def fn_t2p_rt_core_ts_t2p_top_273303____af64a50b22(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273303____af64a50b22"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273303____af64a50b22, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273303____af64a50b22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_273303____af64a50b22 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_de618a50001c.fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "findLast", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273758____5a86655eb9 = False
def fn_t2p_rt_core_ts_t2p_top_273758____5a86655eb9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273758____5a86655eb9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273758____5a86655eb9, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273758____5a86655eb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_273758____5a86655eb9 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_f3e69b8f1871.fn_t2p_rt_core_ts_arraySort_229668____5298785955(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_arraySort_229668____5298785955, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_arraySort_229668____5298785955), (state, ))
        value_3 = value_2()
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "sort", 1.0, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "sort", value_4, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274605____edd5f19f34 = False
def fn_t2p_rt_core_ts_t2p_top_274605____edd5f19f34(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274605____edd5f19f34"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274605____edd5f19f34, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274605____edd5f19f34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274605____edd5f19f34 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringSubstring_169873____f543297081(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringSubstring_169873____f543297081, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringSubstring_169873____f543297081), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "substring", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setEntries_278603____0a0dcb0f4a = False
def fn_t2p_rt_core_ts_setEntries_278603____0a0dcb0f4a(state, local_t2p_l2457_9f6f6f6ea3_0, local_t2p_l2458_3038aeeae7_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_setEntries_278603____0a0dcb0f4a"
    if not _by_value:
        local_t2p_l2457_9f6f6f6ea3_0 = local_t2p_l2457_9f6f6f6ea3_0._value if not local_t2p_l2457_9f6f6f6ea3_0._state else local_t2p_l2457_9f6f6f6ea3_0.get()
    global _linked_fn_t2p_rt_core_ts_setEntries_278603____0a0dcb0f4a, unit_4d89f1d7a209, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_setEntries_278603____0a0dcb0f4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_setEntries_278603____0a0dcb0f4a = True
    try:
        value_3 = local_t2p_l2457_9f6f6f6ea3_0
        value_4 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282(state, value_3, "entries", True)
        value_5 = local_t2p_l2457_9f6f6f6ea3_0
        value_6 = state.global_t2p_rt_core_ts_setIteratorPrototype_2769_1f39d48c7e
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_5, "set-entries", value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_weakSymbolEligible_291379_9df32b210c(state, local_t2p_l2543_a58e259603_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_weakSymbolEligible_291379_9df32b210c"
    if not _by_value:
        local_t2p_l2543_a58e259603_0 = local_t2p_l2543_a58e259603_0._value if not local_t2p_l2543_a58e259603_0._state else local_t2p_l2543_a58e259603_0.get()
    _leaf_result = None
    value_2 = local_t2p_l2543_a58e259603_0
    if value_2 is None:
        raise PortableFault(1, None)
    value_3 = value_2._value if not value_2._state else value_2.get()
    value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
    value_5 = not (value_4)
    _leaf_result = value_5
    return _leaf_result

_linked_fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99 = False
def fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99(state, local_t2p_l2546_dce6c42f17_0, local_t2p_l2547_3033cc2a87_1, local_t2p_l2548_f7114f6555_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99"
    if not _by_value:
        local_t2p_l2546_dce6c42f17_0 = local_t2p_l2546_dce6c42f17_0._value if not local_t2p_l2546_dce6c42f17_0._state else local_t2p_l2546_dce6c42f17_0.get()
        local_t2p_l2547_3033cc2a87_1 = local_t2p_l2547_3033cc2a87_1._value if not local_t2p_l2547_3033cc2a87_1._state else local_t2p_l2547_3033cc2a87_1.get()
        local_t2p_l2548_f7114f6555_2 = local_t2p_l2548_f7114f6555_2._value if not local_t2p_l2548_f7114f6555_2._state else local_t2p_l2548_f7114f6555_2.get()
    global _linked_fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99 = True
    try:
        value_4 = local_t2p_l2546_dce6c42f17_0
        value_5 = value_4.tag
        value_6 = value_5 == 7
        if value_6:
            value_7 = local_t2p_l2546_dce6c42f17_0
            if value_7.tag != 7:
                raise PortableFault(1, None)
            value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
            value_11 = _storage._copy_f170232bf178d6(value_10, False)
            local_t2p_l2549_8e839331d5_11 = value_11
            value_13 = local_t2p_l2547_3033cc2a87_1
            value_14 = value_13 == "WeakMap"
            value_15 = value_14
            if value_14:
                value_16 = local_t2p_l2549_8e839331d5_11
                value_17 = _storage._read_tag_f170232bf178d6(value_16, None)
                value_18 = value_17 == 19
                value_15 = value_18
            if value_15:
                value_19 = local_t2p_l2549_8e839331d5_11
                if value_19.tag != 19:
                    raise PortableFault(1, None)
                value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
                return value_20
            else:
                pass
            value_21 = local_t2p_l2547_3033cc2a87_1
            value_22 = value_21 == "WeakSet"
            value_23 = value_22
            if value_22:
                value_24 = local_t2p_l2549_8e839331d5_11
                value_25 = _storage._read_tag_f170232bf178d6(value_24, None)
                value_26 = value_25 == 20
                value_23 = value_26
            if value_23:
                value_27 = local_t2p_l2549_8e839331d5_11
                if value_27.tag != 20:
                    raise PortableFault(1, None)
                value_28 = (value_27._payload[0] if type(value_27._payload) is tuple else value_27._payload[0].get())
                return value_28
            else:
                pass
        else:
            pass
        value_29 = local_t2p_l2547_3033cc2a87_1
        value_30 = value_29 + ".prototype."
        value_31 = "Method " + value_30
        value_32 = local_t2p_l2548_f7114f6555_2
        value_33 = value_32 + " called on incompatible receiver "
        value_34 = local_t2p_l2546_dce6c42f17_0
        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_34, True)
        value_36 = value_35 + ""
        value_37 = value_33 + value_36
        value_38 = value_31 + value_37
        value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_38, True)
        value_40 = unit_de618a50001c.fn_t2p_rt_core_ts_newWeakStorage_291087____4b0a244f4f(state)
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_collectionAdderDiagnostic_0dc2c8bab2 = False
def fn_t2p_rt_core_ts_collectionAdderDiagnostic_0dc2c8bab2(state, local_t2p_l2606_482246a2f6_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_collectionAdderDiagnostic_0dc2c8bab2"
    if not _by_value:
        local_t2p_l2606_482246a2f6_0 = local_t2p_l2606_482246a2f6_0._value if not local_t2p_l2606_482246a2f6_0._state else local_t2p_l2606_482246a2f6_0.get()
    global _linked_fn_t2p_rt_core_ts_collectionAdderDiagnostic_0dc2c8bab2, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_collectionAdderDiagnostic_0dc2c8bab2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_collectionAdderDiagnostic_0dc2c8bab2 = True
    try:
        value_2 = local_t2p_l2606_482246a2f6_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l2606_482246a2f6_0
            if value_6.tag != 7:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
            value_10 = _storage._read_tag_f170232bf178d6(value_9, None)
            value_11 = value_10 != 12
            value_5 = value_11
        if value_5:
            value_12 = local_t2p_l2606_482246a2f6_0
            value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_12, True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l2606_482246a2f6_0
        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_collectionErrorDataString_1979e47871(state, value_14, "name", True)
        local_t2p_l2607_9cdcf8c05f_15 = value_15
        value_17 = local_t2p_l2606_482246a2f6_0
        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_collectionErrorDataString_1979e47871(state, value_17, "message", True)
        local_t2p_l2608_4d9e846211_18 = value_18
        value_20 = local_t2p_l2607_9cdcf8c05f_15
        value_21 = value_20 == ""
        if value_21:
            value_22 = local_t2p_l2608_4d9e846211_18
            return value_22
        else:
            pass
        value_23 = local_t2p_l2608_4d9e846211_18
        value_24 = value_23 == ""
        if value_24:
            value_25 = local_t2p_l2607_9cdcf8c05f_15
            return value_25
        else:
            pass
        value_26 = local_t2p_l2607_9cdcf8c05f_15
        value_27 = value_26 + ": "
        value_28 = local_t2p_l2608_4d9e846211_18
        value_29 = value_27 + value_28
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_enumerationPresent_319166_dab7364ea7 = False
def fn_t2p_rt_core_ts_enumerationPresent_319166_dab7364ea7(state, local_t2p_l2790_2097b847f2_0, local_t2p_l2791_6cf931f913_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_enumerationPresent_319166_dab7364ea7"
    if not _by_value:
        local_t2p_l2790_2097b847f2_0 = local_t2p_l2790_2097b847f2_0._value if not local_t2p_l2790_2097b847f2_0._state else local_t2p_l2790_2097b847f2_0.get()
        local_t2p_l2791_6cf931f913_1 = local_t2p_l2791_6cf931f913_1._value if not local_t2p_l2791_6cf931f913_1._state else local_t2p_l2791_6cf931f913_1.get()
    global _linked_fn_t2p_rt_core_ts_enumerationPresent_319166_dab7364ea7, unit_232313f05355, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_enumerationPresent_319166_dab7364ea7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_enumerationPresent_319166_dab7364ea7 = True
    try:
        value_3 = local_t2p_l2790_2097b847f2_0
        local_t2p_l2792_6d9003f2f5_3 = _Cell(value_3)
        while True:
            value_5 = local_t2p_l2792_6d9003f2f5_3._value if not local_t2p_l2792_6d9003f2f5_3._state else local_t2p_l2792_6d9003f2f5_3.get()
            value_6 = value_5.tag
            value_7 = value_6 == 7
            value_8 = value_7
            if not value_7:
                value_9 = local_t2p_l2792_6d9003f2f5_3._value if not local_t2p_l2792_6d9003f2f5_3._state else local_t2p_l2792_6d9003f2f5_3.get()
                value_10 = value_9.tag
                value_11 = value_10 == 4
                value_8 = value_11
            value_12 = value_8
            if not value_12:
                break
            try:
                value_13 = local_t2p_l2792_6d9003f2f5_3._value if not local_t2p_l2792_6d9003f2f5_3._state else local_t2p_l2792_6d9003f2f5_3.get()
                value_14 = local_t2p_l2791_6cf931f913_1
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_13, value_14, True)
                if value_15:
                    return True
                else:
                    pass
                value_16 = local_t2p_l2792_6d9003f2f5_3._value if not local_t2p_l2792_6d9003f2f5_3._state else local_t2p_l2792_6d9003f2f5_3.get()
                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_enumerationPrototype_3189_cb10effe49(state, value_16, True)
                local_t2p_l2792_6d9003f2f5_3._value = value_17
                local_t2p_l2792_6d9003f2f5_3._state = 0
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

_linked_fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_d10470dd54 = False
def fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_d10470dd54(state, local_t2p_l2883_26a18b66a6_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_d10470dd54"
    if not _by_value:
        local_t2p_l2883_26a18b66a6_0 = local_t2p_l2883_26a18b66a6_0._value if not local_t2p_l2883_26a18b66a6_0._state else local_t2p_l2883_26a18b66a6_0.get()
    global _linked_fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_d10470dd54, unit_3d0c4d3b503e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_d10470dd54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_d10470dd54 = True
    try:
        value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_3 = _Cell(value_2)
        value_4 = local_t2p_l2883_26a18b66a6_0
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l2884_5eae0c7da6_6 = _Cell(value_6)
        value_8 = local_t2p_l2884_5eae0c7da6_6
        value_9 = value_8
        value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6(state, value_3, value_9, True)
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectPrototypeSet_329085_4f7509e6b3 = False
def fn_t2p_rt_core_ts_objectPrototypeSet_329085_4f7509e6b3(state, local_t2p_l2897_7dd120dcba_0, local_t2p_l2898_8ce9f2b924_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectPrototypeSet_329085_4f7509e6b3"
    if not _by_value:
        local_t2p_l2897_7dd120dcba_0 = local_t2p_l2897_7dd120dcba_0._value if not local_t2p_l2897_7dd120dcba_0._state else local_t2p_l2897_7dd120dcba_0.get()
        local_t2p_l2898_8ce9f2b924_1 = local_t2p_l2898_8ce9f2b924_1._value if not local_t2p_l2898_8ce9f2b924_1._state else local_t2p_l2898_8ce9f2b924_1.get()
    global _linked_fn_t2p_rt_core_ts_objectPrototypeSet_329085_4f7509e6b3, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectPrototypeSet_329085_4f7509e6b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectPrototypeSet_329085_4f7509e6b3 = True
    try:
        value_3 = local_t2p_l2897_7dd120dcba_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_3, True)
        value_5 = local_t2p_l2898_8ce9f2b924_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        local_t2p_l2899_da4f491e27_6 = value_6
        value_8 = local_t2p_l2899_da4f491e27_6
        value_9 = value_8.tag
        value_10 = value_9 == 7
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l2899_da4f491e27_6
            value_13 = value_12.tag
            value_14 = value_13 == 1
            value_11 = value_14
        value_15 = value_11
        if value_11:
            value_16 = local_t2p_l2897_7dd120dcba_0
            value_17 = value_16.tag
            value_18 = value_17 == 7
            value_15 = value_18
        if value_15:
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_20 = local_t2p_l2897_7dd120dcba_0
            value_21 = _Cell(value_20)
            value_22 = local_t2p_l2899_da4f491e27_6
            value_23 = _Cell(value_22)
            value_24 = _Vector([value_21, value_23], 2)
            local_t2p_l2900_6ede755032_24 = _Cell(value_24)
            value_26 = local_t2p_l2900_6ede755032_24
            value_27 = value_26
            value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da(state, value_19, value_27, True)
        else:
            pass
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_defineProperties_333642___ac5e833959 = False
def fn_t2p_rt_core_ts_defineProperties_333642___ac5e833959(state, local_t2p_l2931_cfb537b207_0, local_t2p_l2932_cf62b6983c_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_defineProperties_333642___ac5e833959"
    if not _by_value:
        local_t2p_l2931_cfb537b207_0 = local_t2p_l2931_cfb537b207_0._value if not local_t2p_l2931_cfb537b207_0._state else local_t2p_l2931_cfb537b207_0.get()
        local_t2p_l2932_cf62b6983c_1 = local_t2p_l2932_cf62b6983c_1._value if not local_t2p_l2932_cf62b6983c_1._state else local_t2p_l2932_cf62b6983c_1.get()
    global _linked_fn_t2p_rt_core_ts_defineProperties_333642___ac5e833959, unit_978244ecfe9e, unit_ac2a4879f67a, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_defineProperties_333642___ac5e833959:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_defineProperties_333642___ac5e833959 = True
    try:
        value_3 = local_t2p_l2932_cf62b6983c_1
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_3, True)
        value_5 = fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_4, True)
        local_t2p_l2933_9b1cc9eca3_5 = value_5
        value_7 = _Vector([], 0)
        local_t2p_l2934_7e0236214c_7 = _Cell(value_7)
        value_9 = local_t2p_l2934_7e0236214c_7
        value_10 = value_9
        local_t2p_l2935_618f3a027c_10 = value_10
        value_12 = _Vector([], 0)
        local_t2p_l2936_ce54a83376_12 = _Cell(value_12)
        value_14 = local_t2p_l2936_ce54a83376_12
        value_15 = value_14
        local_t2p_l2937_830ad60c4b_15 = value_15
        local_t2p_l2938_2c4543433e_16 = 0.0
        while True:
            value_18 = local_t2p_l2938_2c4543433e_16
            value_19 = local_t2p_l2933_9b1cc9eca3_5
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = len(value_20.cells)
            value_22 = int(value_21) & ((1 << 64) - 1)
            value_23 = float(value_22)
            value_24 = value_18 < value_23
            value_25 = value_24
            if not value_25:
                break
            try:
                value_26 = local_t2p_l2933_9b1cc9eca3_5
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = local_t2p_l2938_2c4543433e_16
                value_29 = value_28
                if math.isnan(value_29):
                    value_29 = 0
                elif math.isinf(value_29):
                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                else:
                    value_29 = int(value_29)
                value_30 = int(value_29) & ((1 << 64) - 1)
                if value_30 < 0 or value_30 >= len(value_27.cells):
                    raise PortableFault(1, None)
                value_31 = value_27.cells[value_30]
                value_31 = value_31._value if not value_31._state else value_31.get()
                local_t2p_l2939_cce6236fbd_31 = value_31
                value_33 = local_t2p_l2932_cf62b6983c_1
                value_34 = local_t2p_l2939_cce6236fbd_31
                value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f(state, value_33, value_34, True, True)
                if value_35:
                    value_36 = local_t2p_l2937_830ad60c4b_15
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36._value if not value_36._state else value_36.get()
                    value_38 = local_t2p_l2932_cf62b6983c_1
                    value_39 = local_t2p_l2939_cce6236fbd_31
                    value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_38, value_39, True)
                    value_41 = unit_de618a50001c.fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a(state, value_40, True)
                    value_42 = value_37.capacity
                    try:
                        value_37.cells.append(_Cell(value_41))
                        value_43 = len(value_37.cells)
                        value_37.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
                        if value_37.capacity != value_42:
                            value_37.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_44 = local_t2p_l2935_618f3a027c_10
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = local_t2p_l2939_cce6236fbd_31
                    value_47 = value_45.capacity
                    try:
                        value_45.cells.append(_Cell(value_46))
                        value_48 = len(value_45.cells)
                        value_45.capacity = value_47 if value_48 <= value_47 else max(value_48, max(1, value_47 * 2))
                        if value_45.capacity != value_47:
                            value_45.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_49 = local_t2p_l2938_2c4543433e_16
                value_50 = value_49 + 1.0
                local_t2p_l2938_2c4543433e_16 = value_50
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l2940_0287974719_50 = 0.0
        while True:
            value_52 = local_t2p_l2940_0287974719_50
            value_53 = local_t2p_l2935_618f3a027c_10
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_55 = len(value_54.cells)
            value_56 = int(value_55) & ((1 << 64) - 1)
            value_57 = float(value_56)
            value_58 = value_52 < value_57
            value_59 = value_58
            if not value_59:
                break
            try:
                value_60 = local_t2p_l2931_cfb537b207_0
                value_61 = local_t2p_l2935_618f3a027c_10
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61._value if not value_61._state else value_61.get()
                value_63 = local_t2p_l2940_0287974719_50
                value_64 = value_63
                if math.isnan(value_64):
                    value_64 = 0
                elif math.isinf(value_64):
                    value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                else:
                    value_64 = int(value_64)
                value_65 = int(value_64) & ((1 << 64) - 1)
                if value_65 < 0 or value_65 >= len(value_62.cells):
                    raise PortableFault(1, None)
                value_66 = value_62.cells[value_65]
                value_66 = value_66._value if not value_66._state else value_66.get()
                value_67 = local_t2p_l2937_830ad60c4b_15
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_69 = local_t2p_l2940_0287974719_50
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
                value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b(state, value_60, value_66, value_72, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_74 = local_t2p_l2940_0287974719_50
                value_75 = value_74 + 1.0
                local_t2p_l2940_0287974719_50 = value_75
            except _Continue:
                continue
            except _Break:
                break
        value_76 = local_t2p_l2931_cfb537b207_0
        return value_76
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5 = False
def fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, local_t2p_l2941_324546b1cc_0, local_t2p_l2942_6945542912_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5"
    if not _by_value:
        local_t2p_l2942_6945542912_1 = local_t2p_l2942_6945542912_1._value if not local_t2p_l2942_6945542912_1._state else local_t2p_l2942_6945542912_1.get()
    global _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5 = True
    try:
        value_3 = local_t2p_l2942_6945542912_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_4, True)
        local_t2p_l2943_946d118f9d_5 = value_5
        value_7 = local_t2p_l2942_6945542912_1
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 1.0, True)
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_8, True)
        local_t2p_l2944_180957de17_9 = value_9
        value_11 = local_t2p_l2943_946d118f9d_5
        value_12 = value_11.tag
        value_13 = value_12 != 7
        if value_13:
            value_14 = local_t2p_l2943_946d118f9d_5
            value_15 = value_14.tag
            value_16 = value_15 != 4
            value_17 = value_16
            if not value_16:
                value_18 = local_t2p_l2944_180957de17_9
                value_19 = value_18.tag
                value_20 = value_19 != 4
                value_17 = value_20
            if value_17:
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_21
            else:
                pass
            value_22 = local_t2p_l2943_946d118f9d_5
            if value_22.tag != 4:
                raise PortableFault(1, None)
            value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
            value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e(state, value_23, True)
            local_t2p_l2945_7700bec1cd_24 = value_24
            value_26 = local_t2p_l2944_180957de17_9
            if value_26.tag != 4:
                raise PortableFault(1, None)
            value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
            value_28 = fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_27, True)
            local_t2p_l2946_4b03be0aed_28 = value_28
            value_30 = local_t2p_l2944_180957de17_9
            if value_30.tag != 4:
                raise PortableFault(1, None)
            value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
            value_32 = value_31 != "length"
            value_33 = value_32
            if value_32:
                value_34 = local_t2p_l2946_4b03be0aed_28
                value_35 = value_34 < 0.0
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l2946_4b03be0aed_28
                    value_38 = local_t2p_l2945_7700bec1cd_24
                    value_39 = value_37 >= value_38
                    value_36 = value_39
                value_33 = value_36
            if value_33:
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_40
            else:
                pass
            value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l2947_2304b6e4e7_41 = value_41
            value_43 = local_t2p_l2947_2304b6e4e7_41
            value_44 = local_t2p_l2944_180957de17_9
            if value_44.tag != 4:
                raise PortableFault(1, None)
            value_45 = (value_44._payload[0] if type(value_44._payload) is tuple else value_44._payload[0].get())
            value_46 = value_45 == "length"
            if value_46:
                value_48 = local_t2p_l2945_7700bec1cd_24
                value_49 = value_48
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_49,))
                value_47 = value_50
            else:
                value_51 = local_t2p_l2943_946d118f9d_5
                value_52 = local_t2p_l2944_180957de17_9
                value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_51, value_52, True)
                value_47 = value_53
            value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_43, "value", value_47, True)
            value_55 = local_t2p_l2947_2304b6e4e7_41
            value_56 = False
            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
            value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_55, "writable", value_57, True)
            value_59 = local_t2p_l2947_2304b6e4e7_41
            value_60 = local_t2p_l2944_180957de17_9
            if value_60.tag != 4:
                raise PortableFault(1, None)
            value_61 = (value_60._payload[0] if type(value_60._payload) is tuple else value_60._payload[0].get())
            value_62 = value_61 != "length"
            value_63 = value_62
            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
            value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_59, "enumerable", value_64, True)
            value_66 = local_t2p_l2947_2304b6e4e7_41
            value_67 = False
            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
            value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_66, "configurable", value_68, True)
            value_70 = local_t2p_l2947_2304b6e4e7_41
            return value_70
        else:
            pass
        value_71 = local_t2p_l2943_946d118f9d_5
        if value_71.tag != 7:
            raise PortableFault(1, None)
        value_72 = (value_71._payload[0] if type(value_71._payload) is tuple else value_71._payload[0].get())
        if value_72 is None:
            raise PortableFault(1, None)
        value_73 = value_72._value if not value_72._state else value_72.get()
        value_74 = (value_73._fields[6].get() if value_73._addressed & (1 << 6) else value_73._fields[6])
        value_75 = _storage._read_tag_f170232bf178d6(value_74, None)
        value_76 = value_75 == 1
        if value_76:
            value_77 = local_t2p_l2943_946d118f9d_5
            value_78 = local_t2p_l2944_180957de17_9
            value_79 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131(state, value_77, value_78, True)
            return value_79
        else:
            pass
        value_80 = local_t2p_l2943_946d118f9d_5
        if value_80.tag != 7:
            raise PortableFault(1, None)
        value_81 = (value_80._payload[0] if type(value_80._payload) is tuple else value_80._payload[0].get())
        value_82 = local_t2p_l2944_180957de17_9
        value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_81, value_82, True)
        local_t2p_l2948_3345584bce_83 = value_83
        value_85 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2949_a4d4249d01_85 = value_85
        value_87 = local_t2p_l2943_946d118f9d_5
        if value_87.tag != 7:
            raise PortableFault(1, None)
        value_88 = (value_87._payload[0] if type(value_87._payload) is tuple else value_87._payload[0].get())
        if value_88 is None:
            raise PortableFault(1, None)
        value_89 = value_88._value if not value_88._state else value_88.get()
        value_90 = (value_89._fields[6].get() if value_89._addressed & (1 << 6) else value_89._fields[6])
        value_91 = _storage._copy_f170232bf178d6(value_90, False)
        local_t2p_l2950_36737c0ead_91 = value_91
        value_93 = local_t2p_l2950_36737c0ead_91
        value_94 = _storage._read_tag_f170232bf178d6(value_93, None)
        value_95 = value_94 == 33
        if value_95:
            value_96 = local_t2p_l2950_36737c0ead_91
            if value_96.tag != 33:
                raise PortableFault(1, None)
            value_97 = (value_96._payload[0] if type(value_96._payload) is tuple else value_96._payload[0].get())
            value_98 = local_t2p_l2944_180957de17_9
            value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_97, value_98, True)
            local_t2p_l2951_7890f05d04_99 = value_99
            value_101 = local_t2p_l2951_7890f05d04_99
            value_102 = -(1.0)
            value_103 = value_101 == value_102
            if value_103:
                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_104
            else:
                pass
            value_105 = local_t2p_l2951_7890f05d04_99
            value_106 = value_105 >= 0.0
            if value_106:
                value_107 = local_t2p_l2949_a4d4249d01_85
                value_108 = local_t2p_l2950_36737c0ead_91
                if value_108.tag != 33:
                    raise PortableFault(1, None)
                value_109 = (value_108._payload[0] if type(value_108._payload) is tuple else value_108._payload[0].get())
                value_110 = local_t2p_l2951_7890f05d04_99
                value_111 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54(state, value_109, value_110, True)
                value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_107, "value", value_111, True)
                value_113 = local_t2p_l2949_a4d4249d01_85
                value_114 = True
                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_114,))
                value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_113, "writable", value_115, True)
                value_117 = local_t2p_l2949_a4d4249d01_85
                value_118 = True
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_118,))
                value_120 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_117, "enumerable", value_119, True)
                value_121 = local_t2p_l2949_a4d4249d01_85
                value_122 = True
                value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_122,))
                value_124 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_121, "configurable", value_123, True)
                value_125 = local_t2p_l2949_a4d4249d01_85
                return value_125
            else:
                pass
        else:
            pass
        value_126 = local_t2p_l2950_36737c0ead_91
        value_127 = _storage._read_tag_f170232bf178d6(value_126, None)
        value_128 = value_127 == 30
        value_129 = value_128
        if value_128:
            value_130 = local_t2p_l2944_180957de17_9
            value_131 = value_130.tag
            value_132 = value_131 == 4
            value_129 = value_132
        if value_129:
            value_133 = local_t2p_l2950_36737c0ead_91
            if value_133.tag != 30:
                raise PortableFault(1, None)
            value_134 = (value_133._payload[1] if type(value_133._payload) is tuple else value_133._payload[1].get())
            value_135 = local_t2p_l2944_180957de17_9
            if value_135.tag != 4:
                raise PortableFault(1, None)
            value_136 = (value_135._payload[0] if type(value_135._payload) is tuple else value_135._payload[0].get())
            value_137 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_134, value_136, True)
            local_t2p_l2952_3311061a24_137 = value_137
            value_139 = local_t2p_l2952_3311061a24_137
            value_140 = value_139 < 0.0
            if value_140:
                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_141
            else:
                pass
            value_142 = local_t2p_l2949_a4d4249d01_85
            value_143 = local_t2p_l2950_36737c0ead_91
            if value_143.tag != 30:
                raise PortableFault(1, None)
            value_144 = (value_143._payload[0] if type(value_143._payload) is tuple else value_143._payload[0].get())
            if value_144 is None:
                raise PortableFault(1, None)
            value_145 = value_144._value if not value_144._state else value_144.get()
            value_146 = local_t2p_l2952_3311061a24_137
            value_147 = value_146
            if math.isnan(value_147):
                value_147 = 0
            elif math.isinf(value_147):
                value_147 = ((1 << 64) - 1) if value_147 > 0 else 0
            else:
                value_147 = int(value_147)
            value_148 = int(value_147) & ((1 << 64) - 1)
            if value_148 < 0 or value_148 >= len(value_145.cells):
                raise PortableFault(1, None)
            value_149 = value_145.cells[value_148]
            value_149 = value_149._value if not value_149._state else value_149.get()
            value_150 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_149, True, True)
            value_151 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_142, "value", value_150, True)
            value_152 = local_t2p_l2949_a4d4249d01_85
            value_153 = True
            value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_153,))
            value_155 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_152, "writable", value_154, True)
            value_156 = local_t2p_l2949_a4d4249d01_85
            value_157 = True
            value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_157,))
            value_159 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_156, "enumerable", value_158, True)
            value_160 = local_t2p_l2949_a4d4249d01_85
            value_161 = False
            value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_161,))
            value_163 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_160, "configurable", value_162, True)
            value_164 = local_t2p_l2949_a4d4249d01_85
            return value_164
        else:
            pass
        value_165 = local_t2p_l2950_36737c0ead_91
        value_166 = _storage._read_tag_f170232bf178d6(value_165, None)
        value_167 = value_166 == 3
        value_168 = value_167
        if value_167:
            value_169 = local_t2p_l2944_180957de17_9
            value_170 = value_169.tag
            value_171 = value_170 == 4
            value_168 = value_171
        value_172 = value_168
        if value_168:
            value_173 = local_t2p_l2944_180957de17_9
            if value_173.tag != 4:
                raise PortableFault(1, None)
            value_174 = (value_173._payload[0] if type(value_173._payload) is tuple else value_173._payload[0].get())
            value_175 = value_174 == "length"
            value_176 = value_175
            if not value_175:
                value_177 = local_t2p_l2944_180957de17_9
                if value_177.tag != 4:
                    raise PortableFault(1, None)
                value_178 = (value_177._payload[0] if type(value_177._payload) is tuple else value_177._payload[0].get())
                value_179 = fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_178, True)
                value_180 = value_179 >= 0.0
                value_181 = value_180
                if value_180:
                    value_182 = local_t2p_l2944_180957de17_9
                    if value_182.tag != 4:
                        raise PortableFault(1, None)
                    value_183 = (value_182._payload[0] if type(value_182._payload) is tuple else value_182._payload[0].get())
                    value_184 = fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_183, True)
                    value_185 = local_t2p_l2950_36737c0ead_91
                    if value_185.tag != 3:
                        raise PortableFault(1, None)
                    value_186 = (value_185._payload[0] if type(value_185._payload) is tuple else value_185._payload[0].get())
                    if value_186 is None:
                        raise PortableFault(1, None)
                    value_187 = value_186._value if not value_186._state else value_186.get()
                    value_188 = len(value_187.cells)
                    value_189 = int(value_188) & ((1 << 64) - 1)
                    value_190 = float(value_189)
                    value_191 = value_184 < value_190
                    value_181 = value_191
                value_192 = value_181
                if value_181:
                    value_193 = local_t2p_l2950_36737c0ead_91
                    if value_193.tag != 3:
                        raise PortableFault(1, None)
                    value_194 = (value_193._payload[1] if type(value_193._payload) is tuple else value_193._payload[1].get())
                    if value_194 is None:
                        raise PortableFault(1, None)
                    value_195 = value_194._value if not value_194._state else value_194.get()
                    value_196 = local_t2p_l2944_180957de17_9
                    if value_196.tag != 4:
                        raise PortableFault(1, None)
                    value_197 = (value_196._payload[0] if type(value_196._payload) is tuple else value_196._payload[0].get())
                    value_198 = fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_197, True)
                    value_199 = value_198
                    if math.isnan(value_199):
                        value_199 = 0
                    elif math.isinf(value_199):
                        value_199 = ((1 << 64) - 1) if value_199 > 0 else 0
                    else:
                        value_199 = int(value_199)
                    value_200 = int(value_199) & ((1 << 64) - 1)
                    if value_200 < 0 or value_200 >= len(value_195.cells):
                        raise PortableFault(1, None)
                    value_201 = value_195.cells[value_200]
                    value_201 = value_201._value if not value_201._state else value_201.get()
                    value_192 = value_201
                value_176 = value_192
            value_172 = value_176
        if value_172:
            value_202 = local_t2p_l2949_a4d4249d01_85
            value_203 = local_t2p_l2944_180957de17_9
            if value_203.tag != 4:
                raise PortableFault(1, None)
            value_204 = (value_203._payload[0] if type(value_203._payload) is tuple else value_203._payload[0].get())
            value_205 = value_204 == "length"
            if value_205:
                value_207 = local_t2p_l2950_36737c0ead_91
                if value_207.tag != 3:
                    raise PortableFault(1, None)
                value_208 = (value_207._payload[2] if type(value_207._payload) is tuple else value_207._payload[2].get())
                if value_208 is None:
                    raise PortableFault(1, None)
                value_209 = value_208._value if not value_208._state else value_208.get()
                value_210 = (value_209._fields[0].get() if value_209._addressed & (1 << 0) else value_209._fields[0])
                value_211 = value_210
                value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_211,))
                value_206 = value_212
            else:
                value_213 = local_t2p_l2950_36737c0ead_91
                if value_213.tag != 3:
                    raise PortableFault(1, None)
                value_214 = (value_213._payload[0] if type(value_213._payload) is tuple else value_213._payload[0].get())
                if value_214 is None:
                    raise PortableFault(1, None)
                value_215 = value_214._value if not value_214._state else value_214.get()
                value_216 = local_t2p_l2944_180957de17_9
                if value_216.tag != 4:
                    raise PortableFault(1, None)
                value_217 = (value_216._payload[0] if type(value_216._payload) is tuple else value_216._payload[0].get())
                value_218 = fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_217, True)
                value_219 = value_218
                if math.isnan(value_219):
                    value_219 = 0
                elif math.isinf(value_219):
                    value_219 = ((1 << 64) - 1) if value_219 > 0 else 0
                else:
                    value_219 = int(value_219)
                value_220 = int(value_219) & ((1 << 64) - 1)
                if value_220 < 0 or value_220 >= len(value_215.cells):
                    raise PortableFault(1, None)
                value_221 = value_215.cells[value_220]
                value_221 = value_221._value if not value_221._state else value_221.get()
                value_206 = value_221
            value_222 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_202, "value", value_206, True)
            value_223 = local_t2p_l2949_a4d4249d01_85
            value_224 = local_t2p_l2944_180957de17_9
            if value_224.tag != 4:
                raise PortableFault(1, None)
            value_225 = (value_224._payload[0] if type(value_224._payload) is tuple else value_224._payload[0].get())
            value_226 = value_225 == "length"
            if value_226:
                value_228 = local_t2p_l2950_36737c0ead_91
                if value_228.tag != 3:
                    raise PortableFault(1, None)
                value_229 = (value_228._payload[2] if type(value_228._payload) is tuple else value_228._payload[2].get())
                if value_229 is None:
                    raise PortableFault(1, None)
                value_230 = value_229._value if not value_229._state else value_229.get()
                value_231 = (value_230._fields[4].get() if value_230._addressed & (1 << 4) else value_230._fields[4])
                value_227 = value_231
            else:
                value_232 = local_t2p_l2950_36737c0ead_91
                if value_232.tag != 3:
                    raise PortableFault(1, None)
                value_233 = (value_232._payload[2] if type(value_232._payload) is tuple else value_232._payload[2].get())
                if value_233 is None:
                    raise PortableFault(1, None)
                value_234 = value_233._value if not value_233._state else value_233.get()
                value_235 = (value_234._fields[2].get() if value_234._addressed & (1 << 2) else value_234._fields[2])
                value_236 = not (value_235)
                value_227 = value_236
            value_237 = value_227
            value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_237,))
            value_239 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_223, "writable", value_238, True)
            value_240 = local_t2p_l2949_a4d4249d01_85
            value_241 = local_t2p_l2944_180957de17_9
            if value_241.tag != 4:
                raise PortableFault(1, None)
            value_242 = (value_241._payload[0] if type(value_241._payload) is tuple else value_241._payload[0].get())
            value_243 = value_242 != "length"
            value_244 = value_243
            value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_244,))
            value_246 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_240, "enumerable", value_245, True)
            value_247 = local_t2p_l2949_a4d4249d01_85
            value_248 = local_t2p_l2944_180957de17_9
            if value_248.tag != 4:
                raise PortableFault(1, None)
            value_249 = (value_248._payload[0] if type(value_248._payload) is tuple else value_248._payload[0].get())
            value_250 = value_249 != "length"
            value_251 = value_250
            if value_250:
                value_252 = local_t2p_l2950_36737c0ead_91
                if value_252.tag != 3:
                    raise PortableFault(1, None)
                value_253 = (value_252._payload[2] if type(value_252._payload) is tuple else value_252._payload[2].get())
                if value_253 is None:
                    raise PortableFault(1, None)
                value_254 = value_253._value if not value_253._state else value_253.get()
                value_255 = (value_254._fields[3].get() if value_254._addressed & (1 << 3) else value_254._fields[3])
                value_256 = not (value_255)
                value_251 = value_256
            value_257 = value_251
            value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_257,))
            value_259 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_247, "configurable", value_258, True)
            value_260 = local_t2p_l2949_a4d4249d01_85
            return value_260
        else:
            pass
        value_261 = local_t2p_l2948_3345584bce_83
        value_262 = value_261 < 0.0
        if value_262:
            value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_263
        else:
            pass
        value_264 = local_t2p_l2943_946d118f9d_5
        if value_264.tag != 7:
            raise PortableFault(1, None)
        value_265 = (value_264._payload[0] if type(value_264._payload) is tuple else value_264._payload[0].get())
        if value_265 is None:
            raise PortableFault(1, None)
        value_266 = value_265._value if not value_265._state else value_265.get()
        value_267 = (value_266._fields[3].get() if value_266._addressed & (1 << 3) else value_266._fields[3])
        if value_267 is None:
            raise PortableFault(1, None)
        value_268 = value_267._value if not value_267._state else value_267.get()
        value_269 = local_t2p_l2948_3345584bce_83
        value_270 = value_269
        if math.isnan(value_270):
            value_270 = 0
        elif math.isinf(value_270):
            value_270 = ((1 << 64) - 1) if value_270 > 0 else 0
        else:
            value_270 = int(value_270)
        value_271 = int(value_270) & ((1 << 64) - 1)
        if value_271 < 0 or value_271 >= len(value_268.cells):
            raise PortableFault(1, None)
        value_272 = value_268.cells[value_271]
        value_272 = value_272._value if not value_272._state else value_272.get()
        local_t2p_l2953_c7bbb82020_272 = value_272
        value_274 = local_t2p_l2943_946d118f9d_5
        if value_274.tag != 7:
            raise PortableFault(1, None)
        value_275 = (value_274._payload[0] if type(value_274._payload) is tuple else value_274._payload[0].get())
        value_276 = local_t2p_l2953_c7bbb82020_272
        value_277 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_materializeGlobalProperty_320782e76d(state, value_275, value_276, True)
        value_278 = local_t2p_l2953_c7bbb82020_272
        if value_278 is None:
            raise PortableFault(1, None)
        value_279 = value_278._value if not value_278._state else value_278.get()
        value_280 = (value_279._fields[8].get() if value_279._addressed & (1 << 8) else value_279._fields[8])
        value_281 = value_280 != ""
        if value_281:
            value_282 = local_t2p_l2953_c7bbb82020_272
            if value_282 is None:
                raise PortableFault(1, None)
            value_283 = value_282._value if not value_282._state else value_282.get()
            value_284 = (value_283._fields[8].get() if value_283._addressed & (1 << 8) else value_283._fields[8])
            value_285 = value_284 + " needs its original builtin descriptor protocol"
            value_286 = "t2p: " + value_285
            value_287 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_286, True)
            return value_287
        else:
            pass
        value_288 = local_t2p_l2953_c7bbb82020_272
        if value_288 is None:
            raise PortableFault(1, None)
        value_289 = value_288._value if not value_288._state else value_288.get()
        value_290 = (value_289._fields[4].get() if value_289._addressed & (1 << 4) else value_289._fields[4])
        if value_290:
            value_291 = local_t2p_l2949_a4d4249d01_85
            value_292 = local_t2p_l2953_c7bbb82020_272
            if value_292 is None:
                raise PortableFault(1, None)
            value_293 = value_292._value if not value_292._state else value_292.get()
            value_294 = (value_293._fields[2].get() if value_293._addressed & (1 << 2) else value_293._fields[2])
            value_295 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_291, "get", value_294, True)
            value_296 = local_t2p_l2949_a4d4249d01_85
            value_297 = local_t2p_l2953_c7bbb82020_272
            if value_297 is None:
                raise PortableFault(1, None)
            value_298 = value_297._value if not value_297._state else value_297.get()
            value_299 = (value_298._fields[3].get() if value_298._addressed & (1 << 3) else value_298._fields[3])
            value_300 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_296, "set", value_299, True)
        else:
            value_301 = local_t2p_l2949_a4d4249d01_85
            value_302 = local_t2p_l2943_946d118f9d_5
            if value_302.tag != 7:
                raise PortableFault(1, None)
            value_303 = (value_302._payload[0] if type(value_302._payload) is tuple else value_302._payload[0].get())
            value_304 = local_t2p_l2953_c7bbb82020_272
            value_305 = unit_de618a50001c.fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931(state, value_303, value_304, True)
            value_306 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_301, "value", value_305, True)
            value_307 = local_t2p_l2949_a4d4249d01_85
            value_308 = local_t2p_l2953_c7bbb82020_272
            if value_308 is None:
                raise PortableFault(1, None)
            value_309 = value_308._value if not value_308._state else value_308.get()
            value_310 = (value_309._fields[6].get() if value_309._addressed & (1 << 6) else value_309._fields[6])
            value_311 = value_310
            value_312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_311,))
            value_313 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_307, "writable", value_312, True)
        value_314 = local_t2p_l2949_a4d4249d01_85
        value_315 = local_t2p_l2953_c7bbb82020_272
        if value_315 is None:
            raise PortableFault(1, None)
        value_316 = value_315._value if not value_315._state else value_315.get()
        value_317 = (value_316._fields[5].get() if value_316._addressed & (1 << 5) else value_316._fields[5])
        value_318 = value_317
        value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_318,))
        value_320 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_314, "enumerable", value_319, True)
        value_321 = local_t2p_l2949_a4d4249d01_85
        value_322 = local_t2p_l2953_c7bbb82020_272
        if value_322 is None:
            raise PortableFault(1, None)
        value_323 = value_322._value if not value_322._state else value_322.get()
        value_324 = (value_323._fields[7].get() if value_323._addressed & (1 << 7) else value_323._fields[7])
        value_325 = value_324
        value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_325,))
        value_327 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_321, "configurable", value_326, True)
        value_328 = local_t2p_l2949_a4d4249d01_85
        return value_328
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8 = False
def fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8(state, local_t2p_l3044_c0e9b8c411_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8"
    if not _by_value:
        local_t2p_l3044_c0e9b8c411_0 = local_t2p_l3044_c0e9b8c411_0._value if not local_t2p_l3044_c0e9b8c411_0._state else local_t2p_l3044_c0e9b8c411_0.get()
    global _linked_fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8 = True
    try:
        value_2 = local_t2p_l3044_c0e9b8c411_0
        value_3 = unit_51fda80c043a.fn_t2p_rt_core_ts_setObjectIntegrity_346678_66b5612a00(state, value_2, True, True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754 = False
def fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754(state, local_t2p_l3049_dcdd7e0113_0, local_t2p_l3050_86be4d9a3c_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754"
    if not _by_value:
        local_t2p_l3050_86be4d9a3c_1 = local_t2p_l3050_86be4d9a3c_1._value if not local_t2p_l3050_86be4d9a3c_1._state else local_t2p_l3050_86be4d9a3c_1.get()
    global _linked_fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754, unit_51fda80c043a, unit_7b3fe7ddb961, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754 = True
    try:
        value_3 = local_t2p_l3050_86be4d9a3c_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l3051_03092fd97d_4 = value_4
        value_6 = local_t2p_l3051_03092fd97d_4
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l3051_03092fd97d_4
            return value_8
        else:
            pass
        value_9 = local_t2p_l3051_03092fd97d_4
        value_10 = value_9.tag
        value_11 = value_10 == 7
        value_12 = value_11
        if value_11:
            value_13 = local_t2p_l3051_03092fd97d_4
            if value_13.tag != 7:
                raise PortableFault(1, None)
            value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
            value_17 = _storage._read_tag_f170232bf178d6(value_16, None)
            value_18 = value_17 == 1
            value_12 = value_18
        if value_12:
            value_19 = "'preventExtensions' on proxy: trap returned falsish"
        else:
            value_19 = "Cannot prevent extensions"
        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19, True)
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDeleteKey_354848____bebc8b4c7c = False
def fn_t2p_rt_core_ts_jsDeleteKey_354848____bebc8b4c7c(state, local_t2p_l3097_bc729bb12d_0, local_t2p_l3098_e963d931f1_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDeleteKey_354848____bebc8b4c7c"
    if not _by_value:
        local_t2p_l3097_bc729bb12d_0 = local_t2p_l3097_bc729bb12d_0._value if not local_t2p_l3097_bc729bb12d_0._state else local_t2p_l3097_bc729bb12d_0.get()
        local_t2p_l3098_e963d931f1_1 = local_t2p_l3098_e963d931f1_1._value if not local_t2p_l3098_e963d931f1_1._state else local_t2p_l3098_e963d931f1_1.get()
    global _linked_fn_t2p_rt_core_ts_jsDeleteKey_354848____bebc8b4c7c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsDeleteKey_354848____bebc8b4c7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsDeleteKey_354848____bebc8b4c7c = True
    try:
        value_3 = local_t2p_l3097_bc729bb12d_0
        value_4 = local_t2p_l3098_e963d931f1_1
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_3, value_4, True, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d = False
def fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d(state, local_t2p_l3188_4fe2df96cb_0, local_t2p_l3189_a2b5e28346_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d"
    if not _by_value:
        local_t2p_l3188_4fe2df96cb_0 = local_t2p_l3188_4fe2df96cb_0._value if not local_t2p_l3188_4fe2df96cb_0._state else local_t2p_l3188_4fe2df96cb_0.get()
        local_t2p_l3189_a2b5e28346_1 = local_t2p_l3189_a2b5e28346_1._value if not local_t2p_l3189_a2b5e28346_1._state else local_t2p_l3189_a2b5e28346_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l3190_f6a9bad66b_3 = _Cell(value_3)
        value_5 = local_t2p_l3190_f6a9bad66b_3
        value_6 = value_5
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_6, True)
        local_t2p_l3191_8c5e46d609_7 = _Cell(value_7)
        value_9 = local_t2p_l3189_a2b5e28346_1
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_13 == 1.0
        value_15 = value_14
        if value_14:
            value_16 = local_t2p_l3189_a2b5e28346_1
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = 0.0
            if math.isnan(value_18):
                value_18 = 0
            elif math.isinf(value_18):
                value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
            else:
                value_18 = int(value_18)
            value_19 = int(value_18) & ((1 << 64) - 1)
            if value_19 < 0 or value_19 >= len(value_17.cells):
                raise PortableFault(1, None)
            value_20 = value_17.cells[value_19]
            value_20 = value_20._value if not value_20._state else value_20.get()
            value_21 = value_20.tag
            value_22 = value_21 == 3
            value_15 = value_22
        if value_15:
            value_23 = local_t2p_l3189_a2b5e28346_1
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = 0.0
            if math.isnan(value_25):
                value_25 = 0
            elif math.isinf(value_25):
                value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
            else:
                value_25 = int(value_25)
            value_26 = int(value_25) & ((1 << 64) - 1)
            if value_26 < 0 or value_26 >= len(value_24.cells):
                raise PortableFault(1, None)
            value_27 = value_24.cells[value_26]
            value_27 = value_27._value if not value_27._state else value_27.get()
            if value_27.tag != 3:
                raise PortableFault(1, None)
            value_28 = (value_27._payload[0] if type(value_27._payload) is tuple else value_27._payload[0].get())
            value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27(state, value_28, True)
            local_t2p_l3191_8c5e46d609_7._value = value_29
            local_t2p_l3191_8c5e46d609_7._state = 0
        else:
            value_30 = _Vector([], 0)
            local_t2p_l3192_06a636a8fc_30 = _Cell(value_30)
            value_32 = local_t2p_l3192_06a636a8fc_30
            value_33 = value_32
            local_t2p_l3193_041b641ba6_33 = value_33
            local_t2p_l3194_6a413ece88_34 = 0.0
            while True:
                value_36 = local_t2p_l3194_6a413ece88_34
                value_37 = local_t2p_l3189_a2b5e28346_1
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
                    value_44 = local_t2p_l3193_041b641ba6_33
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = local_t2p_l3189_a2b5e28346_1
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = local_t2p_l3194_6a413ece88_34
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
                    value_52 = value_45.capacity
                    try:
                        value_45.cells.append(_Cell(value_51))
                        value_53 = len(value_45.cells)
                        value_45.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                        if value_45.capacity != value_52:
                            value_45.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_54 = local_t2p_l3194_6a413ece88_34
                    value_55 = value_54 + 1.0
                    local_t2p_l3194_6a413ece88_34 = value_55
                except _Continue:
                    continue
                except _Break:
                    break
            value_56 = local_t2p_l3193_041b641ba6_33
            value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_56, True)
            local_t2p_l3191_8c5e46d609_7._value = value_57
            local_t2p_l3191_8c5e46d609_7._state = 0
        value_58 = local_t2p_l3188_4fe2df96cb_0
        value_59 = value_58.tag
        value_60 = value_59 == 7
        value_61 = value_60
        if value_60:
            value_62 = local_t2p_l3191_8c5e46d609_7._value if not local_t2p_l3191_8c5e46d609_7._state else local_t2p_l3191_8c5e46d609_7.get()
            value_63 = value_62.tag
            value_64 = value_63 == 7
            value_61 = value_64
        if value_61:
            value_65 = None
            try:
                value_67 = local_t2p_l3188_4fe2df96cb_0
                if value_67.tag != 7:
                    raise PortableFault(1, None)
                value_68 = (value_67._payload[0] if type(value_67._payload) is tuple else value_67._payload[0].get())
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68._value if not value_68._state else value_68.get()
                value_66 = value_69
            except PortableFault as value_70:
                value_65 = value_70
                value_66 = None
            value_71 = local_t2p_l3191_8c5e46d609_7._value if not local_t2p_l3191_8c5e46d609_7._state else local_t2p_l3191_8c5e46d609_7.get()
            if value_71.tag != 7:
                raise PortableFault(1, None)
            value_72 = (value_71._payload[0] if type(value_71._payload) is tuple else value_71._payload[0].get())
            if value_72 is None:
                raise PortableFault(1, None)
            value_73 = value_72._value if not value_72._state else value_72.get()
            value_74 = (value_73._fields[6].get() if value_73._addressed & (1 << 6) else value_73._fields[6])
            value_75 = _storage._copy_f170232bf178d6(value_74, False)
            if value_65 is not None:
                raise value_65
            value_66._cell(6).value = _storage._store_f170232bf178d6(value_66._cell(6).value, value_75)
            value_76 = local_t2p_l3188_4fe2df96cb_0
            return value_76
        else:
            pass
        value_77 = local_t2p_l3191_8c5e46d609_7._value if not local_t2p_l3191_8c5e46d609_7._state else local_t2p_l3191_8c5e46d609_7.get()
        return value_77
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_isFiniteNumber_378247____5932b362cb(state, local_t2p_l3297_4ae10a3053_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isFiniteNumber_378247____5932b362cb"
    if not _by_value:
        local_t2p_l3297_4ae10a3053_0 = local_t2p_l3297_4ae10a3053_0._value if not local_t2p_l3297_4ae10a3053_0._state else local_t2p_l3297_4ae10a3053_0.get()
    _leaf_result = None
    value_2 = local_t2p_l3297_4ae10a3053_0
    value_3 = local_t2p_l3297_4ae10a3053_0
    value_4 = value_2 == value_3
    value_5 = value_4
    if value_4:
        value_6 = local_t2p_l3297_4ae10a3053_0
        if 0.0 == 0.0:
            value_7 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
        else:
            value_7 = 1.0 / 0.0
        value_8 = value_6 != value_7
        value_5 = value_8
    value_9 = value_5
    if value_5:
        value_10 = local_t2p_l3297_4ae10a3053_0
        value_11 = -(1.0)
        if 0.0 == 0.0:
            value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 0.0))
        else:
            value_12 = value_11 / 0.0
        value_13 = value_10 != value_12
        value_9 = value_13
    _leaf_result = value_9
    return _leaf_result

_linked_fn_t2p_rt_core_ts_roundNumber_378849____cc1a4aa1f8 = False
def fn_t2p_rt_core_ts_roundNumber_378849____cc1a4aa1f8(state, local_t2p_l3302_0fb35d07b8_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_roundNumber_378849____cc1a4aa1f8"
    if not _by_value:
        local_t2p_l3302_0fb35d07b8_0 = local_t2p_l3302_0fb35d07b8_0._value if not local_t2p_l3302_0fb35d07b8_0._state else local_t2p_l3302_0fb35d07b8_0.get()
    global _linked_fn_t2p_rt_core_ts_roundNumber_378849____cc1a4aa1f8, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_roundNumber_378849____cc1a4aa1f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_roundNumber_378849____cc1a4aa1f8 = True
    try:
        value_2 = local_t2p_l3302_0fb35d07b8_0
        value_3 = fn_t2p_rt_core_ts_isFiniteNumber_378247____5932b362cb(state, value_2, True)
        value_4 = not (value_3)
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l3302_0fb35d07b8_0
            value_7 = value_6 == 0.0
            value_5 = value_7
        if value_5:
            value_8 = local_t2p_l3302_0fb35d07b8_0
            return value_8
        else:
            pass
        value_9 = local_t2p_l3302_0fb35d07b8_0
        value_10 = value_9 < 0.0
        value_11 = value_10
        if value_10:
            value_12 = local_t2p_l3302_0fb35d07b8_0
            value_13 = -(0.5)
            value_14 = value_12 >= value_13
            value_11 = value_14
        if value_11:
            value_15 = -(0.0)
            return value_15
        else:
            pass
        value_16 = local_t2p_l3302_0fb35d07b8_0
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_floorNumber_378495____427df9161a(state, value_16, True)
        local_t2p_l3303_ce5fb1c96b_17 = value_17
        value_19 = local_t2p_l3302_0fb35d07b8_0
        value_20 = local_t2p_l3303_ce5fb1c96b_17
        value_21 = value_19 - value_20
        value_22 = value_21 >= 0.5
        if value_22:
            value_24 = local_t2p_l3303_ce5fb1c96b_17
            value_25 = value_24 + 1.0
            value_23 = value_25
        else:
            value_26 = local_t2p_l3303_ce5fb1c96b_17
            value_23 = value_26
        return value_23
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mathClz32_380199____92f933be01 = False
def fn_t2p_rt_core_ts_mathClz32_380199____92f933be01(state, local_t2p_l3320_0f29162ea1_0, local_t2p_l3321_1313c503ec_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mathClz32_380199____92f933be01"
    if not _by_value:
        local_t2p_l3321_1313c503ec_1 = local_t2p_l3321_1313c503ec_1._value if not local_t2p_l3321_1313c503ec_1._state else local_t2p_l3321_1313c503ec_1.get()
    global _linked_fn_t2p_rt_core_ts_mathClz32_380199____92f933be01, unit_4d89f1d7a209, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathClz32_380199____92f933be01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathClz32_380199____92f933be01 = True
    try:
        value_3 = local_t2p_l3321_1313c503ec_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_4, True)
        local_t2p_l3322_67e6dba040_5 = value_5
        value_7 = local_t2p_l3322_67e6dba040_5
        value_8 = value_7 == 0.0
        if value_8:
            value_9 = 32.0
            value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
            return value_10
        else:
            pass
        local_t2p_l3323_94f13788cc_10 = 0.0
        value_12 = local_t2p_l3322_67e6dba040_5
        value_13 = value_12 < 65536.0
        if value_13:
            value_14 = local_t2p_l3323_94f13788cc_10
            value_15 = value_14 + 16.0
            local_t2p_l3323_94f13788cc_10 = value_15
            value_16 = local_t2p_l3322_67e6dba040_5
            value_17 = value_16 * 65536.0
            local_t2p_l3322_67e6dba040_5 = value_17
        else:
            pass
        value_18 = local_t2p_l3322_67e6dba040_5
        value_19 = value_18 < 16777216.0
        if value_19:
            value_20 = local_t2p_l3323_94f13788cc_10
            value_21 = value_20 + 8.0
            local_t2p_l3323_94f13788cc_10 = value_21
            value_22 = local_t2p_l3322_67e6dba040_5
            value_23 = value_22 * 256.0
            local_t2p_l3322_67e6dba040_5 = value_23
        else:
            pass
        value_24 = local_t2p_l3322_67e6dba040_5
        value_25 = value_24 < 268435456.0
        if value_25:
            value_26 = local_t2p_l3323_94f13788cc_10
            value_27 = value_26 + 4.0
            local_t2p_l3323_94f13788cc_10 = value_27
            value_28 = local_t2p_l3322_67e6dba040_5
            value_29 = value_28 * 16.0
            local_t2p_l3322_67e6dba040_5 = value_29
        else:
            pass
        value_30 = local_t2p_l3322_67e6dba040_5
        value_31 = value_30 < 1073741824.0
        if value_31:
            value_32 = local_t2p_l3323_94f13788cc_10
            value_33 = value_32 + 2.0
            local_t2p_l3323_94f13788cc_10 = value_33
            value_34 = local_t2p_l3322_67e6dba040_5
            value_35 = value_34 * 4.0
            local_t2p_l3322_67e6dba040_5 = value_35
        else:
            pass
        value_36 = local_t2p_l3322_67e6dba040_5
        value_37 = value_36 < 2147483648.0
        if value_37:
            value_38 = local_t2p_l3323_94f13788cc_10
            value_39 = value_38 + 1.0
            local_t2p_l3323_94f13788cc_10 = value_39
        else:
            pass
        value_40 = local_t2p_l3323_94f13788cc_10
        value_41 = value_40
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_41,))
        return value_42
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210 = False
def fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210(state, local_t2p_l3549_ce3a1af4fc_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210"
    if not _by_value:
        local_t2p_l3549_ce3a1af4fc_0 = local_t2p_l3549_ce3a1af4fc_0._value if not local_t2p_l3549_ce3a1af4fc_0._state else local_t2p_l3549_ce3a1af4fc_0.get()
    global _linked_fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210 = True
    try:
        value_2 = state.global_t2p_rt_core_ts_realmJobs_404568____41d463a9a7
        value_2 = value_2._value if not value_2._state else value_2.get()
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = local_t2p_l3549_ce3a1af4fc_0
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

_linked_fn_t2p_rt_core_ts_t2p_top_409250____26ef966891 = False
def fn_t2p_rt_core_ts_t2p_top_409250____26ef966891(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409250____26ef966891"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409250____26ef966891, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409250____26ef966891:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_409250____26ef966891 = True
    try:
        value_1 = None
        try:
            value_3 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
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
        value_2._cell(8).value = "String"
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringGlobalCache_15225___3d6d3451ce = False
def fn_t2p_rt_core_ts_stringGlobalCache_15225___3d6d3451ce(state):
    "Generated function: fn_t2p_rt_core_ts_stringGlobalCache_15225___3d6d3451ce"
    global _linked_fn_t2p_rt_core_ts_stringGlobalCache_15225___3d6d3451ce, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringGlobalCache_15225___3d6d3451ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringGlobalCache_15225___3d6d3451ce = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_stackGetter_107438___init_4ee2c5a832 = False
def fn_t2p_rt_core_ts_stackGetter_107438___init_4ee2c5a832(state):
    "Generated function: fn_t2p_rt_core_ts_stackGetter_107438___init_4ee2c5a832"
    global _linked_fn_t2p_rt_core_ts_stackGetter_107438___init_4ee2c5a832, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stackGetter_107438___init_4ee2c5a832:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stackGetter_107438___init_4ee2c5a832 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_symbolGlobalCache_116439__2eea7a28ec = False
def fn_t2p_rt_core_ts_symbolGlobalCache_116439__2eea7a28ec(state):
    "Generated function: fn_t2p_rt_core_ts_symbolGlobalCache_116439__2eea7a28ec"
    global _linked_fn_t2p_rt_core_ts_symbolGlobalCache_116439__2eea7a28ec, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_symbolGlobalCache_116439__2eea7a28ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_symbolGlobalCache_116439__2eea7a28ec = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

def fn_t2p_rt_core_ts_indexedText_162159___init_3314aa08a6(state) -> str:
    "Generated function: fn_t2p_rt_core_ts_indexedText_162159___init_3314aa08a6"
    _leaf_result = None
    _leaf_result = ""
    return _leaf_result

_linked_fn_t2p_rt_core_ts_t2p_top_272469_done___ini_06fba2ee4a = False
def fn_t2p_rt_core_ts_t2p_top_272469_done___ini_06fba2ee4a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272469_done___ini_06fba2ee4a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272469_done___ini_06fba2ee4a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272469_done___ini_06fba2ee4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_272469_done___ini_06fba2ee4a = True
    try:
        value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_272469____0abb14a4a3(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272747_done___ini_b5f52dad53 = False
def fn_t2p_rt_core_ts_t2p_top_272747_done___ini_b5f52dad53(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272747_done___ini_b5f52dad53"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272747_done___ini_b5f52dad53, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272747_done___ini_b5f52dad53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_272747_done___ini_b5f52dad53 = True
    try:
        value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_272747____c02c70c23e(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273207_done___ini_7974980377 = False
def fn_t2p_rt_core_ts_t2p_top_273207_done___ini_7974980377(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273207_done___ini_7974980377"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273207_done___ini_7974980377, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273207_done___ini_7974980377:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_273207_done___ini_7974980377 = True
    try:
        value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_273207____46aef7f80a(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_t2p_top_273303_done___ini_f17bd14ad7(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273303_done___ini_f17bd14ad7"
    try:
        value_1 = fn_t2p_rt_core_ts_t2p_top_273303____af64a50b22(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274185_done___ini_ab825cbf7e = False
def fn_t2p_rt_core_ts_t2p_top_274185_done___ini_ab825cbf7e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274185_done___ini_ab825cbf7e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274185_done___ini_ab825cbf7e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274185_done___ini_ab825cbf7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_274185_done___ini_ab825cbf7e = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_274185____b1cdf75717(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274914_done___ini_7fb7f9cbc2 = False
def fn_t2p_rt_core_ts_t2p_top_274914_done___ini_7fb7f9cbc2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274914_done___ini_7fb7f9cbc2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274914_done___ini_7fb7f9cbc2, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274914_done___ini_7fb7f9cbc2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_274914_done___ini_7fb7f9cbc2 = True
    try:
        value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_274914____15bd270517(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_276511_done___ini_d450927420 = False
def fn_t2p_rt_core_ts_t2p_top_276511_done___ini_d450927420(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276511_done___ini_d450927420"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276511_done___ini_d450927420, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276511_done___ini_d450927420:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_276511_done___ini_d450927420 = True
    try:
        value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_276511____94fc0f3abe(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setIteratorPrototype_2769_a7b638fce8 = False
def fn_t2p_rt_core_ts_setIteratorPrototype_2769_a7b638fce8(state):
    "Generated function: fn_t2p_rt_core_ts_setIteratorPrototype_2769_a7b638fce8"
    global _linked_fn_t2p_rt_core_ts_setIteratorPrototype_2769_a7b638fce8, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_setIteratorPrototype_2769_a7b638fce8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_setIteratorPrototype_2769_a7b638fce8 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_iteratorPrototype_66970___03d9f9f713
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_1, True)
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_2, value_3, True)
        return value_4
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_realmHostInstalled_404937_808381be74(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_realmHostInstalled_404937_808381be74"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result
