# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_private_fields_ts_Field_459____3ddcced144(_RecordFields):
    "Source record: t2p_u7432705f72745f707269766174655f6669656c64735f7473_s4669656c645f343539"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(0)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(1)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(2)

class Type_t2p_rt_private_fields_ts_Fields_528____07a41f2a4c(_RecordFields):
    "Source record: t2p_u7432705f72745f707269766174655f6669656c64735f7473_s4669656c64735f353238"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_entries_87d05cd088(self):
        return self._cell(0)

class Type_t2p_rt_private_fields_ts_ClassFieldKey_3_667976ac89(_RecordFields):
    "Source record: t2p_u7432705f72745f707269766174655f6669656c64735f7473_s436c6173734669656c644b65795f33333633"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_slot_6558838331(self):
        return self._cell(0)

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(1)

def fn_t2p_rt_private_fields_ts_indexOfField_10_1da46475fa(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, local_t2p_l4_683efe3e44_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_private_fields_ts_indexOfField_10_1da46475fa"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
        local_t2p_l4_683efe3e44_2 = local_t2p_l4_683efe3e44_2._value if not local_t2p_l4_683efe3e44_2._state else local_t2p_l4_683efe3e44_2.get()
    try:
        local_t2p_l5_b0cb50bf84_3 = 0.0
        while True:
            value_5 = local_t2p_l5_b0cb50bf84_3
            value_6 = local_t2p_l2_2f5406a576_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = len(value_9.cells)
            value_11 = int(value_10) & ((1 << 64) - 1)
            value_12 = float(value_11)
            value_13 = value_5 < value_12
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l2_2f5406a576_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l5_b0cb50bf84_3
                value_20 = value_19
                if math.isnan(value_20):
                    value_20 = 0
                elif math.isinf(value_20):
                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                else:
                    value_20 = int(value_20)
                value_21 = int(value_20) & ((1 << 64) - 1)
                if value_21 < 0 or value_21 >= len(value_18.cells):
                    raise PortableFault(1, None)
                value_22 = value_18.cells[value_21]
                value_22 = value_22._value if not value_22._state else value_22.get()
                local_t2p_l6_67104717c4_22 = value_22
                value_24 = local_t2p_l6_67104717c4_22
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                value_27 = local_t2p_l3_4724bf89c3_1
                value_28 = _reference_identity(value_26) == _reference_identity(value_27)
                value_29 = value_28
                if value_28:
                    value_30 = local_t2p_l6_67104717c4_22
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                    value_33 = local_t2p_l4_683efe3e44_2
                    value_34 = value_32 == value_33
                    value_29 = value_34
                if value_29:
                    value_35 = local_t2p_l5_b0cb50bf84_3
                    return value_35
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_36 = local_t2p_l5_b0cb50bf84_3
                value_37 = value_36 + 1.0
                local_t2p_l5_b0cb50bf84_3 = value_37
            except _Continue:
                continue
            except _Break:
                break
        value_38 = -(1.0)
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldA_3dc5db1966 = False
def fn_t2p_rt_private_fields_ts_jsPrivateFieldA_3dc5db1966(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2, local_t2p_l10_bfb1783f2d_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_private_fields_ts_jsPrivateFieldA_3dc5db1966"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
        local_t2p_l9_48b1474cb7_2 = local_t2p_l9_48b1474cb7_2._value if not local_t2p_l9_48b1474cb7_2._state else local_t2p_l9_48b1474cb7_2.get()
        local_t2p_l10_bfb1783f2d_3 = local_t2p_l10_bfb1783f2d_3._value if not local_t2p_l10_bfb1783f2d_3._state else local_t2p_l10_bfb1783f2d_3.get()
    global _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldA_3dc5db1966, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldA_3dc5db1966:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldA_3dc5db1966 = True
    try:
        value_5 = local_t2p_l7_cf2c831fd4_0
        value_6 = value_5.tag
        value_7 = value_6 != 7
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: private field initialization requires an object", True)
            return None
        else:
            pass
        value_9 = state.global_t2p_rt_private_fields_ts_receivers_911___00480a5707
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = local_t2p_l7_cf2c831fd4_0
        if value_10.tag != 7:
            raise PortableFault(1, None)
        value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
        value_12 = state.global_t2p_rt_private_fields_ts_missing_976____6a1f9d88e3
        value_12 = value_12._value if not value_12._state else value_12.get()
        if not isinstance(value_9, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_9.check(state._heap, value_11, 1, "t2p: invalid weak-table handle")
        value_13 = value_9.entries.get(id(value_11))
        if value_13 is None:
            value_14 = value_12
        else:
            value_14 = value_13[1]
        value_15 = value_14
        local_t2p_l11_3de17e38ad_15 = _Cell(value_15)
        value_17 = local_t2p_l11_3de17e38ad_15._value if not local_t2p_l11_3de17e38ad_15._state else local_t2p_l11_3de17e38ad_15.get()
        value_18 = state.global_t2p_rt_private_fields_ts_missing_976____6a1f9d88e3
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = _reference_identity(value_17) == _reference_identity(value_18)
        if value_19:
            value_20 = _Vector([], 0)
            local_t2p_l12_ce5cecb714_20 = _Cell(value_20)
            value_22 = local_t2p_l12_ce5cecb714_20
            value_23 = value_22
            value_24 = Type_t2p_rt_private_fields_ts_Fields_528____07a41f2a4c(value_23)
            local_t2p_l13_7c5e0b83ce_24 = _Cell(value_24)
            value_26 = local_t2p_l13_7c5e0b83ce_24
            value_27 = value_26
            local_t2p_l11_3de17e38ad_15._value = value_27
            local_t2p_l11_3de17e38ad_15._state = 0
            value_28 = state.global_t2p_rt_private_fields_ts_receivers_911___00480a5707
            value_28 = value_28._value if not value_28._state else value_28.get()
            value_29 = local_t2p_l7_cf2c831fd4_0
            if value_29.tag != 7:
                raise PortableFault(1, None)
            value_30 = (value_29._payload[0] if type(value_29._payload) is tuple else value_29._payload[0].get())
            value_31 = local_t2p_l11_3de17e38ad_15._value if not local_t2p_l11_3de17e38ad_15._state else local_t2p_l11_3de17e38ad_15.get()
            if not isinstance(value_28, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_28.check(state._heap, value_30, 1, "t2p: invalid weak-table handle")
            value_28.set_entry(value_30, value_31)
        else:
            pass
        value_32 = local_t2p_l11_3de17e38ad_15._value if not local_t2p_l11_3de17e38ad_15._state else local_t2p_l11_3de17e38ad_15.get()
        value_33 = local_t2p_l8_73d7c64049_1
        value_34 = local_t2p_l9_48b1474cb7_2
        value_35 = fn_t2p_rt_private_fields_ts_indexOfField_10_1da46475fa(state, value_32, value_33, value_34, True)
        value_36 = value_35 >= 0.0
        if value_36:
            value_37 = local_t2p_l9_48b1474cb7_2
            value_38 = "Cannot initialize " + value_37
            value_39 = value_38 + " twice on the same object"
            value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_39, True)
            return None
        else:
            pass
        value_41 = local_t2p_l11_3de17e38ad_15._value if not local_t2p_l11_3de17e38ad_15._state else local_t2p_l11_3de17e38ad_15.get()
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = local_t2p_l8_73d7c64049_1
        value_46 = local_t2p_l9_48b1474cb7_2
        value_47 = local_t2p_l10_bfb1783f2d_3
        value_48 = Type_t2p_rt_private_fields_ts_Field_459____3ddcced144(value_45, value_46, value_47)
        local_t2p_l14_1e0578a88a_48 = _Cell(value_48)
        value_50 = local_t2p_l14_1e0578a88a_48
        value_51 = value_50
        value_52 = value_44.capacity
        try:
            value_44.cells.append(_Cell(value_51))
            value_53 = len(value_44.cells)
            value_44.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
            if value_44.capacity != value_52:
                value_44.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldH_b73210536a = False
def fn_t2p_rt_private_fields_ts_jsPrivateFieldH_b73210536a(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_private_fields_ts_jsPrivateFieldH_b73210536a"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
        local_t2p_l17_abcbcd630c_2 = local_t2p_l17_abcbcd630c_2._value if not local_t2p_l17_abcbcd630c_2._state else local_t2p_l17_abcbcd630c_2.get()
    global _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldH_b73210536a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldH_b73210536a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldH_b73210536a = True
    try:
        value_4 = local_t2p_l15_c11a0aeb31_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            value_7 = local_t2p_l15_c11a0aeb31_0
            value_8 = local_t2p_l17_abcbcd630c_2
            value_9 = value_8
            value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
            value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_7, value_10, True)
            return value_11
        else:
            pass
        value_12 = state.global_t2p_rt_private_fields_ts_receivers_911___00480a5707
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = local_t2p_l15_c11a0aeb31_0
        if value_13.tag != 7:
            raise PortableFault(1, None)
        value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
        value_15 = state.global_t2p_rt_private_fields_ts_missing_976____6a1f9d88e3
        value_15 = value_15._value if not value_15._state else value_15.get()
        if not isinstance(value_12, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
        value_16 = value_12.entries.get(id(value_14))
        if value_16 is None:
            value_17 = value_15
        else:
            value_17 = value_16[1]
        value_18 = value_17
        value_19 = local_t2p_l16_0ee134e0ea_1
        value_20 = local_t2p_l17_abcbcd630c_2
        value_21 = fn_t2p_rt_private_fields_ts_indexOfField_10_1da46475fa(state, value_18, value_19, value_20, True)
        value_22 = value_21 >= 0.0
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldG_f74b7f2b8c = False
def fn_t2p_rt_private_fields_ts_jsPrivateFieldG_f74b7f2b8c(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2, _by_value=False):
    "Generated function: fn_t2p_rt_private_fields_ts_jsPrivateFieldG_f74b7f2b8c"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_0 = local_t2p_l18_8601e4b9fd_0._value if not local_t2p_l18_8601e4b9fd_0._state else local_t2p_l18_8601e4b9fd_0.get()
        local_t2p_l19_4c1a73dcb3_1 = local_t2p_l19_4c1a73dcb3_1._value if not local_t2p_l19_4c1a73dcb3_1._state else local_t2p_l19_4c1a73dcb3_1.get()
        local_t2p_l20_414de710bd_2 = local_t2p_l20_414de710bd_2._value if not local_t2p_l20_414de710bd_2._state else local_t2p_l20_414de710bd_2.get()
    global _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldG_f74b7f2b8c, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldG_f74b7f2b8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldG_f74b7f2b8c = True
    try:
        value_4 = local_t2p_l18_8601e4b9fd_0
        value_5 = value_4.tag
        value_6 = value_5 == 7
        if value_6:
            value_7 = state.global_t2p_rt_private_fields_ts_receivers_911___00480a5707
            value_7 = value_7._value if not value_7._state else value_7.get()
            value_8 = local_t2p_l18_8601e4b9fd_0
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            value_10 = state.global_t2p_rt_private_fields_ts_missing_976____6a1f9d88e3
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
            local_t2p_l21_5df930dc86_13 = value_13
            value_15 = local_t2p_l21_5df930dc86_13
            value_16 = local_t2p_l19_4c1a73dcb3_1
            value_17 = local_t2p_l20_414de710bd_2
            value_18 = fn_t2p_rt_private_fields_ts_indexOfField_10_1da46475fa(state, value_15, value_16, value_17, True)
            local_t2p_l22_ac72df1520_18 = value_18
            value_20 = local_t2p_l22_ac72df1520_18
            value_21 = value_20 >= 0.0
            if value_21:
                value_22 = local_t2p_l21_5df930dc86_13
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l22_ac72df1520_18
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
                value_31 = (value_30._fields[2].get() if value_30._addressed & (1 << 2) else value_30._fields[2])
                return value_31
            else:
                pass
        else:
            pass
        value_32 = local_t2p_l18_8601e4b9fd_0
        value_33 = value_32.tag
        value_34 = value_33 == 1
        value_35 = value_34
        if not value_34:
            value_36 = local_t2p_l18_8601e4b9fd_0
            value_37 = value_36.tag
            value_38 = value_37 == 0
            value_35 = value_38
        if value_35:
            value_39 = local_t2p_l18_8601e4b9fd_0
            value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_39, True)
            value_41 = "Cannot read properties of " + value_40
            value_42 = value_41 + " (reading '"
            value_43 = local_t2p_l20_414de710bd_2
            value_44 = value_42 + value_43
            value_45 = value_44 + "')"
            value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_45, True)
            return value_46
        else:
            pass
        value_47 = local_t2p_l20_414de710bd_2
        value_48 = "Cannot read private member " + value_47
        value_49 = value_48 + " from an object whose class did not declare it"
        value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_49, True)
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59 = False
def fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
        local_t2p_l24_80c640f929_1 = local_t2p_l24_80c640f929_1._value if not local_t2p_l24_80c640f929_1._state else local_t2p_l24_80c640f929_1.get()
        local_t2p_l25_e68f9c066f_2 = local_t2p_l25_e68f9c066f_2._value if not local_t2p_l25_e68f9c066f_2._state else local_t2p_l25_e68f9c066f_2.get()
        local_t2p_l26_3953cfda15_3 = local_t2p_l26_3953cfda15_3._value if not local_t2p_l26_3953cfda15_3._state else local_t2p_l26_3953cfda15_3.get()
    global _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59 = True
    try:
        value_5 = local_t2p_l23_70c7383ef8_0
        value_6 = value_5.tag
        value_7 = value_6 == 7
        if value_7:
            value_8 = state.global_t2p_rt_private_fields_ts_receivers_911___00480a5707
            value_8 = value_8._value if not value_8._state else value_8.get()
            value_9 = local_t2p_l23_70c7383ef8_0
            if value_9.tag != 7:
                raise PortableFault(1, None)
            value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
            value_11 = state.global_t2p_rt_private_fields_ts_missing_976____6a1f9d88e3
            value_11 = value_11._value if not value_11._state else value_11.get()
            if not isinstance(value_8, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_8.check(state._heap, value_10, 1, "t2p: invalid weak-table handle")
            value_12 = value_8.entries.get(id(value_10))
            if value_12 is None:
                value_13 = value_11
            else:
                value_13 = value_12[1]
            value_14 = value_13
            local_t2p_l27_bbe1d21ecf_14 = value_14
            value_16 = local_t2p_l27_bbe1d21ecf_14
            value_17 = local_t2p_l24_80c640f929_1
            value_18 = local_t2p_l25_e68f9c066f_2
            value_19 = fn_t2p_rt_private_fields_ts_indexOfField_10_1da46475fa(state, value_16, value_17, value_18, True)
            local_t2p_l28_fa5f01525c_19 = value_19
            value_21 = local_t2p_l28_fa5f01525c_19
            value_22 = value_21 >= 0.0
            if value_22:
                value_23 = None
                try:
                    value_25 = local_t2p_l27_bbe1d21ecf_14
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25._value if not value_25._state else value_25.get()
                    value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = local_t2p_l28_fa5f01525c_19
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
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_24 = value_33
                except PortableFault as value_34:
                    value_23 = value_34
                    value_24 = None
                value_35 = local_t2p_l26_3953cfda15_3
                if value_23 is not None:
                    raise value_23
                value_24._cell(2).value = value_35
                return None
            else:
                pass
        else:
            pass
        value_36 = local_t2p_l23_70c7383ef8_0
        value_37 = value_36.tag
        value_38 = value_37 == 1
        value_39 = value_38
        if not value_38:
            value_40 = local_t2p_l23_70c7383ef8_0
            value_41 = value_40.tag
            value_42 = value_41 == 0
            value_39 = value_42
        if value_39:
            value_43 = local_t2p_l23_70c7383ef8_0
            value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_43, True)
            value_45 = "Cannot set properties of " + value_44
            value_46 = value_45 + " (setting '"
            value_47 = local_t2p_l25_e68f9c066f_2
            value_48 = value_46 + value_47
            value_49 = value_48 + "')"
            value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_49, True)
            return None
        else:
            pass
        value_51 = local_t2p_l25_e68f9c066f_2
        value_52 = "Cannot write private member " + value_51
        value_53 = value_52 + " to an object whose class did not declare it"
        value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_53, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_private_fields_ts_jsStoreClassCom_9ba50520ff = False
def fn_t2p_rt_private_fields_ts_jsStoreClassCom_9ba50520ff(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_private_fields_ts_jsStoreClassCom_9ba50520ff"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
        local_t2p_l30_f4b3324412_1 = local_t2p_l30_f4b3324412_1._value if not local_t2p_l30_f4b3324412_1._state else local_t2p_l30_f4b3324412_1.get()
        local_t2p_l31_c45a39a612_2 = local_t2p_l31_c45a39a612_2._value if not local_t2p_l31_c45a39a612_2._state else local_t2p_l31_c45a39a612_2.get()
    global _linked_fn_t2p_rt_private_fields_ts_jsStoreClassCom_9ba50520ff, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_private_fields_ts_jsStoreClassCom_9ba50520ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_private_fields_ts_jsStoreClassCom_9ba50520ff = True
    try:
        value_4 = local_t2p_l29_4c5d1997b2_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: computed class field key needs its class object", True)
            return None
        else:
            pass
        value_8 = _Vector([], 0)
        local_t2p_l32_adacdc6612_8 = _Cell(value_8)
        value_10 = local_t2p_l32_adacdc6612_8
        value_11 = value_10
        local_t2p_l33_2273933e52_11 = _Cell(value_11)
        value_13 = state.global_t2p_rt_private_fields_ts_classFieldKeys__c7cf157246
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = local_t2p_l29_4c5d1997b2_0
        if value_14.tag != 7:
            raise PortableFault(1, None)
        value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
        if not isinstance(value_13, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_13.check(state._heap, value_15, 1, "t2p: invalid weak-table handle")
        value_16 = id(value_15) in value_13.entries
        if value_16:
            value_17 = state.global_t2p_rt_private_fields_ts_classFieldKeys__c7cf157246
            value_17 = value_17._value if not value_17._state else value_17.get()
            value_18 = local_t2p_l29_4c5d1997b2_0
            if value_18.tag != 7:
                raise PortableFault(1, None)
            value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
            value_20 = local_t2p_l33_2273933e52_11._value if not local_t2p_l33_2273933e52_11._state else local_t2p_l33_2273933e52_11.get()
            if not isinstance(value_17, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_17.check(state._heap, value_19, 1, "t2p: invalid weak-table handle")
            value_21 = value_17.entries.get(id(value_19))
            if value_21 is None:
                value_22 = value_20
            else:
                value_22 = value_21[1]
            value_23 = value_22
            local_t2p_l33_2273933e52_11._value = value_23
            local_t2p_l33_2273933e52_11._state = 0
        else:
            value_24 = state.global_t2p_rt_private_fields_ts_classFieldKeys__c7cf157246
            value_24 = value_24._value if not value_24._state else value_24.get()
            value_25 = local_t2p_l29_4c5d1997b2_0
            if value_25.tag != 7:
                raise PortableFault(1, None)
            value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
            value_27 = local_t2p_l33_2273933e52_11._value if not local_t2p_l33_2273933e52_11._state else local_t2p_l33_2273933e52_11.get()
            if not isinstance(value_24, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_24.check(state._heap, value_26, 1, "t2p: invalid weak-table handle")
            value_24.set_entry(value_26, value_27)
        local_t2p_l34_ff37ecc8ca_27 = 0.0
        while True:
            value_29 = local_t2p_l34_ff37ecc8ca_27
            value_30 = local_t2p_l33_2273933e52_11._value if not local_t2p_l33_2273933e52_11._state else local_t2p_l33_2273933e52_11.get()
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = len(value_31.cells)
            value_33 = int(value_32) & ((1 << 64) - 1)
            value_34 = float(value_33)
            value_35 = value_29 < value_34
            value_36 = value_35
            if not value_36:
                break
            try:
                value_37 = local_t2p_l33_2273933e52_11._value if not local_t2p_l33_2273933e52_11._state else local_t2p_l33_2273933e52_11.get()
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = local_t2p_l34_ff37ecc8ca_27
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
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                value_45 = local_t2p_l30_f4b3324412_1
                value_46 = value_44 == value_45
                if value_46:
                    value_47 = None
                    try:
                        value_49 = local_t2p_l33_2273933e52_11._value if not local_t2p_l33_2273933e52_11._state else local_t2p_l33_2273933e52_11.get()
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49._value if not value_49._state else value_49.get()
                        value_51 = local_t2p_l34_ff37ecc8ca_27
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
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54._value if not value_54._state else value_54.get()
                        value_48 = value_55
                    except PortableFault as value_56:
                        value_47 = value_56
                        value_48 = None
                    value_57 = local_t2p_l31_c45a39a612_2
                    if value_47 is not None:
                        raise value_47
                    value_48._cell(1).value = value_57
                    return None
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_58 = local_t2p_l34_ff37ecc8ca_27
                value_59 = value_58 + 1.0
                local_t2p_l34_ff37ecc8ca_27 = value_59
            except _Continue:
                continue
            except _Break:
                break
        value_60 = local_t2p_l33_2273933e52_11._value if not local_t2p_l33_2273933e52_11._state else local_t2p_l33_2273933e52_11.get()
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = local_t2p_l30_f4b3324412_1
        value_63 = local_t2p_l31_c45a39a612_2
        value_64 = Type_t2p_rt_private_fields_ts_ClassFieldKey_3_667976ac89(value_62, value_63)
        local_t2p_l35_b2aa569bbd_64 = _Cell(value_64)
        value_66 = local_t2p_l35_b2aa569bbd_64
        value_67 = value_66
        value_68 = value_61.capacity
        try:
            value_61.cells.append(_Cell(value_67))
            value_69 = len(value_61.cells)
            value_61.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
            if value_61.capacity != value_68:
                value_61.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_private_fields_ts_computedFieldKe_1feba5e0d7 = False
def fn_t2p_rt_private_fields_ts_computedFieldKe_1feba5e0d7(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, _by_value=False):
    "Generated function: fn_t2p_rt_private_fields_ts_computedFieldKe_1feba5e0d7"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
        local_t2p_l37_91a9f6584d_1 = local_t2p_l37_91a9f6584d_1._value if not local_t2p_l37_91a9f6584d_1._state else local_t2p_l37_91a9f6584d_1.get()
    global _linked_fn_t2p_rt_private_fields_ts_computedFieldKe_1feba5e0d7, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_rt_private_fields_ts_computedFieldKe_1feba5e0d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_private_fields_ts_computedFieldKe_1feba5e0d7 = True
    try:
        value_3 = local_t2p_l36_817f2a98e4_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_3, True)
        local_t2p_l38_1ba6fabe56_4 = value_4
        value_6 = local_t2p_l38_1ba6fabe56_4
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: computed class field key needs its class object", True)
            return value_9
        else:
            pass
        value_10 = _Vector([], 0)
        local_t2p_l39_f5e4bdac94_10 = _Cell(value_10)
        value_12 = local_t2p_l39_f5e4bdac94_10
        value_13 = value_12
        local_t2p_l40_8779ef86a9_13 = value_13
        value_15 = state.global_t2p_rt_private_fields_ts_classFieldKeys__c7cf157246
        value_15 = value_15._value if not value_15._state else value_15.get()
        value_16 = local_t2p_l38_1ba6fabe56_4
        if value_16.tag != 7:
            raise PortableFault(1, None)
        value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
        value_18 = local_t2p_l40_8779ef86a9_13
        if not isinstance(value_15, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_15.check(state._heap, value_17, 1, "t2p: invalid weak-table handle")
        value_19 = value_15.entries.get(id(value_17))
        if value_19 is None:
            value_20 = value_18
        else:
            value_20 = value_19[1]
        value_21 = value_20
        local_t2p_l41_2e65edf862_21 = value_21
        local_t2p_l42_cf6373f4d7_22 = 0.0
        while True:
            value_24 = local_t2p_l42_cf6373f4d7_22
            value_25 = local_t2p_l41_2e65edf862_21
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
                value_32 = local_t2p_l41_2e65edf862_21
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = local_t2p_l42_cf6373f4d7_22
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
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                value_40 = local_t2p_l37_91a9f6584d_1
                value_41 = value_39 == value_40
                if value_41:
                    value_42 = local_t2p_l41_2e65edf862_21
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = local_t2p_l42_cf6373f4d7_22
                    value_45 = value_44
                    if math.isnan(value_45):
                        value_45 = 0
                    elif math.isinf(value_45):
                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                    else:
                        value_45 = int(value_45)
                    value_46 = int(value_45) & ((1 << 64) - 1)
                    if value_46 < 0 or value_46 >= len(value_43.cells):
                        raise PortableFault(1, None)
                    value_47 = value_43.cells[value_46]
                    value_47 = value_47._value if not value_47._state else value_47.get()
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                    return value_49
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_50 = local_t2p_l42_cf6373f4d7_22
                value_51 = value_50 + 1.0
                local_t2p_l42_cf6373f4d7_22 = value_51
            except _Continue:
                continue
            except _Break:
                break
        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: computed class field key needs its class definition", True)
        return value_52
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_private_fields_ts_jsDefineClassCo_92929e234a = False
def fn_t2p_rt_private_fields_ts_jsDefineClassCo_92929e234a(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2, local_t2p_l46_1d7e83e9bb_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_private_fields_ts_jsDefineClassCo_92929e234a"
    if not _by_value:
        local_t2p_l43_afdf41e8b9_0 = local_t2p_l43_afdf41e8b9_0._value if not local_t2p_l43_afdf41e8b9_0._state else local_t2p_l43_afdf41e8b9_0.get()
        local_t2p_l44_98e87f3811_1 = local_t2p_l44_98e87f3811_1._value if not local_t2p_l44_98e87f3811_1._state else local_t2p_l44_98e87f3811_1.get()
        local_t2p_l45_43479e4ff3_2 = local_t2p_l45_43479e4ff3_2._value if not local_t2p_l45_43479e4ff3_2._state else local_t2p_l45_43479e4ff3_2.get()
        local_t2p_l46_1d7e83e9bb_3 = local_t2p_l46_1d7e83e9bb_3._value if not local_t2p_l46_1d7e83e9bb_3._state else local_t2p_l46_1d7e83e9bb_3.get()
    global _linked_fn_t2p_rt_private_fields_ts_jsDefineClassCo_92929e234a, unit_de618a50001c
    if not _linked_fn_t2p_rt_private_fields_ts_jsDefineClassCo_92929e234a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_private_fields_ts_jsDefineClassCo_92929e234a = True
    try:
        value_5 = local_t2p_l45_43479e4ff3_2
        value_6 = local_t2p_l43_afdf41e8b9_0
        value_7 = local_t2p_l44_98e87f3811_1
        value_8 = fn_t2p_rt_private_fields_ts_computedFieldKe_1feba5e0d7(state, value_6, value_7, True)
        value_9 = local_t2p_l46_1d7e83e9bb_3
        value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_5, value_8, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_private_fields_ts_jsDefineClassCo_da79844745 = False
def fn_t2p_rt_private_fields_ts_jsDefineClassCo_da79844745(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, local_t2p_l50_a93244f920_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_private_fields_ts_jsDefineClassCo_da79844745"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
        local_t2p_l48_6e13c3f6c3_1 = local_t2p_l48_6e13c3f6c3_1._value if not local_t2p_l48_6e13c3f6c3_1._state else local_t2p_l48_6e13c3f6c3_1.get()
        local_t2p_l49_dfa465f779_2 = local_t2p_l49_dfa465f779_2._value if not local_t2p_l49_dfa465f779_2._state else local_t2p_l49_dfa465f779_2.get()
        local_t2p_l50_a93244f920_3 = local_t2p_l50_a93244f920_3._value if not local_t2p_l50_a93244f920_3._state else local_t2p_l50_a93244f920_3.get()
    global _linked_fn_t2p_rt_private_fields_ts_jsDefineClassCo_da79844745, unit_978244ecfe9e, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_private_fields_ts_jsDefineClassCo_da79844745:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_private_fields_ts_jsDefineClassCo_da79844745 = True
    try:
        value_5 = local_t2p_l47_e24738c294_0
        value_6 = local_t2p_l48_6e13c3f6c3_1
        value_7 = fn_t2p_rt_private_fields_ts_computedFieldKe_1feba5e0d7(state, value_5, value_6, True)
        local_t2p_l51_495981ac44_7 = value_7
        value_9 = local_t2p_l50_a93244f920_3
        value_10 = value_9.tag
        value_11 = value_10 != 7
        if value_11:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing computed class field arrow", True)
            return None
        else:
            pass
        value_13 = local_t2p_l50_a93244f920_3
        if value_13.tag != 7:
            raise PortableFault(1, None)
        value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
        value_15 = local_t2p_l51_495981ac44_7
        value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsNameComputedCallable_12_cb41fdaa16(state, value_14, value_15, "", True)
        value_17 = local_t2p_l49_dfa465f779_2
        value_18 = local_t2p_l51_495981ac44_7
        value_19 = local_t2p_l50_a93244f920_3
        value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_17, value_18, value_19, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_private_fields_ts_receivers_911___4ac2d11858(state):
    "Generated function: fn_t2p_rt_private_fields_ts_receivers_911___4ac2d11858"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_private_fields_ts_missing_976___i_feb8634a54(state):
    "Generated function: fn_t2p_rt_private_fields_ts_missing_976___i_feb8634a54"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = Type_t2p_rt_private_fields_ts_Fields_528____07a41f2a4c(value_4)
        local_t2p_l1_135d58562b_5 = _Cell(value_5)
        value_7 = local_t2p_l1_135d58562b_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_private_fields_ts_classFieldKeys__abd93fbe23(state):
    "Generated function: fn_t2p_rt_private_fields_ts_classFieldKeys__abd93fbe23"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value
