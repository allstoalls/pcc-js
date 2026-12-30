# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_stateOf_2451____397f13c357 = False
def fn_t2p_rt_promise_ts_stateOf_2451____397f13c357(state, local_t2p_l5_b0cb50bf84_0, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_stateOf_2451____397f13c357"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
    global _linked_fn_t2p_rt_promise_ts_stateOf_2451____397f13c357, unit_3709fadcad49, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_stateOf_2451____397f13c357:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_stateOf_2451____397f13c357 = True
    try:
        value_2 = local_t2p_l5_b0cb50bf84_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        if value_4:
            value_5 = local_t2p_l5_b0cb50bf84_0
            if value_5.tag != 7:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
            value_9 = _storage._copy_f170232bf178d6(value_8, False)
            local_t2p_l6_67104717c4_9 = value_9
            value_11 = local_t2p_l6_67104717c4_9
            value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
            value_13 = value_12 == 23
            if value_13:
                value_14 = local_t2p_l6_67104717c4_9
                if value_14.tag != 23:
                    raise PortableFault(1, None)
                value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
                return value_15
            else:
                pass
        else:
            pass
        value_16 = local_t2p_l5_b0cb50bf84_0
        value_17 = unit_3709fadcad49.fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721(state, value_16, True)
        value_18 = value_17 + ""
        value_19 = "Method Promise.prototype.then called on incompatible receiver " + value_18
        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19, True)
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_22 = _Vector([], 0)
        local_t2p_l7_cf2c831fd4_22 = _Cell(value_22)
        value_24 = local_t2p_l7_cf2c831fd4_22
        value_25 = value_24
        value_26 = _Vector([], 0)
        local_t2p_l8_73d7c64049_26 = _Cell(value_26)
        value_28 = local_t2p_l8_73d7c64049_26
        value_29 = value_28
        value_30 = -(1.0)
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b(0.0, value_21, value_25, value_29, False, value_30)
        local_t2p_l9_48b1474cb7_31 = _Cell(value_31)
        value_33 = local_t2p_l9_48b1474cb7_31
        value_34 = value_33
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2 = False
def fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
        local_t2p_l11_3de17e38ad_1 = local_t2p_l11_3de17e38ad_1._value if not local_t2p_l11_3de17e38ad_1._state else local_t2p_l11_3de17e38ad_1.get()
        local_t2p_l12_ce5cecb714_2 = local_t2p_l12_ce5cecb714_2._value if not local_t2p_l12_ce5cecb714_2._state else local_t2p_l12_ce5cecb714_2.get()
    global _linked_fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2, unit_4f0fc2f83cfb, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2:
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2 = True
    try:
        value_4 = local_t2p_l10_bfb1783f2d_0
        value_5 = fn_t2p_rt_promise_ts_stateOf_2451____397f13c357(state, value_4, True)
        local_t2p_l13_7c5e0b83ce_5 = value_5
        value_7 = local_t2p_l13_7c5e0b83ce_5
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = value_9 != 0.0
        if value_10:
            return None
        else:
            pass
        value_11 = None
        try:
            value_13 = local_t2p_l13_7c5e0b83ce_5
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_12 = value_14
        except PortableFault as value_15:
            value_11 = value_15
            value_12 = None
        value_16 = local_t2p_l12_ce5cecb714_2
        if value_16:
            value_17 = 2.0
        else:
            value_17 = 1.0
        if value_11 is not None:
            raise value_11
        value_12._cell(0).value = value_17
        value_18 = None
        try:
            value_20 = local_t2p_l13_7c5e0b83ce_5
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_19 = value_21
        except PortableFault as value_22:
            value_18 = value_22
            value_19 = None
        value_23 = local_t2p_l11_3de17e38ad_1
        if value_18 is not None:
            raise value_18
        value_19._cell(1).value = value_23
        value_24 = local_t2p_l12_ce5cecb714_2
        if value_24:
            value_26 = local_t2p_l13_7c5e0b83ce_5
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
            value_25 = value_28
        else:
            value_29 = local_t2p_l13_7c5e0b83ce_5
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = (value_30._fields[2].get() if value_30._addressed & (1 << 2) else value_30._fields[2])
            value_25 = value_31
        local_t2p_l14_1e0578a88a_31 = value_25
        value_33 = None
        try:
            value_35 = local_t2p_l13_7c5e0b83ce_5
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_34 = value_36
        except PortableFault as value_37:
            value_33 = value_37
            value_34 = None
        value_38 = _Vector([], 0)
        local_t2p_l15_c11a0aeb31_38 = _Cell(value_38)
        value_40 = local_t2p_l15_c11a0aeb31_38
        value_41 = value_40
        if value_33 is not None:
            raise value_33
        value_34._cell(2).value = value_41
        value_42 = None
        try:
            value_44 = local_t2p_l13_7c5e0b83ce_5
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_43 = value_45
        except PortableFault as value_46:
            value_42 = value_46
            value_43 = None
        value_47 = _Vector([], 0)
        local_t2p_l16_0ee134e0ea_47 = _Cell(value_47)
        value_49 = local_t2p_l16_0ee134e0ea_47
        value_50 = value_49
        if value_42 is not None:
            raise value_42
        value_43._cell(3).value = value_50
        value_51 = local_t2p_l12_ce5cecb714_2
        value_52 = value_51
        if value_51:
            value_53 = local_t2p_l13_7c5e0b83ce_5
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_55 = (value_54._fields[4].get() if value_54._addressed & (1 << 4) else value_54._fields[4])
            value_56 = not (value_55)
            value_52 = value_56
        if value_52:
            value_57 = None
            try:
                value_59 = local_t2p_l13_7c5e0b83ce_5
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_58 = value_60
            except PortableFault as value_61:
                value_57 = value_61
                value_58 = None
            value_62 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b
            value_62 = value_62._value if not value_62._state else value_62.get()
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_64 = len(value_63.cells)
            value_65 = int(value_64) & ((1 << 64) - 1)
            value_66 = float(value_65)
            if value_57 is not None:
                raise value_57
            value_58._cell(5).value = value_66
            value_67 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b
            value_67 = value_67._value if not value_67._state else value_67.get()
            if value_67 is None:
                raise PortableFault(1, None)
            value_68 = value_67._value if not value_67._state else value_67.get()
            value_69 = local_t2p_l10_bfb1783f2d_0
            value_70 = value_68.capacity
            try:
                value_68.cells.append(_Cell(value_69))
                value_71 = len(value_68.cells)
                value_68.capacity = value_70 if value_71 <= value_70 else max(value_71, max(1, value_70 * 2))
                if value_68.capacity != value_70:
                    value_68.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        local_t2p_l17_abcbcd630c_71 = 0.0
        while True:
            value_73 = local_t2p_l17_abcbcd630c_71
            value_74 = local_t2p_l14_1e0578a88a_31
            if value_74 is None:
                raise PortableFault(1, None)
            value_75 = value_74._value if not value_74._state else value_74.get()
            value_76 = len(value_75.cells)
            value_77 = int(value_76) & ((1 << 64) - 1)
            value_78 = float(value_77)
            value_79 = value_73 < value_78
            value_80 = value_79
            if not value_80:
                break
            try:
                value_81 = local_t2p_l14_1e0578a88a_31
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81._value if not value_81._state else value_81.get()
                value_83 = local_t2p_l17_abcbcd630c_71
                value_84 = value_83
                if math.isnan(value_84):
                    value_84 = 0
                elif math.isinf(value_84):
                    value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                else:
                    value_84 = int(value_84)
                value_85 = int(value_84) & ((1 << 64) - 1)
                if value_85 < 0 or value_85 >= len(value_82.cells):
                    raise PortableFault(1, None)
                value_86 = value_82.cells[value_85]
                value_86 = value_86._value if not value_86._state else value_86.get()
                value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210(state, value_86, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_88 = local_t2p_l17_abcbcd630c_71
                value_89 = value_88 + 1.0
                local_t2p_l17_abcbcd630c_71 = value_89
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b = False
def fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state):
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b, unit_10a897eda7c4
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        _linked_fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b = True
    try:
        value_1 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state)
        value_2 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, value_1, True)
        return value_2
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c = False
def fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c(state, local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c"
    if not _by_value:
        local_t2p_l127_ca7e0756c7_0 = local_t2p_l127_ca7e0756c7_0._value if not local_t2p_l127_ca7e0756c7_0._state else local_t2p_l127_ca7e0756c7_0.get()
        local_t2p_l128_3a025aedb1_1 = local_t2p_l128_3a025aedb1_1._value if not local_t2p_l128_3a025aedb1_1._state else local_t2p_l128_3a025aedb1_1.get()
    global _linked_fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c, unit_10a897eda7c4, unit_3d0c4d3b503e, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c = True
    try:
        value_3 = local_t2p_l127_ca7e0756c7_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Promise.try called on non-object", True)
            raise _Return(value_6)
        else:
            pass
        value_7 = local_t2p_l127_ca7e0756c7_0
        value_8 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, value_7, True)
        local_t2p_l129_56603719a4_8 = value_8
        value_10 = local_t2p_l128_3a025aedb1_1
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        local_t2p_l130_57da4bd172_11 = value_11
        value_13 = _Vector([], 0)
        local_t2p_l131_8161343142_13 = _Cell(value_13)
        value_15 = local_t2p_l131_8161343142_13
        value_16 = value_15
        local_t2p_l132_5f21fb8a24_16 = value_16
        local_t2p_l133_93c8fd8dd5_17 = 1.0
        while True:
            value_19 = local_t2p_l133_93c8fd8dd5_17
            value_20 = local_t2p_l128_3a025aedb1_1
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_25 = value_19 < value_24
            value_26 = value_25
            if not value_26:
                break
            try:
                value_27 = local_t2p_l132_5f21fb8a24_16
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = local_t2p_l128_3a025aedb1_1
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = local_t2p_l133_93c8fd8dd5_17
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
                value_35 = value_28.capacity
                try:
                    value_28.cells.append(_Cell(value_34))
                    value_36 = len(value_28.cells)
                    value_28.capacity = value_35 if value_36 <= value_35 else max(value_36, max(1, value_35 * 2))
                    if value_28.capacity != value_35:
                        value_28.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_37 = local_t2p_l133_93c8fd8dd5_17
                value_38 = value_37 + 1.0
                local_t2p_l133_93c8fd8dd5_17 = value_38
            except _Continue:
                continue
            except _Break:
                break
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l134_a802cd0be7_39 = _Cell(value_39)
        value_41 = None
        try:
            try:
                value_43 = local_t2p_l130_57da4bd172_11
                value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_43, True)
                value_45 = not (value_44)
                if value_45:
                    value_46 = local_t2p_l130_57da4bd172_11
                    value_47 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0(state, value_46, True)
                    value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_47, True)
                else:
                    pass
                value_49 = local_t2p_l130_57da4bd172_11
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_51 = local_t2p_l132_5f21fb8a24_16
                value_52 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_49, value_50, value_51, True)
                local_t2p_l134_a802cd0be7_39._value = value_52
                local_t2p_l134_a802cd0be7_39._state = 0
            except _Thrown as value_42:
                if value_42.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l135_096085a258_52 = _Cell(value_42.value)
                    value_54 = local_t2p_l129_56603719a4_8
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54._value if not value_54._state else value_54.get()
                    value_56 = (value_55._fields[2].get() if value_55._addressed & (1 << 2) else value_55._fields[2])
                    value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_58 = local_t2p_l135_096085a258_52._value if not local_t2p_l135_096085a258_52._state else local_t2p_l135_096085a258_52.get()
                    value_59 = _Cell(value_58)
                    value_60 = _Vector([value_59], 1)
                    local_t2p_l136_ae846fa7aa_60 = _Cell(value_60)
                    value_62 = local_t2p_l136_ae846fa7aa_60
                    value_63 = value_62
                    value_64 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_56, value_57, value_63, True)
                    value_65 = local_t2p_l129_56603719a4_8
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65._value if not value_65._state else value_65.get()
                    value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                    raise _Return(value_67)
                else:
                    raise
        except BaseException as value_42:
            value_41 = value_42
        if not isinstance(value_41, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_41):
                    pass
            except BaseException as value_42:
                value_41 = value_42
        if value_41 is not None:
            raise value_41
        value_68 = local_t2p_l129_56603719a4_8
        if value_68 is None:
            raise PortableFault(1, None)
        value_69 = value_68._value if not value_68._state else value_68.get()
        value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_72 = local_t2p_l134_a802cd0be7_39._value if not local_t2p_l134_a802cd0be7_39._state else local_t2p_l134_a802cd0be7_39.get()
        value_73 = _Cell(value_72)
        value_74 = _Vector([value_73], 1)
        local_t2p_l137_81d478ef98_74 = _Cell(value_74)
        value_76 = local_t2p_l137_81d478ef98_74
        value_77 = value_76
        value_78 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_70, value_71, value_77, True)
        value_79 = local_t2p_l129_56603719a4_8
        if value_79 is None:
            raise PortableFault(1, None)
        value_80 = value_79._value if not value_79._state else value_79.get()
        value_81 = (value_80._fields[0].get() if value_80._addressed & (1 << 0) else value_80._fields[0])
        raise _Return(value_81)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551 = False
def fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551(state):
    "Generated function: fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551"
    global _linked_fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551, unit_1939b7e81368, unit_4d89f1d7a209, unit_4f0fc2f83cfb, unit_51fda80c043a, unit_7b3fe7ddb961, unit_912eeadc70ed, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551 = True
    try:
        value_1 = state.global_t2p_rt_promise_ts_aggregateErrorConstruc_f93819fb71
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return unit_912eeadc70ed.fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(unit_912eeadc70ed.fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48, invoke, clone, state._function_code(unit_912eeadc70ed.fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48), (state, ))
            value_5 = value_4()
            def value_6():
                def invoke(argument0, argument1):
                    return unit_1939b7e81368.fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_6()
                return _Function(unit_1939b7e81368.fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945, invoke, clone, state._function_code(unit_1939b7e81368.fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945), (state, ))
            value_7 = value_6()
            value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, "AggregateError", 2.0, value_5, value_7, True)
            local_t2p_l147_f90dc91665_8 = value_8
            value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
            value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "prototype", True)
            local_t2p_l148_6d4368a803_11 = value_11
            value_13 = local_t2p_l148_6d4368a803_11
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
            value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_13, value_14, True)
            local_t2p_l149_a3697c3e83_15 = value_15
            value_17 = local_t2p_l149_a3697c3e83_15
            value_18 = local_t2p_l147_f90dc91665_8
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_17, "constructor", value_18, False, True, True, True)
            value_20 = local_t2p_l149_a3697c3e83_15
            value_21 = "AggregateError"
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
            value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_20, "name", value_22, False, True, True, True)
            value_24 = local_t2p_l149_a3697c3e83_15
            value_25 = ""
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_24, "message", value_26, False, True, True, True)
            value_28 = local_t2p_l147_f90dc91665_8
            value_29 = value_28.tag
            value_30 = value_29 == 7
            if value_30:
                value_31 = None
                try:
                    value_33 = local_t2p_l147_f90dc91665_8
                    if value_33.tag != 7:
                        raise PortableFault(1, None)
                    value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_32 = value_35
                except PortableFault as value_36:
                    value_31 = value_36
                    value_32 = None
                value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                if value_31 is not None:
                    raise value_31
                value_32._cell(0).value = value_37
                value_38 = local_t2p_l147_f90dc91665_8
                if value_38.tag != 7:
                    raise PortableFault(1, None)
                value_39 = (value_38._payload[0] if type(value_38._payload) is tuple else value_38._payload[0].get())
                value_40 = local_t2p_l149_a3697c3e83_15
                value_41 = value_40
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_41,))
                value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_39, "prototype", value_42, False, False, False, True)
            else:
                pass
            value_44 = local_t2p_l147_f90dc91665_8
            value_45 = value_44.tag
            value_46 = value_45 == 7
            if value_46:
                value_47 = local_t2p_l147_f90dc91665_8
                if value_47.tag != 7:
                    raise PortableFault(1, None)
                value_48 = (value_47._payload[0] if type(value_47._payload) is tuple else value_47._payload[0].get())
                value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_48, "AggregateError", True)
            else:
                pass
            value_50 = local_t2p_l147_f90dc91665_8
            state.global_t2p_rt_promise_ts_aggregateErrorConstruc_f93819fb71.value = value_50
        else:
            pass
        value_51 = state.global_t2p_rt_promise_ts_aggregateErrorConstruc_f93819fb71
        value_51 = value_51._value if not value_51._state else value_51.get()
        return value_51
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c = False
def fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c(state, local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c"
    if not _by_value:
        local_t2p_l227_2d4d13c241_0 = local_t2p_l227_2d4d13c241_0._value if not local_t2p_l227_2d4d13c241_0._state else local_t2p_l227_2d4d13c241_0.get()
        local_t2p_l228_6a7fb1bc94_1 = local_t2p_l228_6a7fb1bc94_1._value if not local_t2p_l228_6a7fb1bc94_1._state else local_t2p_l228_6a7fb1bc94_1.get()
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c, unit_73e301235121, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c = True
    try:
        value_3 = local_t2p_l228_6a7fb1bc94_1
        value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5(state, value_3, True)
        local_t2p_l229_5aaa784563_4 = value_4
        value_6 = None
        try:
            try:
                value_8 = local_t2p_l227_2d4d13c241_0
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.invoke()
            except _Thrown as value_7:
                raise
        except BaseException as value_7:
            value_6 = value_7
        if not isinstance(value_6, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_6):
                    value_10 = local_t2p_l229_5aaa784563_4
                    value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442(state, value_10, True)
            except BaseException as value_7:
                value_6 = value_7
        if value_6 is not None:
            raise value_6
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_12)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_promise_ts_t2p_static_fn_2265____713d9eb5e3(state, local_t2p_l230_8e22a7c75d_0, local_t2p_l231_a364d5672e_1, local_t2p_l232_30d45adcf1_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_2265____713d9eb5e3"
    if not _by_value:
        local_t2p_l230_8e22a7c75d_0 = local_t2p_l230_8e22a7c75d_0._value if not local_t2p_l230_8e22a7c75d_0._state else local_t2p_l230_8e22a7c75d_0.get()
        local_t2p_l231_a364d5672e_1 = local_t2p_l231_a364d5672e_1._value if not local_t2p_l231_a364d5672e_1._state else local_t2p_l231_a364d5672e_1.get()
        local_t2p_l232_30d45adcf1_2 = local_t2p_l232_30d45adcf1_2._value if not local_t2p_l232_30d45adcf1_2._state else local_t2p_l232_30d45adcf1_2.get()
    try:
        value_4 = local_t2p_l231_a364d5672e_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        value_7 = local_t2p_l230_8e22a7c75d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l232_30d45adcf1_2
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke():
                return fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c(state, capture0, capture1)
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = value_12.clone() if value_12 is not None else None
                value_14 = _Cell(value_13)
                value_15 = capture1._value if not capture1._state else capture1.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                return value_11(value_14, value_17)
            return _Function(fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c, invoke, clone, state._function_code(fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c), (state, capture0, capture1,))
        value_18 = value_11(value_8, value_10)
        if value_6 is None:
            raise PortableFault(1, None)
        value_19 = value_6.invoke(value_18)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e = False
def fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e(state, local_t2p_l254_9eb1c5a67d_0, local_t2p_l255_f3b5395029_1, local_t2p_l256_f6bd75e590_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e"
    if not _by_value:
        local_t2p_l254_9eb1c5a67d_0 = local_t2p_l254_9eb1c5a67d_0._value if not local_t2p_l254_9eb1c5a67d_0._state else local_t2p_l254_9eb1c5a67d_0.get()
        local_t2p_l255_f3b5395029_1 = local_t2p_l255_f3b5395029_1._value if not local_t2p_l255_f3b5395029_1._state else local_t2p_l255_f3b5395029_1.get()
        local_t2p_l256_f6bd75e590_2 = local_t2p_l256_f6bd75e590_2._value if not local_t2p_l256_f6bd75e590_2._state else local_t2p_l256_f6bd75e590_2.get()
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e, unit_912eeadc70ed
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e = True
    try:
        value_4 = local_t2p_l254_9eb1c5a67d_0
        value_5 = local_t2p_l256_f6bd75e590_2
        value_6 = local_t2p_l255_f3b5395029_1
        value_7 = unit_912eeadc70ed.fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4(state, value_4, value_5, value_6, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765 = False
def fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765(state, local_t2p_l291_5809a249c8_0, local_t2p_l292_88a9b18506_1, local_t2p_l293_f687b2b006_2, local_t2p_l294_45012bf809_3, local_t2p_l295_2000fa4f39_4, local_t2p_l296_e9b6d1fa5b_5, local_t2p_l297_2848b409cc_6, local_t2p_l298_485020c907_7, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765"
    if not _by_value:
        local_t2p_l291_5809a249c8_0 = local_t2p_l291_5809a249c8_0._value if not local_t2p_l291_5809a249c8_0._state else local_t2p_l291_5809a249c8_0.get()
        local_t2p_l292_88a9b18506_1 = local_t2p_l292_88a9b18506_1._value if not local_t2p_l292_88a9b18506_1._state else local_t2p_l292_88a9b18506_1.get()
        local_t2p_l293_f687b2b006_2 = local_t2p_l293_f687b2b006_2._value if not local_t2p_l293_f687b2b006_2._state else local_t2p_l293_f687b2b006_2.get()
        local_t2p_l294_45012bf809_3 = local_t2p_l294_45012bf809_3._value if not local_t2p_l294_45012bf809_3._state else local_t2p_l294_45012bf809_3.get()
        local_t2p_l295_2000fa4f39_4 = local_t2p_l295_2000fa4f39_4._value if not local_t2p_l295_2000fa4f39_4._state else local_t2p_l295_2000fa4f39_4.get()
        local_t2p_l296_e9b6d1fa5b_5 = local_t2p_l296_e9b6d1fa5b_5._value if not local_t2p_l296_e9b6d1fa5b_5._state else local_t2p_l296_e9b6d1fa5b_5.get()
        local_t2p_l298_485020c907_7 = local_t2p_l298_485020c907_7._value if not local_t2p_l298_485020c907_7._state else local_t2p_l298_485020c907_7.get()
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765, unit_3709fadcad49, unit_51fda80c043a, unit_85e7203d7b78, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_f as unit_85e7203d7b78
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765 = True
    try:
        value_9 = local_t2p_l296_e9b6d1fa5b_5
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
        if value_11:
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_12
        else:
            pass
        value_13 = None
        try:
            value_15 = local_t2p_l296_e9b6d1fa5b_5
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        if value_13 is not None:
            raise value_13
        value_14._cell(0).value = True
        value_18 = None
        try:
            value_20 = local_t2p_l293_f687b2b006_2
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_19 = value_21
        except PortableFault as value_22:
            value_18 = value_22
            value_19 = None
        value_23 = local_t2p_l295_2000fa4f39_4
        value_24 = value_23
        if math.isnan(value_24):
            value_24 = 0
        elif math.isinf(value_24):
            value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
        else:
            value_24 = int(value_24)
        value_25 = int(value_24) & ((1 << 64) - 1)
        value_26 = local_t2p_l291_5809a249c8_0
        value_27 = value_26 == 2.0
        if value_27:
            value_29 = local_t2p_l298_485020c907_7
            value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_29, 0.0, True)
            value_31 = unit_85e7203d7b78.fn_t2p_rt_promise_ts_settledResult_18965____e07803d65c(state, value_30, False, True)
            value_28 = value_31
        else:
            value_32 = local_t2p_l298_485020c907_7
            value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_32, 0.0, True)
            value_28 = value_33
        if value_18 is not None:
            raise value_18
        if value_25 < 0 or value_25 >= len(value_19.cells):
            raise PortableFault(1, None)
        value_19.cells[value_25].value = value_28
        value_34 = local_t2p_l292_88a9b18506_1
        value_35 = local_t2p_l293_f687b2b006_2
        value_36 = local_t2p_l294_45012bf809_3
        value_37 = local_t2p_l291_5809a249c8_0
        value_38 = unit_3709fadcad49.fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9(state, value_34, value_35, value_36, value_37, True)
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
