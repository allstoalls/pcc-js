# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsNameIndexNew_19840____4b8961aedf = False
def fn_t2p_rt_core_ts_jsNameIndexNew_19840____4b8961aedf(state, local_t2p_l94_457d2acd90_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsNameIndexNew_19840____4b8961aedf"
    if not _by_value:
        local_t2p_l94_457d2acd90_0 = local_t2p_l94_457d2acd90_0._value if not local_t2p_l94_457d2acd90_0._state else local_t2p_l94_457d2acd90_0.get()
    global _linked_fn_t2p_rt_core_ts_jsNameIndexNew_19840____4b8961aedf, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNameIndexNew_19840____4b8961aedf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNameIndexNew_19840____4b8961aedf = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l95_83189293b8_2 = _Cell(value_2)
        value_4 = local_t2p_l95_83189293b8_2
        value_5 = value_4
        local_t2p_l96_15cb31a92e_5 = value_5
        local_t2p_l97_710aa6b62f_6 = 0.0
        while True:
            value_8 = local_t2p_l97_710aa6b62f_6
            value_9 = local_t2p_l94_457d2acd90_0
            value_10 = value_8 < value_9
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l96_15cb31a92e_5
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = _Vector([], 0)
                local_t2p_l98_fb80d8a83a_14 = _Cell(value_14)
                value_16 = local_t2p_l98_fb80d8a83a_14
                value_17 = value_16
                value_18 = value_13.capacity
                try:
                    value_13.cells.append(_Cell(value_17))
                    value_19 = len(value_13.cells)
                    value_13.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
                    if value_13.capacity != value_18:
                        value_13.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_20 = local_t2p_l97_710aa6b62f_6
                value_21 = value_20 + 1.0
                local_t2p_l97_710aa6b62f_6 = value_21
            except _Continue:
                continue
            except _Break:
                break
        value_22 = _Vector([], 0)
        local_t2p_l99_92f082e013_22 = _Cell(value_22)
        value_24 = local_t2p_l99_92f082e013_22
        value_25 = value_24
        value_26 = local_t2p_l96_15cb31a92e_5
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19753____2815e0bfe5(value_25, value_26)
        local_t2p_l100_b145b592de_27 = _Cell(value_27)
        value_29 = local_t2p_l100_b145b592de_27
        value_30 = value_29
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsGetFrom_37781____81ec7697a8 = False
def fn_t2p_rt_core_ts_jsGetFrom_37781____81ec7697a8(state, local_t2p_l278_ed361bf816_0, local_t2p_l279_6d31a1df08_1, local_t2p_l280_ccb2842d97_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsGetFrom_37781____81ec7697a8"
    if not _by_value:
        local_t2p_l278_ed361bf816_0 = local_t2p_l278_ed361bf816_0._value if not local_t2p_l278_ed361bf816_0._state else local_t2p_l278_ed361bf816_0.get()
        local_t2p_l279_6d31a1df08_1 = local_t2p_l279_6d31a1df08_1._value if not local_t2p_l279_6d31a1df08_1._state else local_t2p_l279_6d31a1df08_1.get()
        local_t2p_l280_ccb2842d97_2 = local_t2p_l280_ccb2842d97_2._value if not local_t2p_l280_ccb2842d97_2._state else local_t2p_l280_ccb2842d97_2.get()
    global _linked_fn_t2p_rt_core_ts_jsGetFrom_37781____81ec7697a8, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsGetFrom_37781____81ec7697a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsGetFrom_37781____81ec7697a8 = True
    try:
        value_4 = local_t2p_l278_ed361bf816_0
        value_5 = local_t2p_l279_6d31a1df08_1
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = local_t2p_l280_ccb2842d97_2
        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_4, value_7, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsArrayLiteralNew_65133___985f9b002d = False
def fn_t2p_rt_core_ts_jsArrayLiteralNew_65133___985f9b002d(state):
    "Generated function: fn_t2p_rt_core_ts_jsArrayLiteralNew_65133___985f9b002d"
    global _linked_fn_t2p_rt_core_ts_jsArrayLiteralNew_65133___985f9b002d, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsArrayLiteralNew_65133___985f9b002d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsArrayLiteralNew_65133___985f9b002d = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l480_3616a0eccc_1 = _Cell(value_1)
        value_3 = local_t2p_l480_3616a0eccc_1
        value_4 = value_3
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_4, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac = False
def fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, local_t2p_l666_e16dd55cc3_0, local_t2p_l667_78a377b956_1, local_t2p_l668_105b601752_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac"
    if not _by_value:
        local_t2p_l666_e16dd55cc3_0 = local_t2p_l666_e16dd55cc3_0._value if not local_t2p_l666_e16dd55cc3_0._state else local_t2p_l666_e16dd55cc3_0.get()
        local_t2p_l667_78a377b956_1 = local_t2p_l667_78a377b956_1._value if not local_t2p_l667_78a377b956_1._state else local_t2p_l667_78a377b956_1.get()
        local_t2p_l668_105b601752_2 = local_t2p_l668_105b601752_2._value if not local_t2p_l668_105b601752_2._state else local_t2p_l668_105b601752_2.get()
    global _linked_fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac = True
    try:
        value_4 = local_t2p_l668_105b601752_2
        value_5 = value_4.tag
        value_6 = value_5 != 1
        value_7 = value_6
        if value_6:
            value_8 = local_t2p_l668_105b601752_2
            value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, value_8, True)
            value_10 = not (value_9)
            value_7 = value_10
        if value_7:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: nonconstructible class heritage needs its original evaluation diagnostic", True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l668_105b601752_2
        value_13 = value_12.tag
        value_14 = value_13 == 1
        if value_14:
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_15 = value_16
        else:
            value_17 = local_t2p_l668_105b601752_2
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "prototype", True)
            value_15 = value_18
        local_t2p_l669_b5eb9cb06d_18 = value_15
        value_20 = local_t2p_l669_b5eb9cb06d_18
        value_21 = value_20.tag
        value_22 = value_21 != 7
        value_23 = value_22
        if value_22:
            value_24 = local_t2p_l669_b5eb9cb06d_18
            value_25 = value_24.tag
            value_26 = value_25 != 1
            value_23 = value_26
        if value_23:
            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid superclass prototype needs its original evaluation diagnostic", True)
            return value_27
        else:
            pass
        value_28 = local_t2p_l666_e16dd55cc3_0
        value_29 = local_t2p_l667_78a377b956_1
        value_30 = local_t2p_l668_105b601752_2
        value_31 = local_t2p_l669_b5eb9cb06d_18
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_31, value_32, True)
        value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_classWithPrototype_88449__1ced92f28a(state, value_28, value_29, value_30, value_33, True)
        local_t2p_l670_82db0306ec_34 = value_34
        value_36 = local_t2p_l670_82db0306ec_34
        value_37 = value_36.tag
        value_38 = value_37 == 7
        if value_38:
            value_39 = state.global_t2p_rt_core_ts_sourceDerivedClasses_8620_8b8f53a77c
            value_39 = value_39._value if not value_39._state else value_39.get()
            value_40 = local_t2p_l670_82db0306ec_34
            if value_40.tag != 7:
                raise PortableFault(1, None)
            value_41 = (value_40._payload[0] if type(value_40._payload) is tuple else value_40._payload[0].get())
            if not isinstance(value_39, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_39.check(state._heap, value_41, 1, "t2p: invalid weak-table handle")
            value_39.set_entry(value_41, True)
        else:
            pass
        value_42 = local_t2p_l670_82db0306ec_34
        return value_42
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSuperConstructValue_982_a44b28fc98 = False
def fn_t2p_rt_core_ts_jsSuperConstructValue_982_a44b28fc98(state, local_t2p_l753_373fe7cb50_0, local_t2p_l754_13cbea76dc_1, local_t2p_l755_ee96717f92_2, local_t2p_l756_af3588b420_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsSuperConstructValue_982_a44b28fc98"
    if not _by_value:
        local_t2p_l753_373fe7cb50_0 = local_t2p_l753_373fe7cb50_0._value if not local_t2p_l753_373fe7cb50_0._state else local_t2p_l753_373fe7cb50_0.get()
        local_t2p_l754_13cbea76dc_1 = local_t2p_l754_13cbea76dc_1._value if not local_t2p_l754_13cbea76dc_1._state else local_t2p_l754_13cbea76dc_1.get()
        local_t2p_l755_ee96717f92_2 = local_t2p_l755_ee96717f92_2._value if not local_t2p_l755_ee96717f92_2._state else local_t2p_l755_ee96717f92_2.get()
        local_t2p_l756_af3588b420_3 = local_t2p_l756_af3588b420_3._value if not local_t2p_l756_af3588b420_3._state else local_t2p_l756_af3588b420_3.get()
    global _linked_fn_t2p_rt_core_ts_jsSuperConstructValue_982_a44b28fc98, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsSuperConstructValue_982_a44b28fc98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsSuperConstructValue_982_a44b28fc98 = True
    try:
        value_5 = local_t2p_l753_373fe7cb50_0
        value_6 = local_t2p_l754_13cbea76dc_1
        value_7 = local_t2p_l755_ee96717f92_2
        value_8 = local_t2p_l756_af3588b420_3
        value_9 = local_t2p_l756_af3588b420_3
        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_superConstructValue_98612_99a231c1e8(state, value_5, value_6, value_7, value_8, value_9, False, True)
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, local_t2p_l792_e80decd9ae_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9"
    if not _by_value:
        local_t2p_l792_e80decd9ae_0 = local_t2p_l792_e80decd9ae_0._value if not local_t2p_l792_e80decd9ae_0._state else local_t2p_l792_e80decd9ae_0.get()
    try:
        value_2 = local_t2p_l792_e80decd9ae_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        if value_4:
            return False
        else:
            pass
        value_5 = local_t2p_l792_e80decd9ae_0
        if value_5.tag != 7:
            raise PortableFault(1, None)
        value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
        value_9 = _storage._read_tag_f170232bf178d6(value_8, None)
        value_10 = value_9 == 1
        if value_10:
            value_11 = local_t2p_l792_e80decd9ae_0
            if value_11.tag != 7:
                raise PortableFault(1, None)
            value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
            if value_14.tag != 1:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
            return value_17
        else:
            pass
        value_18 = local_t2p_l792_e80decd9ae_0
        if value_18.tag != 7:
            raise PortableFault(1, None)
        value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[6].get() if value_20._addressed & (1 << 6) else value_20._fields[6])
        value_22 = _storage._read_tag_f170232bf178d6(value_21, None)
        value_23 = value_22 == 6
        value_24 = value_23
        if not value_23:
            value_25 = local_t2p_l792_e80decd9ae_0
            if value_25.tag != 7:
                raise PortableFault(1, None)
            value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[6].get() if value_27._addressed & (1 << 6) else value_27._fields[6])
            value_29 = _storage._read_tag_f170232bf178d6(value_28, None)
            value_30 = value_29 == 5
            value_24 = value_30
        value_31 = value_24
        if not value_24:
            value_32 = local_t2p_l792_e80decd9ae_0
            if value_32.tag != 7:
                raise PortableFault(1, None)
            value_33 = (value_32._payload[0] if type(value_32._payload) is tuple else value_32._payload[0].get())
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = (value_34._fields[6].get() if value_34._addressed & (1 << 6) else value_34._fields[6])
            value_36 = _storage._read_tag_f170232bf178d6(value_35, None)
            value_37 = value_36 == 4
            value_31 = value_37
        value_38 = value_31
        if not value_31:
            value_39 = local_t2p_l792_e80decd9ae_0
            if value_39.tag != 7:
                raise PortableFault(1, None)
            value_40 = (value_39._payload[0] if type(value_39._payload) is tuple else value_39._payload[0].get())
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40._value if not value_40._state else value_40.get()
            value_42 = (value_41._fields[6].get() if value_41._addressed & (1 << 6) else value_41._fields[6])
            value_43 = _storage._read_tag_f170232bf178d6(value_42, None)
            value_44 = value_43 == 7
            value_38 = value_44
        value_45 = value_38
        if not value_38:
            value_46 = local_t2p_l792_e80decd9ae_0
            if value_46.tag != 7:
                raise PortableFault(1, None)
            value_47 = (value_46._payload[0] if type(value_46._payload) is tuple else value_46._payload[0].get())
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = (value_48._fields[6].get() if value_48._addressed & (1 << 6) else value_48._fields[6])
            value_50 = _storage._read_tag_f170232bf178d6(value_49, None)
            value_51 = value_50 == 8
            value_45 = value_51
        value_52 = value_45
        if not value_45:
            value_53 = local_t2p_l792_e80decd9ae_0
            if value_53.tag != 7:
                raise PortableFault(1, None)
            value_54 = (value_53._payload[0] if type(value_53._payload) is tuple else value_53._payload[0].get())
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = (value_55._fields[6].get() if value_55._addressed & (1 << 6) else value_55._fields[6])
            value_57 = _storage._read_tag_f170232bf178d6(value_56, None)
            value_58 = value_57 == 9
            value_52 = value_58
        value_59 = value_52
        if not value_52:
            value_60 = local_t2p_l792_e80decd9ae_0
            if value_60.tag != 7:
                raise PortableFault(1, None)
            value_61 = (value_60._payload[0] if type(value_60._payload) is tuple else value_60._payload[0].get())
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = (value_62._fields[6].get() if value_62._addressed & (1 << 6) else value_62._fields[6])
            value_64 = _storage._read_tag_f170232bf178d6(value_63, None)
            value_65 = value_64 == 10
            value_59 = value_65
        value_66 = value_59
        if not value_59:
            value_67 = local_t2p_l792_e80decd9ae_0
            if value_67.tag != 7:
                raise PortableFault(1, None)
            value_68 = (value_67._payload[0] if type(value_67._payload) is tuple else value_67._payload[0].get())
            if value_68 is None:
                raise PortableFault(1, None)
            value_69 = value_68._value if not value_68._state else value_68.get()
            value_70 = (value_69._fields[6].get() if value_69._addressed & (1 << 6) else value_69._fields[6])
            value_71 = _storage._read_tag_f170232bf178d6(value_70, None)
            value_72 = value_71 == 11
            value_66 = value_72
        return value_66
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_formatSourceStack_107022__cedbb99661 = False
def fn_t2p_rt_core_ts_formatSourceStack_107022__cedbb99661(state, local_t2p_l815_2b5c5f8886_0, local_t2p_l816_7a38bb7514_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_formatSourceStack_107022__cedbb99661"
    if not _by_value:
        local_t2p_l815_2b5c5f8886_0 = local_t2p_l815_2b5c5f8886_0._value if not local_t2p_l815_2b5c5f8886_0._state else local_t2p_l815_2b5c5f8886_0.get()
        local_t2p_l816_7a38bb7514_1 = local_t2p_l816_7a38bb7514_1._value if not local_t2p_l816_7a38bb7514_1._state else local_t2p_l816_7a38bb7514_1.get()
    global _linked_fn_t2p_rt_core_ts_formatSourceStack_107022__cedbb99661, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_formatSourceStack_107022__cedbb99661:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_formatSourceStack_107022__cedbb99661 = True
    try:
        value_3 = local_t2p_l816_7a38bb7514_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
        value_6 = value_5.tag
        value_7 = value_6 == 7
        value_8 = value_7
        if value_7:
            value_9 = local_t2p_l816_7a38bb7514_1
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[2].get() if value_10._addressed & (1 << 2) else value_10._fields[2])
            value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "prepareStackTrace", True)
            value_13 = fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_12, True)
            value_8 = value_13
        if value_8:
            value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: custom stack formatting requires CallSite objects", True)
            return value_14
        else:
            pass
        value_15 = local_t2p_l815_2b5c5f8886_0
        value_16 = _Vector([], 0)
        local_t2p_l817_3c945fe32a_16 = _Cell(value_16)
        value_18 = local_t2p_l817_3c945fe32a_16
        value_19 = value_18
        value_20 = _Cell(value_19)
        value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517(state, value_15, value_20, True)
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_21, True)
        local_t2p_l818_9c61db4393_22 = value_22
        local_t2p_l819_ac1b72ef0e_23 = 0.0
        while True:
            value_25 = local_t2p_l819_ac1b72ef0e_23
            value_26 = local_t2p_l816_7a38bb7514_1
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = len(value_29.cells)
            value_31 = int(value_30) & ((1 << 64) - 1)
            value_32 = float(value_31)
            value_33 = value_25 < value_32
            value_34 = value_33
            if not value_34:
                break
            try:
                value_35 = local_t2p_l818_9c61db4393_22
                value_36 = local_t2p_l816_7a38bb7514_1
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = local_t2p_l819_ac1b72ef0e_23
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
                value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_frameText_106713____718ef05086(state, value_43, True)
                value_45 = "\n    at " + value_44
                value_46 = value_35 + value_45
                local_t2p_l818_9c61db4393_22 = value_46
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_47 = local_t2p_l819_ac1b72ef0e_23
                value_48 = value_47 + 1.0
                local_t2p_l819_ac1b72ef0e_23 = value_48
            except _Continue:
                continue
            except _Break:
                break
        value_49 = local_t2p_l818_9c61db4393_22
        value_50 = value_49
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        return value_51
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, local_t2p_l867_d5f4830ac0_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4"
    if not _by_value:
        local_t2p_l867_d5f4830ac0_0 = local_t2p_l867_d5f4830ac0_0._value if not local_t2p_l867_d5f4830ac0_0._state else local_t2p_l867_d5f4830ac0_0.get()
    try:
        value_2 = local_t2p_l867_d5f4830ac0_0
        raise _Thrown("_exception_e18b50ad06c684", value_2, True)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948 = False
def fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, local_t2p_l868_2819ecb2dc_0, local_t2p_l869_068c6b426f_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948"
    if not _by_value:
        local_t2p_l868_2819ecb2dc_0 = local_t2p_l868_2819ecb2dc_0._value if not local_t2p_l868_2819ecb2dc_0._state else local_t2p_l868_2819ecb2dc_0.get()
        local_t2p_l869_068c6b426f_1 = local_t2p_l869_068c6b426f_1._value if not local_t2p_l869_068c6b426f_1._state else local_t2p_l869_068c6b426f_1.get()
    global _linked_fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948 = True
    try:
        value_3 = local_t2p_l868_2819ecb2dc_0
        value_4 = local_t2p_l869_068c6b426f_1
        value_5 = value_4
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_7], 1)
        local_t2p_l870_1c97df3b8c_8 = _Cell(value_8)
        value_10 = local_t2p_l870_1c97df3b8c_8
        value_11 = value_10
        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_3, value_11, True)
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_symbolValueOf_122268____65b9035d3b = False
def fn_t2p_rt_core_ts_symbolValueOf_122268____65b9035d3b(state, local_t2p_l917_2f1829726b_0, local_t2p_l918_0317907e44_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_symbolValueOf_122268____65b9035d3b"
    if not _by_value:
        local_t2p_l917_2f1829726b_0 = local_t2p_l917_2f1829726b_0._value if not local_t2p_l917_2f1829726b_0._state else local_t2p_l917_2f1829726b_0.get()
    global _linked_fn_t2p_rt_core_ts_symbolValueOf_122268____65b9035d3b, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_symbolValueOf_122268____65b9035d3b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_symbolValueOf_122268____65b9035d3b = True
    try:
        value_3 = local_t2p_l917_2f1829726b_0
        value_4 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_symbolValue_121784____b6f6c3c008(state, value_3, "valueOf", True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_symbolMethod_125185____93900da000 = False
def fn_t2p_rt_core_ts_symbolMethod_125185____93900da000(state, local_t2p_l934_aad8be63d6_0, local_t2p_l935_a115a2bb49_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_symbolMethod_125185____93900da000"
    if not _by_value:
        local_t2p_l934_aad8be63d6_0 = local_t2p_l934_aad8be63d6_0._value if not local_t2p_l934_aad8be63d6_0._state else local_t2p_l934_aad8be63d6_0.get()
        local_t2p_l935_a115a2bb49_1 = local_t2p_l935_a115a2bb49_1._value if not local_t2p_l935_a115a2bb49_1._state else local_t2p_l935_a115a2bb49_1.get()
    global _linked_fn_t2p_rt_core_ts_symbolMethod_125185____93900da000, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_symbolMethod_125185____93900da000:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_symbolMethod_125185____93900da000 = True
    try:
        value_3 = local_t2p_l934_aad8be63d6_0
        value_4 = value_3.tag
        value_5 = value_4 == 1
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l934_aad8be63d6_0
            value_8 = value_7.tag
            value_9 = value_8 == 0
            value_6 = value_9
        if value_6:
            value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_10
        else:
            pass
        value_11 = local_t2p_l934_aad8be63d6_0
        value_12 = local_t2p_l935_a115a2bb49_1
        value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_12, True)
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_13, True)
        local_t2p_l936_06c9f58fca_14 = value_14
        value_16 = local_t2p_l936_06c9f58fca_14
        value_17 = value_16.tag
        value_18 = value_17 == 0
        value_19 = value_18
        if not value_18:
            value_20 = local_t2p_l936_06c9f58fca_14
            value_21 = value_20.tag
            value_22 = value_21 == 1
            value_19 = value_22
        if value_19:
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_23
        else:
            pass
        value_24 = local_t2p_l936_06c9f58fca_14
        value_25 = fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_24, True)
        value_26 = not (value_25)
        if value_26:
            value_27 = local_t2p_l936_06c9f58fca_14
            value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_methodNotCallable_125069__8dfe6584ab(state, value_27, True)
            return value_28
        else:
            pass
        value_29 = local_t2p_l936_06c9f58fca_14
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintFromDigits_139385___cee58eaf79 = False
def fn_t2p_rt_core_ts_bigintFromDigits_139385___cee58eaf79(state, local_t2p_l1044_8a09be45bd_0, local_t2p_l1045_ab2d5a769b_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_bigintFromDigits_139385___cee58eaf79"
    if not _by_value:
        local_t2p_l1044_8a09be45bd_0 = local_t2p_l1044_8a09be45bd_0._value if not local_t2p_l1044_8a09be45bd_0._state else local_t2p_l1044_8a09be45bd_0.get()
        local_t2p_l1045_ab2d5a769b_1 = local_t2p_l1045_ab2d5a769b_1._value if not local_t2p_l1045_ab2d5a769b_1._state else local_t2p_l1045_ab2d5a769b_1.get()
    global _linked_fn_t2p_rt_core_ts_bigintFromDigits_139385___cee58eaf79, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_bigintFromDigits_139385___cee58eaf79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_bigintFromDigits_139385___cee58eaf79 = True
    try:
        local_t2p_l1046_8a5979f102_2 = 0.0
        while True:
            value_4 = local_t2p_l1046_8a5979f102_2
            value_5 = local_t2p_l1045_ab2d5a769b_1
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = len(value_6.cells)
            value_8 = int(value_7) & ((1 << 64) - 1)
            value_9 = float(value_8)
            value_10 = value_9 - 1.0
            value_11 = value_4 < value_10
            value_12 = value_11
            if value_11:
                value_13 = local_t2p_l1045_ab2d5a769b_1
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = local_t2p_l1046_8a5979f102_2
                value_16 = value_15
                if math.isnan(value_16):
                    value_16 = 0
                elif math.isinf(value_16):
                    value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                else:
                    value_16 = int(value_16)
                value_17 = int(value_16) & ((1 << 64) - 1)
                if value_17 < 0 or value_17 >= len(value_14.cells):
                    raise PortableFault(1, None)
                value_18 = value_14.cells[value_17]
                value_18 = value_18._value if not value_18._state else value_18.get()
                value_19 = value_18 == 0.0
                value_12 = value_19
            value_20 = value_12
            if not value_20:
                break
            try:
                value_21 = local_t2p_l1046_8a5979f102_2
                value_22 = value_21 + 1.0
                local_t2p_l1046_8a5979f102_2 = value_22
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
        value_23 = _Vector([], 0)
        local_t2p_l1047_ebda1aa032_23 = _Cell(value_23)
        value_25 = local_t2p_l1047_ebda1aa032_23
        value_26 = value_25
        local_t2p_l1048_766e164b27_26 = value_26
        value_28 = local_t2p_l1045_ab2d5a769b_1
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = len(value_29.cells)
        value_31 = int(value_30) & ((1 << 64) - 1)
        value_32 = float(value_31)
        value_33 = value_32 == 0.0
        value_34 = value_33
        if not value_33:
            value_35 = local_t2p_l1045_ab2d5a769b_1
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = len(value_36.cells)
            value_38 = int(value_37) & ((1 << 64) - 1)
            value_39 = float(value_38)
            value_40 = local_t2p_l1046_8a5979f102_2
            value_41 = value_39 - value_40
            value_42 = value_41 == 1.0
            value_43 = value_42
            if value_42:
                value_44 = local_t2p_l1045_ab2d5a769b_1
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_46 = local_t2p_l1046_8a5979f102_2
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
                value_50 = value_49 == 0.0
                value_43 = value_50
            value_34 = value_43
        local_t2p_l1049_1a0bc7ea77_50 = value_34
        value_52 = local_t2p_l1044_8a09be45bd_0
        value_53 = value_52
        if value_52:
            value_54 = local_t2p_l1049_1a0bc7ea77_50
            value_55 = not (value_54)
            value_53 = value_55
        if value_53:
            value_56 = local_t2p_l1048_766e164b27_26
            if value_56 is None:
                raise PortableFault(1, None)
            value_57 = value_56._value if not value_56._state else value_56.get()
            value_58 = value_57.capacity
            try:
                value_57.cells.append(_Cell(45.0))
                value_59 = len(value_57.cells)
                value_57.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
                if value_57.capacity != value_58:
                    value_57.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_60 = local_t2p_l1045_ab2d5a769b_1
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = len(value_61.cells)
        value_63 = int(value_62) & ((1 << 64) - 1)
        value_64 = float(value_63)
        value_65 = value_64 == 0.0
        if value_65:
            value_66 = local_t2p_l1048_766e164b27_26
            if value_66 is None:
                raise PortableFault(1, None)
            value_67 = value_66._value if not value_66._state else value_66.get()
            value_68 = value_67.capacity
            try:
                value_67.cells.append(_Cell(48.0))
                value_69 = len(value_67.cells)
                value_67.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                if value_67.capacity != value_68:
                    value_67.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_70 = local_t2p_l1046_8a5979f102_2
        local_t2p_l1050_c6e972a369_70 = value_70
        while True:
            value_72 = local_t2p_l1050_c6e972a369_70
            value_73 = local_t2p_l1045_ab2d5a769b_1
            if value_73 is None:
                raise PortableFault(1, None)
            value_74 = value_73._value if not value_73._state else value_73.get()
            value_75 = len(value_74.cells)
            value_76 = int(value_75) & ((1 << 64) - 1)
            value_77 = float(value_76)
            value_78 = value_72 < value_77
            value_79 = value_78
            if not value_79:
                break
            try:
                value_80 = local_t2p_l1048_766e164b27_26
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80._value if not value_80._state else value_80.get()
                value_82 = local_t2p_l1045_ab2d5a769b_1
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82._value if not value_82._state else value_82.get()
                value_84 = local_t2p_l1050_c6e972a369_70
                value_85 = value_84
                if math.isnan(value_85):
                    value_85 = 0
                elif math.isinf(value_85):
                    value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                else:
                    value_85 = int(value_85)
                value_86 = int(value_85) & ((1 << 64) - 1)
                if value_86 < 0 or value_86 >= len(value_83.cells):
                    raise PortableFault(1, None)
                value_87 = value_83.cells[value_86]
                value_87 = value_87._value if not value_87._state else value_87.get()
                value_88 = 48.0 + value_87
                value_89 = value_81.capacity
                try:
                    value_81.cells.append(_Cell(value_88))
                    value_90 = len(value_81.cells)
                    value_81.capacity = value_89 if value_90 <= value_89 else max(value_90, max(1, value_89 * 2))
                    if value_81.capacity != value_89:
                        value_81.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_91 = local_t2p_l1050_c6e972a369_70
                value_92 = value_91 + 1.0
                local_t2p_l1050_c6e972a369_70 = value_92
            except _Continue:
                continue
            except _Break:
                break
        value_93 = local_t2p_l1048_766e164b27_26
        if value_93 is None:
            raise PortableFault(1, None)
        value_94 = value_93._value if not value_93._state else value_93.get()
        value_95 = 0.0
        if math.isnan(value_95):
            value_95 = 0
        elif math.isinf(value_95):
            value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
        else:
            value_95 = int(value_95)
        value_96 = int(value_95) & ((1 << 64) - 1)
        value_97 = local_t2p_l1048_766e164b27_26
        if value_97 is None:
            raise PortableFault(1, None)
        value_98 = value_97._value if not value_97._state else value_97.get()
        value_99 = len(value_98.cells)
        value_100 = int(value_99) & ((1 << 64) - 1)
        value_101 = float(value_100)
        value_102 = value_101
        if math.isnan(value_102):
            value_102 = 0
        elif math.isinf(value_102):
            value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
        else:
            value_102 = int(value_102)
        value_103 = int(value_102) & ((1 << 64) - 1)
        if value_96 < 0 or value_103 < value_96 or value_103 > len(value_94.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_104 = bytearray()
        for value_105 in range(value_96, value_103):
            value_106 = value_94.cells[value_105]
            value_106 = value_106._value if not value_106._state else value_106.get()
            if not (0 <= value_106 <= 65535) or int(value_106) != value_106:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_107 = int(value_106)
            value_104.append(value_107 & 255)
            value_104.append(value_107 >> 8)
        try:
            value_108 = value_104.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_109 = value_108
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, (value_109,))
        return value_110
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintCall_145864____070c505b79 = False
def fn_t2p_rt_core_ts_bigintCall_145864____070c505b79(state, local_t2p_l1111_d7942d751b_0, local_t2p_l1112_37cf3d75dc_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_bigintCall_145864____070c505b79"
    if not _by_value:
        local_t2p_l1112_37cf3d75dc_1 = local_t2p_l1112_37cf3d75dc_1._value if not local_t2p_l1112_37cf3d75dc_1._state else local_t2p_l1112_37cf3d75dc_1.get()
    global _linked_fn_t2p_rt_core_ts_bigintCall_145864____070c505b79, unit_4d89f1d7a209, unit_51fda80c043a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_bigintCall_145864____070c505b79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_bigintCall_145864____070c505b79 = True
    try:
        value_3 = local_t2p_l1112_37cf3d75dc_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_4, "number", True)
        local_t2p_l1113_b2a2107126_5 = value_5
        value_7 = local_t2p_l1113_b2a2107126_5
        value_8 = value_7.tag
        value_9 = value_8 == 3
        if value_9:
            value_10 = local_t2p_l1113_b2a2107126_5
            if value_10.tag != 3:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_numberToBigInt_144514____b460ec396f(state, value_11, True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l1113_b2a2107126_5
        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_primitiveToBigInt_145223__3048d9f4fa(state, value_13, True)
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsInstallRegExpHooks_1645_f95f0d51fb = False
def fn_t2p_rt_core_ts_jsInstallRegExpHooks_1645_f95f0d51fb(state, local_t2p_l1283_c52587626a_0, local_t2p_l1284_8eb395771a_1, local_t2p_l1285_349f76df3f_2, local_t2p_l1286_6858a65314_3, local_t2p_l1287_6c91ae2312_4, local_t2p_l1288_bb17b16ab2_5, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallRegExpHooks_1645_f95f0d51fb"
    if not _by_value:
        local_t2p_l1283_c52587626a_0 = local_t2p_l1283_c52587626a_0._value if not local_t2p_l1283_c52587626a_0._state else local_t2p_l1283_c52587626a_0.get()
        local_t2p_l1284_8eb395771a_1 = local_t2p_l1284_8eb395771a_1._value if not local_t2p_l1284_8eb395771a_1._state else local_t2p_l1284_8eb395771a_1.get()
        local_t2p_l1285_349f76df3f_2 = local_t2p_l1285_349f76df3f_2._value if not local_t2p_l1285_349f76df3f_2._state else local_t2p_l1285_349f76df3f_2.get()
        local_t2p_l1286_6858a65314_3 = local_t2p_l1286_6858a65314_3._value if not local_t2p_l1286_6858a65314_3._state else local_t2p_l1286_6858a65314_3.get()
        local_t2p_l1287_6c91ae2312_4 = local_t2p_l1287_6c91ae2312_4._value if not local_t2p_l1287_6c91ae2312_4._state else local_t2p_l1287_6c91ae2312_4.get()
        local_t2p_l1288_bb17b16ab2_5 = local_t2p_l1288_bb17b16ab2_5._value if not local_t2p_l1288_bb17b16ab2_5._state else local_t2p_l1288_bb17b16ab2_5.get()
    global _linked_fn_t2p_rt_core_ts_jsInstallRegExpHooks_1645_f95f0d51fb, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallRegExpHooks_1645_f95f0d51fb:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallRegExpHooks_1645_f95f0d51fb = True
    try:
        value_7 = None
        try:
            value_9 = state.global_t2p_rt_core_ts_regExpHooks_164387____6cb9f1ac72
            value_9 = value_9._value if not value_9._state else value_9.get()
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        value_12 = local_t2p_l1283_c52587626a_0
        if value_7 is not None:
            raise value_7
        value_8._cell(0).value = value_12
        value_13 = None
        try:
            value_15 = state.global_t2p_rt_core_ts_regExpHooks_164387____6cb9f1ac72
            value_15 = value_15._value if not value_15._state else value_15.get()
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        value_18 = local_t2p_l1284_8eb395771a_1
        if value_13 is not None:
            raise value_13
        value_14._cell(1).value = value_18
        value_19 = None
        try:
            value_21 = state.global_t2p_rt_core_ts_regExpHooks_164387____6cb9f1ac72
            value_21 = value_21._value if not value_21._state else value_21.get()
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_20 = value_22
        except PortableFault as value_23:
            value_19 = value_23
            value_20 = None
        value_24 = local_t2p_l1285_349f76df3f_2
        if value_19 is not None:
            raise value_19
        value_20._cell(2).value = value_24
        value_25 = None
        try:
            value_27 = state.global_t2p_rt_core_ts_regExpHooks_164387____6cb9f1ac72
            value_27 = value_27._value if not value_27._state else value_27.get()
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_26 = value_28
        except PortableFault as value_29:
            value_25 = value_29
            value_26 = None
        value_30 = local_t2p_l1286_6858a65314_3
        if value_25 is not None:
            raise value_25
        value_26._cell(3).value = value_30
        value_31 = None
        try:
            value_33 = state.global_t2p_rt_core_ts_regExpHooks_164387____6cb9f1ac72
            value_33 = value_33._value if not value_33._state else value_33.get()
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_32 = value_34
        except PortableFault as value_35:
            value_31 = value_35
            value_32 = None
        value_36 = local_t2p_l1287_6c91ae2312_4
        if value_31 is not None:
            raise value_31
        value_32._cell(4).value = value_36
        value_37 = None
        try:
            value_39 = state.global_t2p_rt_core_ts_regExpHooks_164387____6cb9f1ac72
            value_39 = value_39._value if not value_39._state else value_39.get()
            if value_39 is None:
                raise PortableFault(1, None)
            value_40 = value_39._value if not value_39._state else value_39.get()
            value_38 = value_40
        except PortableFault as value_41:
            value_37 = value_41
            value_38 = None
        value_42 = local_t2p_l1288_bb17b16ab2_5
        if value_37 is not None:
            raise value_37
        value_38._cell(5).value = value_42
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringIncludes_168433____eb61735262 = False
def fn_t2p_rt_core_ts_stringIncludes_168433____eb61735262(state, local_t2p_l1341_bd7abc058d_0, local_t2p_l1342_ce08cb95c6_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringIncludes_168433____eb61735262"
    if not _by_value:
        local_t2p_l1341_bd7abc058d_0 = local_t2p_l1341_bd7abc058d_0._value if not local_t2p_l1341_bd7abc058d_0._state else local_t2p_l1341_bd7abc058d_0.get()
        local_t2p_l1342_ce08cb95c6_1 = local_t2p_l1342_ce08cb95c6_1._value if not local_t2p_l1342_ce08cb95c6_1._state else local_t2p_l1342_ce08cb95c6_1.get()
    global _linked_fn_t2p_rt_core_ts_stringIncludes_168433____eb61735262, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringIncludes_168433____eb61735262:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringIncludes_168433____eb61735262 = True
    try:
        value_3 = local_t2p_l1341_bd7abc058d_0
        value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_3, "includes", True)
        local_t2p_l1343_5f626a2bcc_4 = value_4
        value_6 = local_t2p_l1342_ce08cb95c6_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736(state, value_7, "includes", True)
        value_9 = local_t2p_l1342_ce08cb95c6_1
        value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_argUnits_163799____4650281b43(state, value_9, 0.0, True)
        local_t2p_l1344_a1f778db97_10 = value_10
        value_12 = local_t2p_l1342_ce08cb95c6_1
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 1.0, True)
        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_13, True)
        value_15 = local_t2p_l1343_5f626a2bcc_4
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = len(value_16.cells)
        value_18 = int(value_17) & ((1 << 64) - 1)
        value_19 = float(value_18)
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, value_14, 0.0, value_19, True)
        local_t2p_l1345_5857ac74f1_20 = value_20
        value_22 = local_t2p_l1343_5f626a2bcc_4
        value_23 = local_t2p_l1344_a1f778db97_10
        value_24 = local_t2p_l1345_5857ac74f1_20
        value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1(state, value_22, value_23, value_24, True)
        value_26 = value_25 >= 0.0
        value_27 = value_26
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringNormalize_182551____401e078ecc = False
def fn_t2p_rt_core_ts_stringNormalize_182551____401e078ecc(state, local_t2p_l1550_3ce6083f5f_0, local_t2p_l1551_ca47dee3aa_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringNormalize_182551____401e078ecc"
    if not _by_value:
        local_t2p_l1550_3ce6083f5f_0 = local_t2p_l1550_3ce6083f5f_0._value if not local_t2p_l1550_3ce6083f5f_0._state else local_t2p_l1550_3ce6083f5f_0.get()
        local_t2p_l1551_ca47dee3aa_1 = local_t2p_l1551_ca47dee3aa_1._value if not local_t2p_l1551_ca47dee3aa_1._state else local_t2p_l1551_ca47dee3aa_1.get()
    global _linked_fn_t2p_rt_core_ts_stringNormalize_182551____401e078ecc, unit_51fda80c043a, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringNormalize_182551____401e078ecc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringNormalize_182551____401e078ecc = True
    try:
        value_3 = local_t2p_l1550_3ce6083f5f_0
        value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_3, "normalize", True)
        local_t2p_l1552_aea2c7e525_4 = value_4
        value_6 = local_t2p_l1551_ca47dee3aa_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l1553_65593a3de1_7 = value_7
        value_9 = local_t2p_l1553_65593a3de1_7
        value_10 = value_9.tag
        value_11 = value_10 == 0
        if value_11:
            value_12 = "NFC"
        else:
            value_13 = local_t2p_l1553_65593a3de1_7
            value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_13, True)
            value_12 = value_14
        local_t2p_l1554_cf2f9aaa97_14 = value_12
        value_16 = local_t2p_l1554_cf2f9aaa97_14
        value_17 = value_16 != "NFC"
        value_18 = value_17
        if value_17:
            value_19 = local_t2p_l1554_cf2f9aaa97_14
            value_20 = value_19 != "NFD"
            value_18 = value_20
        value_21 = value_18
        if value_18:
            value_22 = local_t2p_l1554_cf2f9aaa97_14
            value_23 = value_22 != "NFKC"
            value_21 = value_23
        value_24 = value_21
        if value_21:
            value_25 = local_t2p_l1554_cf2f9aaa97_14
            value_26 = value_25 != "NFKD"
            value_24 = value_26
        if value_24:
            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            value_28 = fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_27, "The normalization form should be one of NFC, NFD, NFKC, NFKD.", True)
            value_29 = fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_28, True)
            return value_29
        else:
            pass
        value_30 = local_t2p_l1552_aea2c7e525_4
        value_31 = value_30.encode('utf-16-le')
        def value_32(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_33 = value_32(value_31)
        local_t2p_l1555_c640b6518d_33 = _Cell(value_33)
        value_35 = local_t2p_l1555_c640b6518d_33
        value_36 = value_35
        local_t2p_l1556_7a531d00b9_36 = value_36
        local_t2p_l1557_d39b357e03_37 = 0.0
        while True:
            value_39 = local_t2p_l1557_d39b357e03_37
            value_40 = local_t2p_l1556_7a531d00b9_36
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40._value if not value_40._state else value_40.get()
            value_42 = len(value_41.cells)
            value_43 = int(value_42) & ((1 << 64) - 1)
            value_44 = float(value_43)
            value_45 = value_39 < value_44
            value_46 = value_45
            if not value_46:
                break
            try:
                value_47 = local_t2p_l1556_7a531d00b9_36
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = local_t2p_l1557_d39b357e03_37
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
                value_53 = value_52 >= 128.0
                if value_53:
                    value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: normalize of a string beyond ASCII is not translated yet", True)
                    return value_54
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_55 = local_t2p_l1557_d39b357e03_37
                value_56 = value_55 + 1.0
                local_t2p_l1557_d39b357e03_37 = value_56
            except _Continue:
                continue
            except _Break:
                break
        value_57 = local_t2p_l1552_aea2c7e525_4
        value_58 = value_57
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
        return value_59
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_upperOf_185113____faad94308d = False
def fn_t2p_rt_core_ts_upperOf_185113____faad94308d(state, local_t2p_l1563_0b31a137e5_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_upperOf_185113____faad94308d"
    if not _by_value:
        local_t2p_l1563_0b31a137e5_0 = local_t2p_l1563_0b31a137e5_0._value if not local_t2p_l1563_0b31a137e5_0._state else local_t2p_l1563_0b31a137e5_0.get()
    global _linked_fn_t2p_rt_core_ts_upperOf_185113____faad94308d, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_upperOf_185113____faad94308d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_upperOf_185113____faad94308d = True
    try:
        value_2 = local_t2p_l1563_0b31a137e5_0
        value_3 = value_2 < 128.0
        if value_3:
            value_4 = local_t2p_l1563_0b31a137e5_0
            value_5 = value_4 >= 97.0
            value_6 = value_5
            if value_5:
                value_7 = local_t2p_l1563_0b31a137e5_0
                value_8 = value_7 <= 122.0
                value_6 = value_8
            if value_6:
                value_10 = local_t2p_l1563_0b31a137e5_0
                value_11 = value_10 - 32.0
                value_9 = value_11
            else:
                value_12 = local_t2p_l1563_0b31a137e5_0
                value_9 = value_12
            return value_9
        else:
            pass
        value_13 = local_t2p_l1563_0b31a137e5_0
        value_14 = value_13 < 256.0
        if value_14:
            value_15 = local_t2p_l1563_0b31a137e5_0
            value_16 = value_15 == 181.0
            if value_16:
                return 924.0
            else:
                pass
            value_17 = local_t2p_l1563_0b31a137e5_0
            value_18 = value_17 == 255.0
            if value_18:
                return 376.0
            else:
                pass
            value_19 = local_t2p_l1563_0b31a137e5_0
            value_20 = value_19 >= 224.0
            value_21 = value_20
            if value_20:
                value_22 = local_t2p_l1563_0b31a137e5_0
                value_23 = value_22 <= 254.0
                value_21 = value_23
            value_24 = value_21
            if value_21:
                value_25 = local_t2p_l1563_0b31a137e5_0
                value_26 = value_25 != 247.0
                value_24 = value_26
            if value_24:
                value_27 = local_t2p_l1563_0b31a137e5_0
                value_28 = value_27 - 32.0
                return value_28
            else:
                pass
            value_29 = local_t2p_l1563_0b31a137e5_0
            return value_29
        else:
            pass
        value_30 = local_t2p_l1563_0b31a137e5_0
        value_31 = value_30 < 384.0
        if value_31:
            value_32 = local_t2p_l1563_0b31a137e5_0
            value_33 = value_32 == 305.0
            if value_33:
                return 73.0
            else:
                pass
            value_34 = local_t2p_l1563_0b31a137e5_0
            value_35 = value_34 == 383.0
            if value_35:
                return 83.0
            else:
                pass
            value_36 = local_t2p_l1563_0b31a137e5_0
            value_37 = value_36 >= 256.0
            value_38 = value_37
            if value_37:
                value_39 = local_t2p_l1563_0b31a137e5_0
                value_40 = value_39 <= 311.0
                value_38 = value_40
            value_41 = value_38
            if not value_38:
                value_42 = local_t2p_l1563_0b31a137e5_0
                value_43 = value_42 >= 330.0
                value_44 = value_43
                if value_43:
                    value_45 = local_t2p_l1563_0b31a137e5_0
                    value_46 = value_45 <= 375.0
                    value_44 = value_46
                value_41 = value_44
            if value_41:
                value_47 = local_t2p_l1563_0b31a137e5_0
                if 2.0 == 0.0:
                    value_48 = float('nan')
                else:
                    try:
                        value_48 = math.fmod(value_47, 2.0)
                    except ValueError:
                        value_48 = float('nan')
                value_49 = value_48 == 1.0
                if value_49:
                    value_51 = local_t2p_l1563_0b31a137e5_0
                    value_52 = value_51 - 1.0
                    value_50 = value_52
                else:
                    value_53 = local_t2p_l1563_0b31a137e5_0
                    value_50 = value_53
                return value_50
            else:
                pass
            value_54 = local_t2p_l1563_0b31a137e5_0
            value_55 = value_54 >= 313.0
            value_56 = value_55
            if value_55:
                value_57 = local_t2p_l1563_0b31a137e5_0
                value_58 = value_57 <= 328.0
                value_56 = value_58
            value_59 = value_56
            if not value_56:
                value_60 = local_t2p_l1563_0b31a137e5_0
                value_61 = value_60 >= 377.0
                value_62 = value_61
                if value_61:
                    value_63 = local_t2p_l1563_0b31a137e5_0
                    value_64 = value_63 <= 382.0
                    value_62 = value_64
                value_59 = value_62
            if value_59:
                value_65 = local_t2p_l1563_0b31a137e5_0
                if 2.0 == 0.0:
                    value_66 = float('nan')
                else:
                    try:
                        value_66 = math.fmod(value_65, 2.0)
                    except ValueError:
                        value_66 = float('nan')
                value_67 = value_66 == 0.0
                if value_67:
                    value_69 = local_t2p_l1563_0b31a137e5_0
                    value_70 = value_69 - 1.0
                    value_68 = value_70
                else:
                    value_71 = local_t2p_l1563_0b31a137e5_0
                    value_68 = value_71
                return value_68
            else:
                pass
            value_72 = local_t2p_l1563_0b31a137e5_0
            return value_72
        else:
            pass
        value_73 = local_t2p_l1563_0b31a137e5_0
        value_74 = value_73 >= 902.0
        value_75 = value_74
        if value_74:
            value_76 = local_t2p_l1563_0b31a137e5_0
            value_77 = value_76 <= 974.0
            value_75 = value_77
        if value_75:
            value_78 = local_t2p_l1563_0b31a137e5_0
            value_79 = value_78 >= 945.0
            value_80 = value_79
            if value_79:
                value_81 = local_t2p_l1563_0b31a137e5_0
                value_82 = value_81 <= 969.0
                value_80 = value_82
            value_83 = value_80
            if value_80:
                value_84 = local_t2p_l1563_0b31a137e5_0
                value_85 = value_84 != 962.0
                value_83 = value_85
            if value_83:
                value_86 = local_t2p_l1563_0b31a137e5_0
                value_87 = value_86 - 32.0
                return value_87
            else:
                pass
            value_88 = local_t2p_l1563_0b31a137e5_0
            value_89 = value_88 == 962.0
            if value_89:
                return 931.0
            else:
                pass
            value_90 = local_t2p_l1563_0b31a137e5_0
            value_91 = value_90 == 940.0
            if value_91:
                return 902.0
            else:
                pass
            value_92 = local_t2p_l1563_0b31a137e5_0
            value_93 = value_92 >= 941.0
            value_94 = value_93
            if value_93:
                value_95 = local_t2p_l1563_0b31a137e5_0
                value_96 = value_95 <= 943.0
                value_94 = value_96
            if value_94:
                value_97 = local_t2p_l1563_0b31a137e5_0
                value_98 = value_97 - 37.0
                return value_98
            else:
                pass
            value_99 = local_t2p_l1563_0b31a137e5_0
            value_100 = value_99 == 972.0
            if value_100:
                return 908.0
            else:
                pass
            value_101 = local_t2p_l1563_0b31a137e5_0
            value_102 = value_101 == 973.0
            value_103 = value_102
            if not value_102:
                value_104 = local_t2p_l1563_0b31a137e5_0
                value_105 = value_104 == 974.0
                value_103 = value_105
            if value_103:
                value_106 = local_t2p_l1563_0b31a137e5_0
                value_107 = value_106 - 63.0
                return value_107
            else:
                pass
            value_108 = local_t2p_l1563_0b31a137e5_0
            value_109 = value_108 == 970.0
            value_110 = value_109
            if not value_109:
                value_111 = local_t2p_l1563_0b31a137e5_0
                value_112 = value_111 == 971.0
                value_110 = value_112
            if value_110:
                value_113 = local_t2p_l1563_0b31a137e5_0
                value_114 = value_113 - 32.0
                return value_114
            else:
                pass
            value_115 = local_t2p_l1563_0b31a137e5_0
            value_116 = value_115 == 912.0
            value_117 = value_116
            if not value_116:
                value_118 = local_t2p_l1563_0b31a137e5_0
                value_119 = value_118 == 944.0
                value_117 = value_119
            if value_117:
                value_120 = -(1.0)
                return value_120
            else:
                pass
            value_121 = local_t2p_l1563_0b31a137e5_0
            return value_121
        else:
            pass
        value_122 = local_t2p_l1563_0b31a137e5_0
        value_123 = value_122 >= 1024.0
        value_124 = value_123
        if value_123:
            value_125 = local_t2p_l1563_0b31a137e5_0
            value_126 = value_125 <= 1327.0
            value_124 = value_126
        if value_124:
            value_127 = local_t2p_l1563_0b31a137e5_0
            value_128 = value_127 >= 1072.0
            value_129 = value_128
            if value_128:
                value_130 = local_t2p_l1563_0b31a137e5_0
                value_131 = value_130 <= 1103.0
                value_129 = value_131
            if value_129:
                value_132 = local_t2p_l1563_0b31a137e5_0
                value_133 = value_132 - 32.0
                return value_133
            else:
                pass
            value_134 = local_t2p_l1563_0b31a137e5_0
            value_135 = value_134 >= 1104.0
            value_136 = value_135
            if value_135:
                value_137 = local_t2p_l1563_0b31a137e5_0
                value_138 = value_137 <= 1119.0
                value_136 = value_138
            if value_136:
                value_139 = local_t2p_l1563_0b31a137e5_0
                value_140 = value_139 - 80.0
                return value_140
            else:
                pass
            value_141 = local_t2p_l1563_0b31a137e5_0
            value_142 = value_141 == 1231.0
            if value_142:
                return 1216.0
            else:
                pass
            value_143 = local_t2p_l1563_0b31a137e5_0
            value_144 = value_143 >= 1120.0
            value_145 = value_144
            if value_144:
                value_146 = local_t2p_l1563_0b31a137e5_0
                value_147 = value_146 <= 1153.0
                value_145 = value_147
            value_148 = value_145
            if not value_145:
                value_149 = local_t2p_l1563_0b31a137e5_0
                value_150 = value_149 >= 1162.0
                value_151 = value_150
                if value_150:
                    value_152 = local_t2p_l1563_0b31a137e5_0
                    value_153 = value_152 <= 1215.0
                    value_151 = value_153
                value_148 = value_151
            value_154 = value_148
            if not value_148:
                value_155 = local_t2p_l1563_0b31a137e5_0
                value_156 = value_155 >= 1232.0
                value_157 = value_156
                if value_156:
                    value_158 = local_t2p_l1563_0b31a137e5_0
                    value_159 = value_158 <= 1327.0
                    value_157 = value_159
                value_154 = value_157
            if value_154:
                value_160 = local_t2p_l1563_0b31a137e5_0
                if 2.0 == 0.0:
                    value_161 = float('nan')
                else:
                    try:
                        value_161 = math.fmod(value_160, 2.0)
                    except ValueError:
                        value_161 = float('nan')
                value_162 = value_161 == 1.0
                if value_162:
                    value_164 = local_t2p_l1563_0b31a137e5_0
                    value_165 = value_164 - 1.0
                    value_163 = value_165
                else:
                    value_166 = local_t2p_l1563_0b31a137e5_0
                    value_163 = value_166
                return value_163
            else:
                pass
            value_167 = local_t2p_l1563_0b31a137e5_0
            value_168 = value_167 >= 1217.0
            value_169 = value_168
            if value_168:
                value_170 = local_t2p_l1563_0b31a137e5_0
                value_171 = value_170 <= 1230.0
                value_169 = value_171
            if value_169:
                value_172 = local_t2p_l1563_0b31a137e5_0
                if 2.0 == 0.0:
                    value_173 = float('nan')
                else:
                    try:
                        value_173 = math.fmod(value_172, 2.0)
                    except ValueError:
                        value_173 = float('nan')
                value_174 = value_173 == 0.0
                if value_174:
                    value_176 = local_t2p_l1563_0b31a137e5_0
                    value_177 = value_176 - 1.0
                    value_175 = value_177
                else:
                    value_178 = local_t2p_l1563_0b31a137e5_0
                    value_175 = value_178
                return value_175
            else:
                pass
            value_179 = local_t2p_l1563_0b31a137e5_0
            return value_179
        else:
            pass
        value_180 = local_t2p_l1563_0b31a137e5_0
        value_181 = value_180 >= 65345.0
        value_182 = value_181
        if value_181:
            value_183 = local_t2p_l1563_0b31a137e5_0
            value_184 = value_183 <= 65370.0
            value_182 = value_184
        if value_182:
            value_185 = local_t2p_l1563_0b31a137e5_0
            value_186 = value_185 - 32.0
            return value_186
        else:
            pass
        value_187 = local_t2p_l1563_0b31a137e5_0
        value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_caseNotYet_183854____64df867a63(state, value_187, True)
        if value_188:
            value_190 = -(1.0)
            value_189 = value_190
        else:
            value_191 = local_t2p_l1563_0b31a137e5_0
            value_189 = value_191
        return value_189
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9 = False
def fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, local_t2p_l1656_22616d5f26_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9"
    if not _by_value:
        local_t2p_l1656_22616d5f26_0 = local_t2p_l1656_22616d5f26_0._value if not local_t2p_l1656_22616d5f26_0._state else local_t2p_l1656_22616d5f26_0.get()
    global _linked_fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9 = True
    try:
        value_2 = local_t2p_l1656_22616d5f26_0
        value_3 = fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_2, True)
        value_4 = not (value_3)
        if value_4:
            value_5 = local_t2p_l1656_22616d5f26_0
            value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
            value_7 = value_6 + " is not a function"
            value_8 = "" + value_7
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_8, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arraySpeciesCreate_199152_13b497f421 = False
def fn_t2p_rt_core_ts_arraySpeciesCreate_199152_13b497f421(state, local_t2p_l1705_ce9486d568_0, local_t2p_l1706_072e590982_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arraySpeciesCreate_199152_13b497f421"
    if not _by_value:
        local_t2p_l1705_ce9486d568_0 = local_t2p_l1705_ce9486d568_0._value if not local_t2p_l1705_ce9486d568_0._state else local_t2p_l1705_ce9486d568_0.get()
        local_t2p_l1706_072e590982_1 = local_t2p_l1706_072e590982_1._value if not local_t2p_l1706_072e590982_1._state else local_t2p_l1706_072e590982_1.get()
    global _linked_fn_t2p_rt_core_ts_arraySpeciesCreate_199152_13b497f421, unit_73e301235121, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arraySpeciesCreate_199152_13b497f421:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arraySpeciesCreate_199152_13b497f421 = True
    try:
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l1707_3c87365ab9_3 = _Cell(value_3)
        value_5 = local_t2p_l1705_ce9486d568_0
        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_5, True)
        if value_6:
            value_7 = local_t2p_l1705_ce9486d568_0
            value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "constructor", True)
            local_t2p_l1707_3c87365ab9_3._value = value_8
            local_t2p_l1707_3c87365ab9_3._state = 0
            value_9 = local_t2p_l1707_3c87365ab9_3._value if not local_t2p_l1707_3c87365ab9_3._state else local_t2p_l1707_3c87365ab9_3.get()
            value_10 = value_9.tag
            value_11 = value_10 == 7
            if value_11:
                value_12 = local_t2p_l1707_3c87365ab9_3._value if not local_t2p_l1707_3c87365ab9_3._state else local_t2p_l1707_3c87365ab9_3.get()
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "species", True)
                value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
                local_t2p_l1707_3c87365ab9_3._value = value_14
                local_t2p_l1707_3c87365ab9_3._state = 0
                value_15 = local_t2p_l1707_3c87365ab9_3._value if not local_t2p_l1707_3c87365ab9_3._state else local_t2p_l1707_3c87365ab9_3.get()
                value_16 = value_15.tag
                value_17 = value_16 == 1
                if value_17:
                    value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    local_t2p_l1707_3c87365ab9_3._value = value_18
                    local_t2p_l1707_3c87365ab9_3._state = 0
                else:
                    pass
            else:
                pass
        else:
            pass
        value_19 = local_t2p_l1707_3c87365ab9_3._value if not local_t2p_l1707_3c87365ab9_3._state else local_t2p_l1707_3c87365ab9_3.get()
        value_20 = value_19.tag
        value_21 = value_20 == 0
        value_22 = value_21
        if not value_21:
            value_23 = local_t2p_l1707_3c87365ab9_3._value if not local_t2p_l1707_3c87365ab9_3._state else local_t2p_l1707_3c87365ab9_3.get()
            value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state)
            value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_23, value_24, True)
            value_22 = value_25
        if value_22:
            value_26 = local_t2p_l1706_072e590982_1
            value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27(state, value_26, True)
            local_t2p_l1708_1a9188ee38_27 = value_27
            value_29 = local_t2p_l1705_ce9486d568_0
            value_30 = value_29.tag
            value_31 = value_30 == 7
            value_32 = value_31
            if value_31:
                value_33 = local_t2p_l1705_ce9486d568_0
                if value_33.tag != 7:
                    raise PortableFault(1, None)
                value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[6].get() if value_35._addressed & (1 << 6) else value_35._fields[6])
                value_37 = _storage._read_tag_f170232bf178d6(value_36, None)
                value_38 = value_37 == 3
                value_32 = value_38
            value_39 = value_32
            if value_32:
                value_40 = local_t2p_l1708_1a9188ee38_27
                value_41 = value_40.tag
                value_42 = value_41 == 7
                value_39 = value_42
            value_43 = value_39
            if value_39:
                value_44 = local_t2p_l1708_1a9188ee38_27
                if value_44.tag != 7:
                    raise PortableFault(1, None)
                value_45 = (value_44._payload[0] if type(value_44._payload) is tuple else value_44._payload[0].get())
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = (value_46._fields[6].get() if value_46._addressed & (1 << 6) else value_46._fields[6])
                value_48 = _storage._read_tag_f170232bf178d6(value_47, None)
                value_49 = value_48 == 3
                value_43 = value_49
            if value_43:
                value_50 = None
                try:
                    value_52 = local_t2p_l1708_1a9188ee38_27
                    if value_52.tag != 7:
                        raise PortableFault(1, None)
                    value_53 = (value_52._payload[0] if type(value_52._payload) is tuple else value_52._payload[0].get())
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = (value_54._fields[6].get() if value_54._addressed & (1 << 6) else value_54._fields[6])
                    if value_55.tag != 3:
                        raise PortableFault(1, None)
                    value_56 = (value_55._payload[2] if type(value_55._payload) is tuple else value_55._payload[2].get())
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56._value if not value_56._state else value_56.get()
                    value_51 = value_57
                except PortableFault as value_58:
                    value_50 = value_58
                    value_51 = None
                value_59 = local_t2p_l1705_ce9486d568_0
                if value_59.tag != 7:
                    raise PortableFault(1, None)
                value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60._value if not value_60._state else value_60.get()
                value_62 = (value_61._fields[6].get() if value_61._addressed & (1 << 6) else value_61._fields[6])
                if value_62.tag != 3:
                    raise PortableFault(1, None)
                value_63 = (value_62._payload[2] if type(value_62._payload) is tuple else value_62._payload[2].get())
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63._value if not value_63._state else value_63.get()
                value_65 = (value_64._fields[1].get() if value_64._addressed & (1 << 1) else value_64._fields[1])
                if value_50 is not None:
                    raise value_50
                value_51._cell(1).value = value_65
            else:
                pass
            value_66 = local_t2p_l1708_1a9188ee38_27
            return value_66
        else:
            pass
        value_67 = local_t2p_l1707_3c87365ab9_3._value if not local_t2p_l1707_3c87365ab9_3._state else local_t2p_l1707_3c87365ab9_3.get()
        value_68 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, value_67, True)
        value_69 = not (value_68)
        if value_69:
            value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "object.constructor[Symbol.species] is not a constructor", True)
            return value_70
        else:
            pass
        value_71 = local_t2p_l1707_3c87365ab9_3._value if not local_t2p_l1707_3c87365ab9_3._state else local_t2p_l1707_3c87365ab9_3.get()
        value_72 = local_t2p_l1706_072e590982_1
        value_73 = value_72
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_73,))
        value_75 = _Cell(value_74)
        value_76 = _Vector([value_75], 1)
        local_t2p_l1709_3be538cd91_76 = _Cell(value_76)
        value_78 = local_t2p_l1709_3be538cd91_76
        value_79 = value_78
        value_80 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_71, value_79, True)
        return value_80
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayFlat_203704____f53d39de1f = False
def fn_t2p_rt_core_ts_arrayFlat_203704____f53d39de1f(state, local_t2p_l1767_da81caf929_0, local_t2p_l1768_42c9df9c34_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayFlat_203704____f53d39de1f"
    if not _by_value:
        local_t2p_l1767_da81caf929_0 = local_t2p_l1767_da81caf929_0._value if not local_t2p_l1767_da81caf929_0._state else local_t2p_l1767_da81caf929_0.get()
        local_t2p_l1768_42c9df9c34_1 = local_t2p_l1768_42c9df9c34_1._value if not local_t2p_l1768_42c9df9c34_1._state else local_t2p_l1768_42c9df9c34_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayFlat_203704____f53d39de1f, unit_51fda80c043a, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayFlat_203704____f53d39de1f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayFlat_203704____f53d39de1f = True
    try:
        value_3 = local_t2p_l1767_da81caf929_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1769_49d1eccc2f_4 = value_4
        value_6 = local_t2p_l1768_42c9df9c34_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l1770_1bbe12fe52_7 = value_7
        local_t2p_l1771_dbf24c329b_8 = 1.0
        value_10 = local_t2p_l1770_1bbe12fe52_7
        value_11 = value_10.tag
        value_12 = value_11 != 0
        if value_12:
            value_13 = local_t2p_l1770_1bbe12fe52_7
            value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_13, True)
            local_t2p_l1771_dbf24c329b_8 = value_14
            value_15 = local_t2p_l1771_dbf24c329b_8
            value_16 = value_15 < 0.0
            if value_16:
                local_t2p_l1771_dbf24c329b_8 = 0.0
            else:
                pass
        else:
            pass
        value_17 = local_t2p_l1767_da81caf929_0
        value_18 = fn_t2p_rt_core_ts_arraySpeciesCreate_199152_13b497f421(state, value_17, 0.0, True)
        local_t2p_l1772_72bdba7adb_18 = value_18
        value_20 = local_t2p_l1772_72bdba7adb_18
        value_21 = local_t2p_l1767_da81caf929_0
        value_22 = local_t2p_l1769_49d1eccc2f_4
        value_23 = local_t2p_l1771_dbf24c329b_8
        value_24 = unit_de618a50001c.fn_t2p_rt_core_ts_arrayFlatInto_203183____7e6bdc8d0d(state, value_20, 0.0, value_21, value_22, value_23, True)
        value_25 = local_t2p_l1772_72bdba7adb_18
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayLastIndexOf_207397___8373cbdaf5 = False
def fn_t2p_rt_core_ts_arrayLastIndexOf_207397___8373cbdaf5(state, local_t2p_l1838_93c4bf17fb_0, local_t2p_l1839_d5e07013e0_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayLastIndexOf_207397___8373cbdaf5"
    if not _by_value:
        local_t2p_l1838_93c4bf17fb_0 = local_t2p_l1838_93c4bf17fb_0._value if not local_t2p_l1838_93c4bf17fb_0._state else local_t2p_l1838_93c4bf17fb_0.get()
        local_t2p_l1839_d5e07013e0_1 = local_t2p_l1839_d5e07013e0_1._value if not local_t2p_l1839_d5e07013e0_1._state else local_t2p_l1839_d5e07013e0_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayLastIndexOf_207397___8373cbdaf5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayLastIndexOf_207397___8373cbdaf5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayLastIndexOf_207397___8373cbdaf5 = True
    try:
        value_3 = local_t2p_l1838_93c4bf17fb_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1840_519ddbc968_4 = value_4
        value_6 = local_t2p_l1840_519ddbc968_4
        value_7 = value_6 == 0.0
        if value_7:
            value_8 = -(1.0)
            value_9 = value_8
            value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
            return value_10
        else:
            pass
        value_11 = local_t2p_l1839_d5e07013e0_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        local_t2p_l1841_37671b7c6f_12 = value_12
        value_14 = local_t2p_l1839_d5e07013e0_1
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = len(value_15.cells)
        value_17 = int(value_16) & ((1 << 64) - 1)
        value_18 = float(value_17)
        value_19 = value_18 > 1.0
        if value_19:
            value_21 = local_t2p_l1839_d5e07013e0_1
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = 1.0
            if math.isnan(value_23):
                value_23 = 0
            elif math.isinf(value_23):
                value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
            else:
                value_23 = int(value_23)
            value_24 = int(value_23) & ((1 << 64) - 1)
            if value_24 < 0 or value_24 >= len(value_22.cells):
                raise PortableFault(1, None)
            value_25 = value_22.cells[value_24]
            value_25 = value_25._value if not value_25._state else value_25.get()
            value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_25, True)
            value_20 = value_26
        else:
            value_27 = local_t2p_l1840_519ddbc968_4
            value_28 = value_27 - 1.0
            value_20 = value_28
        local_t2p_l1842_ea6b8f385e_28 = value_20
        value_30 = local_t2p_l1842_ea6b8f385e_28
        value_31 = value_30 < 0.0
        if value_31:
            value_33 = local_t2p_l1840_519ddbc968_4
            value_34 = local_t2p_l1842_ea6b8f385e_28
            value_35 = value_33 + value_34
            value_32 = value_35
        else:
            value_36 = local_t2p_l1842_ea6b8f385e_28
            value_37 = local_t2p_l1840_519ddbc968_4
            value_38 = value_36 < value_37
            if value_38:
                value_40 = local_t2p_l1842_ea6b8f385e_28
                value_39 = value_40
            else:
                value_41 = local_t2p_l1840_519ddbc968_4
                value_42 = value_41 - 1.0
                value_39 = value_42
            value_32 = value_39
        local_t2p_l1843_a2928fea3d_42 = value_32
        while True:
            value_44 = local_t2p_l1843_a2928fea3d_42
            value_45 = value_44 >= 0.0
            value_46 = value_45
            if not value_46:
                break
            try:
                value_47 = local_t2p_l1838_93c4bf17fb_0
                value_48 = local_t2p_l1843_a2928fea3d_42
                local_t2p_l1844_94b0f3c920_48 = value_48
                value_50 = local_t2p_l1844_94b0f3c920_48
                value_51 = value_50 == 0.0
                if value_51:
                    value_52 = "0"
                else:
                    value_53 = local_t2p_l1844_94b0f3c920_48
                    value_54 = _t2p_float_text(value_53, 64, "Decimal")
                    value_52 = value_54
                value_55 = value_52
                value_56 = "" + value_55
                value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_47, value_56, True)
                value_58 = value_57
                if value_57:
                    value_59 = local_t2p_l1838_93c4bf17fb_0
                    value_60 = local_t2p_l1843_a2928fea3d_42
                    value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_59, value_60, True)
                    value_62 = local_t2p_l1841_37671b7c6f_12
                    value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPrimitiveEqual_116942___1296138085(state, value_61, value_62, True)
                    value_58 = value_63
                if value_58:
                    value_64 = local_t2p_l1843_a2928fea3d_42
                    value_65 = value_64
                    value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_65,))
                    return value_66
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_67 = local_t2p_l1843_a2928fea3d_42
                value_68 = value_67 - 1.0
                local_t2p_l1843_a2928fea3d_42 = value_68
            except _Continue:
                continue
            except _Break:
                break
        value_69 = -(1.0)
        value_70 = value_69
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_70,))
        return value_71
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_functionCall_233380____163220df3b = False
def fn_t2p_rt_core_ts_functionCall_233380____163220df3b(state, local_t2p_l2120_0c71126b93_0, local_t2p_l2121_c76f1d3870_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_functionCall_233380____163220df3b"
    if not _by_value:
        local_t2p_l2120_0c71126b93_0 = local_t2p_l2120_0c71126b93_0._value if not local_t2p_l2120_0c71126b93_0._state else local_t2p_l2120_0c71126b93_0.get()
        local_t2p_l2121_c76f1d3870_1 = local_t2p_l2121_c76f1d3870_1._value if not local_t2p_l2121_c76f1d3870_1._state else local_t2p_l2121_c76f1d3870_1.get()
    global _linked_fn_t2p_rt_core_ts_functionCall_233380____163220df3b, unit_51fda80c043a, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_functionCall_233380____163220df3b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_functionCall_233380____163220df3b = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l2122_6c96736bc2_3 = _Cell(value_3)
        value_5 = local_t2p_l2122_6c96736bc2_3
        value_6 = value_5
        local_t2p_l2123_8a9aa65f75_6 = value_6
        local_t2p_l2124_0126ad29f4_7 = 1.0
        while True:
            value_9 = local_t2p_l2124_0126ad29f4_7
            value_10 = local_t2p_l2121_c76f1d3870_1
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
                value_17 = local_t2p_l2123_8a9aa65f75_6
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l2121_c76f1d3870_1
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l2124_0126ad29f4_7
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
                value_27 = local_t2p_l2124_0126ad29f4_7
                value_28 = value_27 + 1.0
                local_t2p_l2124_0126ad29f4_7 = value_28
            except _Continue:
                continue
            except _Break:
                break
        value_29 = local_t2p_l2120_0c71126b93_0
        value_30 = local_t2p_l2121_c76f1d3870_1
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_30, 0.0, True)
        value_32 = local_t2p_l2123_8a9aa65f75_6
        value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_29, value_31, value_32, True)
        return value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_restrictedFunctionPropert_a62edf41f3 = False
def fn_t2p_rt_core_ts_restrictedFunctionPropert_a62edf41f3(state, local_t2p_l2424_712b84b5cb_0, local_t2p_l2425_df8ff3e925_1):
    "Generated function: fn_t2p_rt_core_ts_restrictedFunctionPropert_a62edf41f3"
    global _linked_fn_t2p_rt_core_ts_restrictedFunctionPropert_a62edf41f3, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_restrictedFunctionPropert_a62edf41f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_restrictedFunctionPropert_a62edf41f3 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "'caller', 'callee', and 'arguments' properties may not be accessed on strict mode functions or the arguments objects for calls to them", True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274079____43b5596540 = False
def fn_t2p_rt_core_ts_t2p_top_274079____43b5596540(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274079____43b5596540"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274079____43b5596540, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274079____43b5596540:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_274079____43b5596540 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_de618a50001c.fn_t2p_rt_core_ts_stringCharAt_166472____de98f51d06(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_stringCharAt_166472____de98f51d06, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_stringCharAt_166472____de98f51d06), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "charAt", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274660____bc07410614 = False
def fn_t2p_rt_core_ts_t2p_top_274660____bc07410614(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274660____bc07410614"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274660____bc07410614, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274660____bc07410614:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274660____bc07410614 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_232313f05355.fn_t2p_rt_core_ts_stringSubstr_170283____c9aea3df1f(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_232313f05355.fn_t2p_rt_core_ts_stringSubstr_170283____c9aea3df1f, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_stringSubstr_170283____c9aea3df1f), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "substr", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275369____d5662444c2 = False
def fn_t2p_rt_core_ts_t2p_top_275369____d5662444c2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275369____d5662444c2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275369____d5662444c2, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275369____d5662444c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_275369____d5662444c2 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringMatchAll_179682____50d344c5e7(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringMatchAll_179682____50d344c5e7, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringMatchAll_179682____50d344c5e7), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "matchAll", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayKeys_278018____98d3182713 = False
def fn_t2p_rt_core_ts_arrayKeys_278018____98d3182713(state, local_t2p_l2451_e67bed8ef2_0, local_t2p_l2452_101c308f0b_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayKeys_278018____98d3182713"
    if not _by_value:
        local_t2p_l2451_e67bed8ef2_0 = local_t2p_l2451_e67bed8ef2_0._value if not local_t2p_l2451_e67bed8ef2_0._state else local_t2p_l2451_e67bed8ef2_0.get()
    global _linked_fn_t2p_rt_core_ts_arrayKeys_278018____98d3182713, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_arrayKeys_278018____98d3182713:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_arrayKeys_278018____98d3182713 = True
    try:
        value_3 = local_t2p_l2451_e67bed8ef2_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b(state, value_3, True)
        value_5 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_b5f8a815a8
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_4, "array-keys", value_5, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_acquireIterator_284568____2fdc4be384 = False
def fn_t2p_rt_core_ts_acquireIterator_284568____2fdc4be384(state, local_t2p_l2494_0722de456a_0, local_t2p_l2495_13b9f85965_1, local_t2p_l2496_cc2474c345_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_acquireIterator_284568____2fdc4be384"
    if not _by_value:
        local_t2p_l2494_0722de456a_0 = local_t2p_l2494_0722de456a_0._value if not local_t2p_l2494_0722de456a_0._state else local_t2p_l2494_0722de456a_0.get()
        local_t2p_l2495_13b9f85965_1 = local_t2p_l2495_13b9f85965_1._value if not local_t2p_l2495_13b9f85965_1._state else local_t2p_l2495_13b9f85965_1.get()
        local_t2p_l2496_cc2474c345_2 = local_t2p_l2496_cc2474c345_2._value if not local_t2p_l2496_cc2474c345_2._state else local_t2p_l2496_cc2474c345_2.get()
    global _linked_fn_t2p_rt_core_ts_acquireIterator_284568____2fdc4be384, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_acquireIterator_284568____2fdc4be384:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_acquireIterator_284568____2fdc4be384 = True
    try:
        value_4 = local_t2p_l2494_0722de456a_0
        value_5 = value_4.tag
        value_6 = value_5 == 0
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l2494_0722de456a_0
            value_9 = value_8.tag
            value_10 = value_9 == 1
            value_7 = value_10
        local_t2p_l2497_7055b39e26_10 = value_7
        value_12 = local_t2p_l2497_7055b39e26_10
        value_13 = not (value_12)
        if value_13:
            value_14 = local_t2p_l2494_0722de456a_0
            value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
            value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
            local_t2p_l2498_a9388efdb3_16 = value_16
            value_18 = local_t2p_l2498_a9388efdb3_16
            value_19 = fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_18, True)
            if value_19:
                value_20 = local_t2p_l2494_0722de456a_0
                value_21 = local_t2p_l2498_a9388efdb3_16
                value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c(state, value_20, value_21, True)
                return value_22
            else:
                pass
        else:
            pass
        value_23 = local_t2p_l2496_cc2474c345_2
        if value_23:
            value_24 = local_t2p_l2495_13b9f85965_1
            value_25 = value_24 == ""
            if value_25:
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: this non-iterable source expression needs its original for-of diagnostic", True)
                return value_26
            else:
                pass
            value_27 = local_t2p_l2495_13b9f85965_1
            value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_27, True)
            return value_28
        else:
            pass
        value_29 = local_t2p_l2497_7055b39e26_10
        if value_29:
            value_31 = local_t2p_l2494_0722de456a_0
            value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_31, True)
            value_30 = value_32
        else:
            value_33 = local_t2p_l2494_0722de456a_0
            value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_33, True)
            value_30 = value_34
        value_35 = value_30 + " is not iterable"
        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_35, True)
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSpread_289802____21aa4e144c = False
def fn_t2p_rt_core_ts_jsSpread_289802____21aa4e144c(state, local_t2p_l2533_5b7605ef2d_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsSpread_289802____21aa4e144c"
    if not _by_value:
        local_t2p_l2533_5b7605ef2d_0 = local_t2p_l2533_5b7605ef2d_0._value if not local_t2p_l2533_5b7605ef2d_0._state else local_t2p_l2533_5b7605ef2d_0.get()
    global _linked_fn_t2p_rt_core_ts_jsSpread_289802____21aa4e144c, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsSpread_289802____21aa4e144c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsSpread_289802____21aa4e144c = True
    try:
        value_2 = local_t2p_l2533_5b7605ef2d_0
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_2, True)
        local_t2p_l2534_59802df045_3 = value_3
        value_5 = _Vector([], 0)
        local_t2p_l2535_f6d4c1648e_5 = _Cell(value_5)
        value_7 = local_t2p_l2535_f6d4c1648e_5
        value_8 = value_7
        local_t2p_l2536_8bc1e3e160_8 = value_8
        value_10 = local_t2p_l2534_59802df045_3
        value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_10, 0.0, True)
        local_t2p_l2537_b88b4154ab_11 = value_11
        while True:
            value_13 = local_t2p_l2537_b88b4154ab_11
            value_14 = value_13 >= 0.0
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l2536_8bc1e3e160_8
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l2534_59802df045_3
                value_19 = local_t2p_l2537_b88b4154ab_11
                value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_18, value_19, True)
                value_21 = value_17.capacity
                try:
                    value_17.cells.append(_Cell(value_20))
                    value_22 = len(value_17.cells)
                    value_17.capacity = value_21 if value_22 <= value_21 else max(value_22, max(1, value_21 * 2))
                    if value_17.capacity != value_21:
                        value_17.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_23 = local_t2p_l2534_59802df045_3
                value_24 = local_t2p_l2537_b88b4154ab_11
                value_25 = value_24 + 1.0
                value_26 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_23, value_25, True)
                local_t2p_l2537_b88b4154ab_11 = value_26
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
        value_27 = local_t2p_l2536_8bc1e3e160_8
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakSetHas_297405____58514f14a0 = False
def fn_t2p_rt_core_ts_weakSetHas_297405____58514f14a0(state, local_t2p_l2587_8e0a1c6a47_0, local_t2p_l2588_fa62c119a8_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_weakSetHas_297405____58514f14a0"
    if not _by_value:
        local_t2p_l2587_8e0a1c6a47_0 = local_t2p_l2587_8e0a1c6a47_0._value if not local_t2p_l2587_8e0a1c6a47_0._state else local_t2p_l2587_8e0a1c6a47_0.get()
        local_t2p_l2588_fa62c119a8_1 = local_t2p_l2588_fa62c119a8_1._value if not local_t2p_l2588_fa62c119a8_1._state else local_t2p_l2588_fa62c119a8_1.get()
    global _linked_fn_t2p_rt_core_ts_weakSetHas_297405____58514f14a0, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_weakSetHas_297405____58514f14a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_weakSetHas_297405____58514f14a0 = True
    try:
        value_3 = local_t2p_l2587_8e0a1c6a47_0
        value_4 = local_t2p_l2588_fa62c119a8_1
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75(state, value_3, value_4, True, False, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_entriesClear_307480____0354312898 = False
def fn_t2p_rt_core_ts_entriesClear_307480____0354312898(state, local_t2p_l2678_e604e47136_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_entriesClear_307480____0354312898"
    if not _by_value:
        local_t2p_l2678_e604e47136_0 = local_t2p_l2678_e604e47136_0._value if not local_t2p_l2678_e604e47136_0._state else local_t2p_l2678_e604e47136_0.get()
    global _linked_fn_t2p_rt_core_ts_entriesClear_307480____0354312898, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_entriesClear_307480____0354312898:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_entriesClear_307480____0354312898 = True
    try:
        local_t2p_l2679_6bc98fd03f_1 = 0.0
        while True:
            value_3 = local_t2p_l2679_6bc98fd03f_1
            value_4 = local_t2p_l2678_e604e47136_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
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
                value_13 = local_t2p_l2678_e604e47136_0
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = local_t2p_l2679_6bc98fd03f_1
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
                if value_20:
                    value_21 = None
                    try:
                        value_23 = local_t2p_l2678_e604e47136_0
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23._value if not value_23._state else value_23.get()
                        value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25._value if not value_25._state else value_25.get()
                        value_22 = value_26
                    except PortableFault as value_27:
                        value_21 = value_27
                        value_22 = None
                    value_28 = local_t2p_l2679_6bc98fd03f_1
                    value_29 = value_28
                    if math.isnan(value_29):
                        value_29 = 0
                    elif math.isinf(value_29):
                        value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                    else:
                        value_29 = int(value_29)
                    value_30 = int(value_29) & ((1 << 64) - 1)
                    if value_21 is not None:
                        raise value_21
                    if value_30 < 0 or value_30 >= len(value_22.cells):
                        raise PortableFault(1, None)
                    value_22.cells[value_30].value = False
                    value_31 = None
                    try:
                        value_33 = local_t2p_l2678_e604e47136_0
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33._value if not value_33._state else value_33.get()
                        value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35._value if not value_35._state else value_35.get()
                        value_32 = value_36
                    except PortableFault as value_37:
                        value_31 = value_37
                        value_32 = None
                    value_38 = local_t2p_l2679_6bc98fd03f_1
                    value_39 = value_38
                    if math.isnan(value_39):
                        value_39 = 0
                    elif math.isinf(value_39):
                        value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                    else:
                        value_39 = int(value_39)
                    value_40 = int(value_39) & ((1 << 64) - 1)
                    value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    if value_31 is not None:
                        raise value_31
                    if value_40 < 0 or value_40 >= len(value_32.cells):
                        raise PortableFault(1, None)
                    value_32.cells[value_40].value = value_41
                    value_42 = None
                    try:
                        value_44 = local_t2p_l2678_e604e47136_0
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44._value if not value_44._state else value_44.get()
                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46._value if not value_46._state else value_46.get()
                        value_43 = value_47
                    except PortableFault as value_48:
                        value_42 = value_48
                        value_43 = None
                    value_49 = local_t2p_l2679_6bc98fd03f_1
                    value_50 = value_49
                    if math.isnan(value_50):
                        value_50 = 0
                    elif math.isinf(value_50):
                        value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                    else:
                        value_50 = int(value_50)
                    value_51 = int(value_50) & ((1 << 64) - 1)
                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    if value_42 is not None:
                        raise value_42
                    if value_51 < 0 or value_51 >= len(value_43.cells):
                        raise PortableFault(1, None)
                    value_43.cells[value_51].value = value_52
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_53 = local_t2p_l2679_6bc98fd03f_1
                value_54 = value_53 + 1.0
                local_t2p_l2679_6bc98fd03f_1 = value_54
            except _Continue:
                continue
            except _Break:
                break
        value_55 = None
        try:
            value_57 = local_t2p_l2678_e604e47136_0
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_56 = value_58
        except PortableFault as value_59:
            value_55 = value_59
            value_56 = None
        if value_55 is not None:
            raise value_55
        value_56._cell(3).value = 0.0
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSetClass_314148____202b591e49 = False
def fn_t2p_rt_core_ts_jsSetClass_314148____202b591e49(state):
    "Generated function: fn_t2p_rt_core_ts_jsSetClass_314148____202b591e49"
    global _linked_fn_t2p_rt_core_ts_jsSetClass_314148____202b591e49, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsSetClass_314148____202b591e49:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsSetClass_314148____202b591e49 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_setClassCache_14957____01f8b970d4
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return unit_51fda80c043a.fn_t2p_rt_core_ts_setConstruct_309634____7ba0f595dd(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_setConstruct_309634____7ba0f595dd, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_setConstruct_309634____7ba0f595dd), (state, ))
            value_5 = value_4()
            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5(state, "Set", value_5, value_6, True)
            local_t2p_l2750_14e7bdb24f_7 = value_7
            value_9 = local_t2p_l2750_14e7bdb24f_7
            value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "prototype", True)
            local_t2p_l2751_aff6bbbb2e_10 = value_10
            value_12 = local_t2p_l2751_aff6bbbb2e_10
            value_13 = value_12.tag
            value_14 = value_13 == 7
            if value_14:
                value_15 = None
                try:
                    value_17 = local_t2p_l2751_aff6bbbb2e_10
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
                value_16._cell(8).value = "Set"
                value_21 = local_t2p_l2751_aff6bbbb2e_10
                if value_21.tag != 7:
                    raise PortableFault(1, None)
                value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
                def value_23():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_setAdd_311787____e9cad9ce2c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_23()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_setAdd_311787____e9cad9ce2c, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_setAdd_311787____e9cad9ce2c), (state, ))
                value_24 = value_23()
                value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_22, "add", value_24, True)
                value_26 = local_t2p_l2751_aff6bbbb2e_10
                if value_26.tag != 7:
                    raise PortableFault(1, None)
                value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
                def value_28():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_setHas_311934____53acb0adfc(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_28()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_setHas_311934____53acb0adfc, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_setHas_311934____53acb0adfc), (state, ))
                value_29 = value_28()
                value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_27, "has", value_29, True)
                value_31 = local_t2p_l2751_aff6bbbb2e_10
                if value_31.tag != 7:
                    raise PortableFault(1, None)
                value_32 = (value_31._payload[0] if type(value_31._payload) is tuple else value_31._payload[0].get())
                def value_33():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_setDelete_312090____8c2f4353ce(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_33()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_setDelete_312090____8c2f4353ce, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_setDelete_312090____8c2f4353ce), (state, ))
                value_34 = value_33()
                value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_32, "delete", value_34, True)
                value_36 = local_t2p_l2751_aff6bbbb2e_10
                if value_36.tag != 7:
                    raise PortableFault(1, None)
                value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
                def value_38():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_setClear_312250____de9b35034d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_38()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_setClear_312250____de9b35034d, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_setClear_312250____de9b35034d), (state, ))
                value_39 = value_38()
                value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_37, "clear", value_39, True)
                value_41 = local_t2p_l2751_aff6bbbb2e_10
                if value_41.tag != 7:
                    raise PortableFault(1, None)
                value_42 = (value_41._payload[0] if type(value_41._payload) is tuple else value_41._payload[0].get())
                def value_43():
                    def invoke(argument0, argument1):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_setForEach_312516____2ecc328a50(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_43()
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_setForEach_312516____2ecc328a50, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_setForEach_312516____2ecc328a50), (state, ))
                value_44 = value_43()
                value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_42, "forEach", value_44, True)
                value_46 = local_t2p_l2751_aff6bbbb2e_10
                if value_46.tag != 7:
                    raise PortableFault(1, None)
                value_47 = (value_46._payload[0] if type(value_46._payload) is tuple else value_46._payload[0].get())
                def value_48():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_setValues_312865____96cec22bc5(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_48()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_setValues_312865____96cec22bc5, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_setValues_312865____96cec22bc5), (state, ))
                value_49 = value_48()
                value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_47, "values", value_49, True)
                value_51 = local_t2p_l2751_aff6bbbb2e_10
                if value_51.tag != 7:
                    raise PortableFault(1, None)
                value_52 = (value_51._payload[0] if type(value_51._payload) is tuple else value_51._payload[0].get())
                def value_53():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_setValues_312865____96cec22bc5(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_53()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_setValues_312865____96cec22bc5, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_setValues_312865____96cec22bc5), (state, ))
                value_54 = value_53()
                value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_52, "keys", value_54, True)
                value_56 = local_t2p_l2751_aff6bbbb2e_10
                if value_56.tag != 7:
                    raise PortableFault(1, None)
                value_57 = (value_56._payload[0] if type(value_56._payload) is tuple else value_56._payload[0].get())
                def value_58():
                    def invoke(argument0, argument1):
                        return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_setSize_312387____e055f6767e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_58()
                    return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_setSize_312387____e055f6767e, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_setSize_312387____e055f6767e), (state, ))
                value_59 = value_58()
                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "get size", value_59, True)
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_57, "size", value_60, value_61, False, True)
                value_63 = local_t2p_l2751_aff6bbbb2e_10
                if value_63.tag != 7:
                    raise PortableFault(1, None)
                value_64 = (value_63._payload[0] if type(value_63._payload) is tuple else value_63._payload[0].get())
                def value_65():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_setEntries_278603____0a0dcb0f4a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_65()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_setEntries_278603____0a0dcb0f4a, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_setEntries_278603____0a0dcb0f4a), (state, ))
                value_66 = value_65()
                value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "entries", 0.0, value_66, True)
                value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_64, "entries", value_67, False, True, True, True)
                value_69 = local_t2p_l2751_aff6bbbb2e_10
                if value_69.tag != 7:
                    raise PortableFault(1, None)
                value_70 = (value_69._payload[0] if type(value_69._payload) is tuple else value_69._payload[0].get())
                value_71 = local_t2p_l2751_aff6bbbb2e_10
                value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "values", True)
                value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_70, "keys", value_72, False, True, True, True)
                value_74 = local_t2p_l2751_aff6bbbb2e_10
                if value_74.tag != 7:
                    raise PortableFault(1, None)
                value_75 = (value_74._payload[0] if type(value_74._payload) is tuple else value_74._payload[0].get())
                value_76 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
                value_77 = local_t2p_l2751_aff6bbbb2e_10
                value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "values", True)
                value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_75, value_76, value_78, False, True, True, True)
                value_80 = local_t2p_l2751_aff6bbbb2e_10
                if value_80.tag != 7:
                    raise PortableFault(1, None)
                value_81 = (value_80._payload[0] if type(value_80._payload) is tuple else value_80._payload[0].get())
                value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_81, "Set.prototype", True)
            else:
                pass
            value_83 = local_t2p_l2750_14e7bdb24f_7
            value_84 = value_83.tag
            value_85 = value_84 == 7
            if value_85:
                value_86 = local_t2p_l2750_14e7bdb24f_7
                if value_86.tag != 7:
                    raise PortableFault(1, None)
                value_87 = (value_86._payload[0] if type(value_86._payload) is tuple else value_86._payload[0].get())
                value_88 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_87, "Set", True)
                value_89 = local_t2p_l2750_14e7bdb24f_7
                value_90 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717(state, value_89, True)
            else:
                pass
            value_91 = local_t2p_l2750_14e7bdb24f_7
            state.global_t2p_rt_core_ts_setClassCache_14957____01f8b970d4.value = value_91
        else:
            pass
        value_92 = state.global_t2p_rt_core_ts_setClassCache_14957____01f8b970d4
        value_92 = value_92._value if not value_92._state else value_92.get()
        return value_92
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_ownKeys_320396____fcba113154 = False
def fn_t2p_rt_core_ts_ownKeys_320396____fcba113154(state, local_t2p_l2799_5083a3a16b_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_ownKeys_320396____fcba113154"
    if not _by_value:
        local_t2p_l2799_5083a3a16b_0 = local_t2p_l2799_5083a3a16b_0._value if not local_t2p_l2799_5083a3a16b_0._state else local_t2p_l2799_5083a3a16b_0.get()
    global _linked_fn_t2p_rt_core_ts_ownKeys_320396____fcba113154, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_ownKeys_320396____fcba113154:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_ownKeys_320396____fcba113154 = True
    try:
        value_2 = local_t2p_l2799_5083a3a16b_0
        value_3 = unit_de618a50001c.fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0(state, value_2, True, True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectKeys_345218____0ebdf3d0d0 = False
def fn_t2p_rt_core_ts_objectKeys_345218____0ebdf3d0d0(state, local_t2p_l3001_4271ffbde1_0, local_t2p_l3002_91894a82a2_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectKeys_345218____0ebdf3d0d0"
    if not _by_value:
        local_t2p_l3002_91894a82a2_1 = local_t2p_l3002_91894a82a2_1._value if not local_t2p_l3002_91894a82a2_1._state else local_t2p_l3002_91894a82a2_1.get()
    global _linked_fn_t2p_rt_core_ts_objectKeys_345218____0ebdf3d0d0, unit_232313f05355, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_objectKeys_345218____0ebdf3d0d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_objectKeys_345218____0ebdf3d0d0 = True
    try:
        value_3 = local_t2p_l3002_91894a82a2_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_4, True)
        local_t2p_l3003_bab5fb34ad_5 = value_5
        value_7 = local_t2p_l3003_bab5fb34ad_5
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_enumerationKeys_344931____6340fe0e2c(state, value_7, True)
        local_t2p_l3004_fceeff3972_8 = value_8
        value_10 = _Vector([], 0)
        local_t2p_l3005_9c00d9758b_10 = _Cell(value_10)
        value_12 = local_t2p_l3005_9c00d9758b_10
        value_13 = value_12
        local_t2p_l3006_1fb9c51a75_13 = value_13
        local_t2p_l3007_ea8d16d77c_14 = 0.0
        while True:
            value_16 = local_t2p_l3007_ea8d16d77c_14
            value_17 = local_t2p_l3004_fceeff3972_8
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = len(value_18.cells)
            value_20 = int(value_19) & ((1 << 64) - 1)
            value_21 = float(value_20)
            value_22 = value_16 < value_21
            value_23 = value_22
            if not value_23:
                break
            try:
                value_24 = local_t2p_l3003_bab5fb34ad_5
                value_25 = local_t2p_l3004_fceeff3972_8
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l3007_ea8d16d77c_14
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
                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917(state, value_24, value_30, False, True)
                if value_31:
                    value_32 = local_t2p_l3006_1fb9c51a75_13
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = local_t2p_l3004_fceeff3972_8
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = local_t2p_l3007_ea8d16d77c_14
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
                    value_40 = value_39
                    value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                    value_42 = value_33.capacity
                    try:
                        value_33.cells.append(_Cell(value_41))
                        value_43 = len(value_33.cells)
                        value_33.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
                        if value_33.capacity != value_42:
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
                value_44 = local_t2p_l3007_ea8d16d77c_14
                value_45 = value_44 + 1.0
                local_t2p_l3007_ea8d16d77c_14 = value_45
            except _Continue:
                continue
            except _Break:
                break
        value_46 = local_t2p_l3006_1fb9c51a75_13
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_46, True)
        return value_47
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectSeal_350967____7d50a7226b = False
def fn_t2p_rt_core_ts_objectSeal_350967____7d50a7226b(state, local_t2p_l3047_403430198e_0, local_t2p_l3048_68c336cbfb_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectSeal_350967____7d50a7226b"
    if not _by_value:
        local_t2p_l3048_68c336cbfb_1 = local_t2p_l3048_68c336cbfb_1._value if not local_t2p_l3048_68c336cbfb_1._state else local_t2p_l3048_68c336cbfb_1.get()
    global _linked_fn_t2p_rt_core_ts_objectSeal_350967____7d50a7226b, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_objectSeal_350967____7d50a7226b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_objectSeal_350967____7d50a7226b = True
    try:
        value_3 = local_t2p_l3048_68c336cbfb_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_setObjectIntegrity_346678_66b5612a00(state, value_4, False, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_boxedPrimitive_363202____c8644fe4b1 = False
def fn_t2p_rt_core_ts_boxedPrimitive_363202____c8644fe4b1(state, local_t2p_l3183_acf21de5dd_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_boxedPrimitive_363202____c8644fe4b1"
    if not _by_value:
        local_t2p_l3183_acf21de5dd_0 = local_t2p_l3183_acf21de5dd_0._value if not local_t2p_l3183_acf21de5dd_0._state else local_t2p_l3183_acf21de5dd_0.get()
    global _linked_fn_t2p_rt_core_ts_boxedPrimitive_363202____c8644fe4b1, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_boxedPrimitive_363202____c8644fe4b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_boxedPrimitive_363202____c8644fe4b1 = True
    try:
        value_2 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558
        value_2 = value_2._value if not value_2._state else value_2.get()
        value_3 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_2, True)
        local_t2p_l3184_c8889b45c8_3 = _Cell(value_3)
        value_5 = local_t2p_l3183_acf21de5dd_0
        value_6 = value_5.tag
        value_7 = value_6 == 3
        if value_7:
            value_8 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288
            value_8 = value_8._value if not value_8._state else value_8.get()
            value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_8, True)
            local_t2p_l3184_c8889b45c8_3._value = value_9
            local_t2p_l3184_c8889b45c8_3._state = 0
        else:
            pass
        value_10 = local_t2p_l3183_acf21de5dd_0
        value_11 = value_10.tag
        value_12 = value_11 == 2
        if value_12:
            value_13 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b
            value_13 = value_13._value if not value_13._state else value_13.get()
            value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_13, True)
            local_t2p_l3184_c8889b45c8_3._value = value_14
            local_t2p_l3184_c8889b45c8_3._state = 0
        else:
            pass
        value_15 = local_t2p_l3183_acf21de5dd_0
        value_16 = value_15.tag
        value_17 = value_16 == 8
        if value_17:
            value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565(state)
            value_19 = state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71
            value_19 = value_19._value if not value_19._state else value_19.get()
            value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_19, True)
            local_t2p_l3184_c8889b45c8_3._value = value_20
            local_t2p_l3184_c8889b45c8_3._state = 0
        else:
            pass
        value_21 = local_t2p_l3184_c8889b45c8_3._value if not local_t2p_l3184_c8889b45c8_3._state else local_t2p_l3184_c8889b45c8_3.get()
        value_22 = local_t2p_l3183_acf21de5dd_0
        value_23 = _Cell(value_22)
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(21, [value_23])
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_21, value_24, True)
        value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_25, True)
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95 = False
def fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, local_t2p_l3226_5037ae6c20_0, local_t2p_l3227_038c017f9f_1, local_t2p_l3228_178f1589fd_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95"
    if not _by_value:
        local_t2p_l3226_5037ae6c20_0 = local_t2p_l3226_5037ae6c20_0._value if not local_t2p_l3226_5037ae6c20_0._state else local_t2p_l3226_5037ae6c20_0.get()
        local_t2p_l3227_038c017f9f_1 = local_t2p_l3227_038c017f9f_1._value if not local_t2p_l3227_038c017f9f_1._state else local_t2p_l3227_038c017f9f_1.get()
        local_t2p_l3228_178f1589fd_2 = local_t2p_l3228_178f1589fd_2._value if not local_t2p_l3228_178f1589fd_2._state else local_t2p_l3228_178f1589fd_2.get()
    global _linked_fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_978244ecfe9e, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95 = True
    try:
        value_4 = local_t2p_l3226_5037ae6c20_0
        value_5 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_4, "number", True)
        local_t2p_l3229_37f4c55120_5 = value_5
        value_7 = local_t2p_l3227_038c017f9f_1
        value_8 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_7, "number", True)
        local_t2p_l3230_face99d4a9_8 = value_8
        local_t2p_l3231_c7aa039632_9 = _Cell(None, False)
        local_t2p_l3232_9ee610461c_10 = _Cell(None, False)
        value_12 = local_t2p_l3229_37f4c55120_5
        value_13 = value_12.tag
        value_14 = value_13 == 4
        value_15 = value_14
        if value_14:
            value_16 = local_t2p_l3230_face99d4a9_8
            value_17 = value_16.tag
            value_18 = value_17 == 4
            value_15 = value_18
        if value_15:
            value_19 = local_t2p_l3229_37f4c55120_5
            if value_19.tag != 4:
                raise PortableFault(1, None)
            value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
            value_21 = local_t2p_l3230_face99d4a9_8
            if value_21.tag != 4:
                raise PortableFault(1, None)
            value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
            value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStringCompare_399530____75d37602c8(state, value_20, value_22, True)
            local_t2p_l3231_c7aa039632_9._value = value_23
            local_t2p_l3231_c7aa039632_9._state = 0
            local_t2p_l3232_9ee610461c_10._value = 0.0
            local_t2p_l3232_9ee610461c_10._state = 0
        else:
            value_24 = local_t2p_l3229_37f4c55120_5
            value_25 = value_24.tag
            value_26 = value_25 == 5
            value_27 = value_26
            if not value_26:
                value_28 = local_t2p_l3229_37f4c55120_5
                value_29 = value_28.tag
                value_30 = value_29 == 4
                value_27 = value_30
            value_31 = value_27
            if value_27:
                value_32 = local_t2p_l3230_face99d4a9_8
                value_33 = value_32.tag
                value_34 = value_33 == 5
                value_35 = value_34
                if not value_34:
                    value_36 = local_t2p_l3230_face99d4a9_8
                    value_37 = value_36.tag
                    value_38 = value_37 == 4
                    value_35 = value_38
                value_31 = value_35
            if value_31:
                value_39 = local_t2p_l3229_37f4c55120_5
                value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_39, True)
                value_41 = local_t2p_l3230_face99d4a9_8
                value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_41, True)
                value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_compareUnits_399684____af8c4a3060(state, value_40, value_42, True)
                local_t2p_l3231_c7aa039632_9._value = value_43
                local_t2p_l3231_c7aa039632_9._state = 0
                local_t2p_l3232_9ee610461c_10._value = 0.0
                local_t2p_l3232_9ee610461c_10._state = 0
            else:
                value_44 = local_t2p_l3229_37f4c55120_5
                value_45 = value_44.tag
                value_46 = value_45 == 8
                value_47 = value_46
                if not value_46:
                    value_48 = local_t2p_l3230_face99d4a9_8
                    value_49 = value_48.tag
                    value_50 = value_49 == 8
                    value_47 = value_50
                if value_47:
                    value_51 = local_t2p_l3229_37f4c55120_5
                    value_52 = local_t2p_l3230_face99d4a9_8
                    value_53 = unit_232313f05355.fn_t2p_rt_core_ts_bigintCompareValues_14377_4e266209cf(state, value_51, value_52, True)
                    local_t2p_l3231_c7aa039632_9._value = value_53
                    local_t2p_l3231_c7aa039632_9._state = 0
                    local_t2p_l3232_9ee610461c_10._value = 0.0
                    local_t2p_l3232_9ee610461c_10._state = 0
                else:
                    value_54 = local_t2p_l3229_37f4c55120_5
                    value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_54, True)
                    local_t2p_l3231_c7aa039632_9._value = value_55
                    local_t2p_l3231_c7aa039632_9._state = 0
                    value_56 = local_t2p_l3230_face99d4a9_8
                    value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_56, True)
                    local_t2p_l3232_9ee610461c_10._value = value_57
                    local_t2p_l3232_9ee610461c_10._state = 0
        value_58 = local_t2p_l3228_178f1589fd_2
        value_59 = value_58 == "Lt"
        if value_59:
            value_60 = local_t2p_l3231_c7aa039632_9._value if not local_t2p_l3231_c7aa039632_9._state else local_t2p_l3231_c7aa039632_9.get()
            value_61 = local_t2p_l3232_9ee610461c_10._value if not local_t2p_l3232_9ee610461c_10._state else local_t2p_l3232_9ee610461c_10.get()
            value_62 = value_60 < value_61
            return value_62
        else:
            pass
        value_63 = local_t2p_l3228_178f1589fd_2
        value_64 = value_63 == "Le"
        if value_64:
            value_65 = local_t2p_l3231_c7aa039632_9._value if not local_t2p_l3231_c7aa039632_9._state else local_t2p_l3231_c7aa039632_9.get()
            value_66 = local_t2p_l3232_9ee610461c_10._value if not local_t2p_l3232_9ee610461c_10._state else local_t2p_l3232_9ee610461c_10.get()
            value_67 = value_65 <= value_66
            return value_67
        else:
            pass
        value_68 = local_t2p_l3228_178f1589fd_2
        value_69 = value_68 == "Gt"
        if value_69:
            value_70 = local_t2p_l3231_c7aa039632_9._value if not local_t2p_l3231_c7aa039632_9._state else local_t2p_l3231_c7aa039632_9.get()
            value_71 = local_t2p_l3232_9ee610461c_10._value if not local_t2p_l3232_9ee610461c_10._state else local_t2p_l3232_9ee610461c_10.get()
            value_72 = value_70 > value_71
            return value_72
        else:
            pass
        value_73 = local_t2p_l3228_178f1589fd_2
        value_74 = value_73 == "Ge"
        if value_74:
            value_75 = local_t2p_l3231_c7aa039632_9._value if not local_t2p_l3231_c7aa039632_9._state else local_t2p_l3231_c7aa039632_9.get()
            value_76 = local_t2p_l3232_9ee610461c_10._value if not local_t2p_l3232_9ee610461c_10._state else local_t2p_l3232_9ee610461c_10.get()
            value_77 = value_75 >= value_76
            return value_77
        else:
            pass
        value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: unknown source relational operation", True)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_digitValue_374058____f96b320a8e(state, local_t2p_l3252_199b5cb9bc_0, local_t2p_l3253_937408518c_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_digitValue_374058____f96b320a8e"
    if not _by_value:
        local_t2p_l3252_199b5cb9bc_0 = local_t2p_l3252_199b5cb9bc_0._value if not local_t2p_l3252_199b5cb9bc_0._state else local_t2p_l3252_199b5cb9bc_0.get()
        local_t2p_l3253_937408518c_1 = local_t2p_l3253_937408518c_1._value if not local_t2p_l3253_937408518c_1._state else local_t2p_l3253_937408518c_1.get()
    try:
        value_3 = -(1.0)
        local_t2p_l3254_959eb5e5ea_3 = value_3
        value_5 = local_t2p_l3252_199b5cb9bc_0
        value_6 = value_5 >= 48.0
        value_7 = value_6
        if value_6:
            value_8 = local_t2p_l3252_199b5cb9bc_0
            value_9 = value_8 <= 57.0
            value_7 = value_9
        if value_7:
            value_10 = local_t2p_l3252_199b5cb9bc_0
            value_11 = value_10 - 48.0
            local_t2p_l3254_959eb5e5ea_3 = value_11
        else:
            value_12 = local_t2p_l3252_199b5cb9bc_0
            value_13 = value_12 >= 97.0
            value_14 = value_13
            if value_13:
                value_15 = local_t2p_l3252_199b5cb9bc_0
                value_16 = value_15 <= 122.0
                value_14 = value_16
            if value_14:
                value_17 = local_t2p_l3252_199b5cb9bc_0
                value_18 = value_17 - 97.0
                value_19 = value_18 + 10.0
                local_t2p_l3254_959eb5e5ea_3 = value_19
            else:
                value_20 = local_t2p_l3252_199b5cb9bc_0
                value_21 = value_20 >= 65.0
                value_22 = value_21
                if value_21:
                    value_23 = local_t2p_l3252_199b5cb9bc_0
                    value_24 = value_23 <= 90.0
                    value_22 = value_24
                if value_22:
                    value_25 = local_t2p_l3252_199b5cb9bc_0
                    value_26 = value_25 - 65.0
                    value_27 = value_26 + 10.0
                    local_t2p_l3254_959eb5e5ea_3 = value_27
                else:
                    pass
        value_28 = local_t2p_l3254_959eb5e5ea_3
        value_29 = value_28 >= 0.0
        value_30 = value_29
        if value_29:
            value_31 = local_t2p_l3254_959eb5e5ea_3
            value_32 = local_t2p_l3253_937408518c_1
            value_33 = value_31 < value_32
            value_30 = value_33
        if value_30:
            value_35 = local_t2p_l3254_959eb5e5ea_3
            value_34 = value_35
        else:
            value_36 = -(1.0)
            value_34 = value_36
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mathTrunc_379530____1c9e89dd7a = False
def fn_t2p_rt_core_ts_mathTrunc_379530____1c9e89dd7a(state, local_t2p_l3312_45632b74b8_0, local_t2p_l3313_2444d29389_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mathTrunc_379530____1c9e89dd7a"
    if not _by_value:
        local_t2p_l3313_2444d29389_1 = local_t2p_l3313_2444d29389_1._value if not local_t2p_l3313_2444d29389_1._state else local_t2p_l3313_2444d29389_1.get()
    global _linked_fn_t2p_rt_core_ts_mathTrunc_379530____1c9e89dd7a, unit_4d89f1d7a209, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathTrunc_379530____1c9e89dd7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathTrunc_379530____1c9e89dd7a = True
    try:
        value_3 = local_t2p_l3313_2444d29389_1
        value_4 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberArg_379037____9d289b7155(state, value_3, 0.0, True)
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_truncNumber_378413____cd6a594bf0(state, value_4, True)
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_6,))
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mathAbs_379663____100ddf2974 = False
def fn_t2p_rt_core_ts_mathAbs_379663____100ddf2974(state, local_t2p_l3314_2cf82e7b8c_0, local_t2p_l3315_861362f56d_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mathAbs_379663____100ddf2974"
    if not _by_value:
        local_t2p_l3315_861362f56d_1 = local_t2p_l3315_861362f56d_1._value if not local_t2p_l3315_861362f56d_1._state else local_t2p_l3315_861362f56d_1.get()
    global _linked_fn_t2p_rt_core_ts_mathAbs_379663____100ddf2974, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathAbs_379663____100ddf2974:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathAbs_379663____100ddf2974 = True
    try:
        value_3 = local_t2p_l3315_861362f56d_1
        value_4 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberArg_379037____9d289b7155(state, value_3, 0.0, True)
        local_t2p_l3316_a145409be9_4 = value_4
        value_6 = local_t2p_l3316_a145409be9_4
        value_7 = value_6 < 0.0
        if value_7:
            value_8 = local_t2p_l3316_a145409be9_4
            value_9 = -(value_8)
            value_10 = value_9
            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_10,))
            return value_11
        else:
            pass
        value_12 = local_t2p_l3316_a145409be9_4
        value_13 = value_12 == 0.0
        if value_13:
            value_14 = 0.0
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
            return value_15
        else:
            pass
        value_16 = local_t2p_l3316_a145409be9_4
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_17,))
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mathMin_381526____ed6965be50 = False
def fn_t2p_rt_core_ts_mathMin_381526____ed6965be50(state, local_t2p_l3336_39d487ea1c_0, local_t2p_l3337_33c6651242_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mathMin_381526____ed6965be50"
    if not _by_value:
        local_t2p_l3337_33c6651242_1 = local_t2p_l3337_33c6651242_1._value if not local_t2p_l3337_33c6651242_1._state else local_t2p_l3337_33c6651242_1.get()
    global _linked_fn_t2p_rt_core_ts_mathMin_381526____ed6965be50, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mathMin_381526____ed6965be50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mathMin_381526____ed6965be50 = True
    try:
        if 0.0 == 0.0:
            value_3 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
        else:
            value_3 = 1.0 / 0.0
        local_t2p_l3338_42aff3d467_3 = value_3
        local_t2p_l3339_92be4676c5_4 = False
        local_t2p_l3340_d54da8f489_5 = 0.0
        while True:
            value_7 = local_t2p_l3340_d54da8f489_5
            value_8 = local_t2p_l3337_33c6651242_1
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
                value_15 = local_t2p_l3337_33c6651242_1
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = local_t2p_l3340_d54da8f489_5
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
                value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_20, True)
                local_t2p_l3341_d35751435c_21 = value_21
                value_23 = local_t2p_l3341_d35751435c_21
                value_24 = local_t2p_l3341_d35751435c_21
                value_25 = value_23 != value_24
                if value_25:
                    local_t2p_l3339_92be4676c5_4 = True
                else:
                    pass
                value_26 = local_t2p_l3341_d35751435c_21
                value_27 = local_t2p_l3338_42aff3d467_3
                value_28 = value_26 < value_27
                value_29 = value_28
                if not value_28:
                    value_30 = local_t2p_l3341_d35751435c_21
                    value_31 = value_30 == 0.0
                    value_32 = value_31
                    if value_31:
                        value_33 = local_t2p_l3338_42aff3d467_3
                        value_34 = value_33 == 0.0
                        value_32 = value_34
                    value_35 = value_32
                    if value_32:
                        value_36 = local_t2p_l3341_d35751435c_21
                        if value_36 == 0.0:
                            value_37 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_36))
                        else:
                            value_37 = 1.0 / value_36
                        value_38 = value_37 < 0.0
                        value_35 = value_38
                    value_29 = value_35
                if value_29:
                    value_39 = local_t2p_l3341_d35751435c_21
                    local_t2p_l3338_42aff3d467_3 = value_39
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_40 = local_t2p_l3340_d54da8f489_5
                value_41 = value_40 + 1.0
                local_t2p_l3340_d54da8f489_5 = value_41
            except _Continue:
                continue
            except _Break:
                break
        value_42 = local_t2p_l3339_92be4676c5_4
        if value_42:
            if 0.0 == 0.0:
                value_44 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_44 = 0.0 / 0.0
            value_43 = value_44
        else:
            value_45 = local_t2p_l3338_42aff3d467_3
            value_43 = value_45
        value_46 = value_43
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_46,))
        return value_47
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_numberValueOf_389577____24b61a69d1 = False
def fn_t2p_rt_core_ts_numberValueOf_389577____24b61a69d1(state, local_t2p_l3425_330ce8f53c_0, local_t2p_l3426_51c0f60b32_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_numberValueOf_389577____24b61a69d1"
    if not _by_value:
        local_t2p_l3425_330ce8f53c_0 = local_t2p_l3425_330ce8f53c_0._value if not local_t2p_l3425_330ce8f53c_0._state else local_t2p_l3425_330ce8f53c_0.get()
    global _linked_fn_t2p_rt_core_ts_numberValueOf_389577____24b61a69d1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_numberValueOf_389577____24b61a69d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_numberValueOf_389577____24b61a69d1 = True
    try:
        value_3 = local_t2p_l3425_330ce8f53c_0
        value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3(state, value_3, "valueOf", True)
        value_5 = value_4
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_5,))
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsInstallRealmExit_405738_5f5f7c9b7a = False
def fn_t2p_rt_core_ts_jsInstallRealmExit_405738_5f5f7c9b7a(state, local_t2p_l3551_4f9f5f909a_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallRealmExit_405738_5f5f7c9b7a"
    if not _by_value:
        local_t2p_l3551_4f9f5f909a_0 = local_t2p_l3551_4f9f5f909a_0._value if not local_t2p_l3551_4f9f5f909a_0._state else local_t2p_l3551_4f9f5f909a_0.get()
    global _linked_fn_t2p_rt_core_ts_jsInstallRealmExit_405738_5f5f7c9b7a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallRealmExit_405738_5f5f7c9b7a:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallRealmExit_405738_5f5f7c9b7a = True
    try:
        value_2 = local_t2p_l3551_4f9f5f909a_0
        state.global_t2p_rt_core_ts_realmExit_404749____fc236f4270.value = value_2
        state.global_t2p_rt_core_ts_realmExitInstalled_404786_c7b32c367b.value = True
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408467____0a86c5e0bb = False
def fn_t2p_rt_core_ts_t2p_top_408467____0a86c5e0bb(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408467____0a86c5e0bb"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408467____0a86c5e0bb, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408467____0a86c5e0bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_408467____0a86c5e0bb = True
    try:
        value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsBooleanGlobal_136293____016c8ccad6(state)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_functionConstructorCache__aefdf0cac2 = False
def fn_t2p_rt_core_ts_functionConstructorCache__aefdf0cac2(state):
    "Generated function: fn_t2p_rt_core_ts_functionConstructorCache__aefdf0cac2"
    global _linked_fn_t2p_rt_core_ts_functionConstructorCache__aefdf0cac2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_functionConstructorCache__aefdf0cac2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_functionConstructorCache__aefdf0cac2 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_enumerationNumberPrototyp_b6cf208e8f = False
def fn_t2p_rt_core_ts_enumerationNumberPrototyp_b6cf208e8f(state):
    "Generated function: fn_t2p_rt_core_ts_enumerationNumberPrototyp_b6cf208e8f"
    global _linked_fn_t2p_rt_core_ts_enumerationNumberPrototyp_b6cf208e8f, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_enumerationNumberPrototyp_b6cf208e8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_enumerationNumberPrototyp_b6cf208e8f = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
        value_4 = 0.0
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_4,))
        value_6 = _Cell(value_5)
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(21, [value_6])
        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_moduleFunctionNames_71291_aa1cf32310(state):
    "Generated function: fn_t2p_rt_core_ts_moduleFunctionNames_71291_aa1cf32310"
    try:
        value_1 = fn_t2p_rt_core_ts_jsNameIndexNew_19840____4b8961aedf(state, 1024.0, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_lowercaseRows_189352___in_8b604b5715(state):
    "Generated function: fn_t2p_rt_core_ts_lowercaseRows_189352___in_8b604b5715"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l20_414de710bd_1 = _Cell(value_1)
        value_3 = local_t2p_l20_414de710bd_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyGlobalCache_264680___740a319ae9 = False
def fn_t2p_rt_core_ts_proxyGlobalCache_264680___740a319ae9(state):
    "Generated function: fn_t2p_rt_core_ts_proxyGlobalCache_264680___740a319ae9"
    global _linked_fn_t2p_rt_core_ts_proxyGlobalCache_264680___740a319ae9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_proxyGlobalCache_264680___740a319ae9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_proxyGlobalCache_264680___740a319ae9 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_t2p_top_272379_done___ini_5c57a17a63 = False
def fn_t2p_rt_core_ts_t2p_top_272379_done___ini_5c57a17a63(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272379_done___ini_5c57a17a63"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272379_done___ini_5c57a17a63, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272379_done___ini_5c57a17a63:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_272379_done___ini_5c57a17a63 = True
    try:
        value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_272379____c92979317c(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273523_done___ini_56060b2338 = False
def fn_t2p_rt_core_ts_t2p_top_273523_done___ini_56060b2338(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273523_done___ini_56060b2338"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273523_done___ini_56060b2338, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273523_done___ini_56060b2338:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_273523_done___ini_56060b2338 = True
    try:
        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_273523____3db4fd1202(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273711_done___ini_33e245655d = False
def fn_t2p_rt_core_ts_t2p_top_273711_done___ini_33e245655d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273711_done___ini_33e245655d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273711_done___ini_33e245655d, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273711_done___ini_33e245655d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_273711_done___ini_33e245655d = True
    try:
        value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_273711____97eebbc5fa(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_276494_done___ini_39e402ec49 = False
def fn_t2p_rt_core_ts_t2p_top_276494_done___ini_39e402ec49(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276494_done___ini_39e402ec49"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276494_done___ini_39e402ec49, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276494_done___ini_39e402ec49:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_276494_done___ini_39e402ec49 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_276494____e6bb61227c(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayIteratorPrototype_27_1c35b7ab0f = False
def fn_t2p_rt_core_ts_arrayIteratorPrototype_27_1c35b7ab0f(state):
    "Generated function: fn_t2p_rt_core_ts_arrayIteratorPrototype_27_1c35b7ab0f"
    global _linked_fn_t2p_rt_core_ts_arrayIteratorPrototype_27_1c35b7ab0f, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_arrayIteratorPrototype_27_1c35b7ab0f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_arrayIteratorPrototype_27_1c35b7ab0f = True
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

def fn_t2p_rt_core_ts_realmJobsRunning_404619___3d6f8de2d3(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_realmJobsRunning_404619___3d6f8de2d3"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result
