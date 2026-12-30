# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_message_clone_ts_JsMessageNode_10_4aa42fd595(_RecordFields):
    "Source record: t2p_u7432705f72745f6d6573736167655f636c6f6e655f7473_s4a734d6573736167654e6f64655f31303432"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(0)

    @property
    def _slot_length_0f82aca66a(self):
        return self._cell(1)

    @property
    def _slot_packed_88cb8a087b(self):
        return self._cell(2)

    @property
    def _slot_keys_48a53f0774(self):
        return self._cell(3)

    @property
    def _slot_values_89445ea08b(self):
        return self._cell(4)

class Type_t2p_rt_message_clone_ts_JsMessageSnapsho_168a01fca2(_RecordFields):
    "Source record: t2p_u7432705f72745f6d6573736167655f636c6f6e655f7473_s4a734d657373616765536e617073686f745f31313731"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_root_4813494d13(self):
        return self._cell(0)

    @property
    def _slot_nodes_45978ecb29(self):
        return self._cell(1)

class Type_t2p_rt_message_clone_ts_JsMessageWriteRe_860a985056(_RecordFields):
    "Source record: t2p_u7432705f72745f6d6573736167655f636c6f6e655f7473_s4a734d6573736167655772697465526573756c745f31343934"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_ok_2689367b20(self):
        return self._cell(0)

    @property
    def _slot_snapshot_16a0eeb079(self):
        return self._cell(1)

    @property
    def _slot_error_ca00fccfb4(self):
        return self._cell(2)

class Type_t2p_rt_message_clone_ts_Writer_1589____d00aec6200(_RecordFields):
    "Source record: t2p_u7432705f72745f6d6573736167655f636c6f6e655f7473_s5772697465725f31353839"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_memory_c064fbca9d(self):
        return self._cell(0)

    @property
    def _slot_sourceRoots_8446753511(self):
        return self._cell(1)

    @property
    def _slot_nodes_45978ecb29(self):
        return self._cell(2)

    @property
    def _slot_failed_5d28a90f44(self):
        return self._cell(3)

    @property
    def _slot_error_ca00fccfb4(self):
        return self._cell(4)

class Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(_FlatEnum):
    "Source enumeration: t2p_u7432705f72745f6d6573736167655f636c6f6e655f7473_s4a734d65737361676556616c75655f363538"
    __slots__ = ()
Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(0, ())
Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_1 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(1, ())

def fn_t2p_rt_message_clone_ts_reject_2014____96de07f33e(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False):
    "Generated function: fn_t2p_rt_message_clone_ts_reject_2014____96de07f33e"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    try:
        value_3 = None
        try:
            value_5 = local_t2p_l0_f2d30b3280_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_4 = value_6
        except PortableFault as value_7:
            value_3 = value_7
            value_4 = None
        if value_3 is not None:
            raise value_3
        value_4._cell(3).value = True
        value_8 = None
        try:
            value_10 = local_t2p_l0_f2d30b3280_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        value_13 = local_t2p_l1_135d58562b_1
        value_14 = value_13 + " could not be cloned."
        if value_8 is not None:
            raise value_8
        value_9._cell(4).value = value_14
        value_15 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_message_clone_ts_hasLocal_2185____1a7dd5f5ab(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_message_clone_ts_hasLocal_2185____1a7dd5f5ab"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
    try:
        local_t2p_l4_683efe3e44_2 = 0.0
        while True:
            value_4 = local_t2p_l4_683efe3e44_2
            value_5 = local_t2p_l2_2f5406a576_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = len(value_8.cells)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_4 < value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l2_2f5406a576_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l4_683efe3e44_2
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
                local_t2p_l5_b0cb50bf84_21 = value_21
                value_23 = local_t2p_l5_b0cb50bf84_21
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                value_26 = value_25.tag
                value_27 = value_26 == 4
                value_28 = value_27
                if value_27:
                    value_29 = local_t2p_l5_b0cb50bf84_21
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                    if value_31.tag != 4:
                        raise PortableFault(1, None)
                    value_32 = (value_31._payload[0] if type(value_31._payload) is tuple else value_31._payload[0].get())
                    value_33 = local_t2p_l3_4724bf89c3_1
                    value_34 = value_32 == value_33
                    value_28 = value_34
                if value_28:
                    return True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_35 = local_t2p_l4_683efe3e44_2
                value_36 = value_35 + 1.0
                local_t2p_l4_683efe3e44_2 = value_36
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_message_clone_ts_unchangedData_24_1ae5c74dac = False
def fn_t2p_rt_message_clone_ts_unchangedData_24_1ae5c74dac(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_message_clone_ts_unchangedData_24_1ae5c74dac"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
        local_t2p_l7_cf2c831fd4_1 = local_t2p_l7_cf2c831fd4_1._value if not local_t2p_l7_cf2c831fd4_1._state else local_t2p_l7_cf2c831fd4_1.get()
        local_t2p_l8_73d7c64049_2 = local_t2p_l8_73d7c64049_2._value if not local_t2p_l8_73d7c64049_2._state else local_t2p_l8_73d7c64049_2.get()
    global _linked_fn_t2p_rt_message_clone_ts_unchangedData_24_1ae5c74dac, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_message_clone_ts_unchangedData_24_1ae5c74dac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_message_clone_ts_unchangedData_24_1ae5c74dac = True
    try:
        local_t2p_l9_48b1474cb7_3 = 0.0
        while True:
            value_5 = local_t2p_l9_48b1474cb7_3
            value_6 = local_t2p_l6_67104717c4_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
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
                value_15 = local_t2p_l6_67104717c4_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l9_48b1474cb7_3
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
                local_t2p_l10_bfb1783f2d_22 = value_22
                value_24 = local_t2p_l10_bfb1783f2d_22
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                value_27 = value_26.tag
                value_28 = value_27 == 4
                value_29 = value_28
                if value_28:
                    value_30 = local_t2p_l10_bfb1783f2d_22
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                    if value_32.tag != 4:
                        raise PortableFault(1, None)
                    value_33 = (value_32._payload[0] if type(value_32._payload) is tuple else value_32._payload[0].get())
                    value_34 = local_t2p_l7_cf2c831fd4_1
                    value_35 = value_33 == value_34
                    value_29 = value_35
                if value_29:
                    value_36 = local_t2p_l10_bfb1783f2d_22
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36._value if not value_36._state else value_36.get()
                    value_38 = (value_37._fields[4].get() if value_37._addressed & (1 << 4) else value_37._fields[4])
                    value_39 = not (value_38)
                    value_40 = value_39
                    if value_39:
                        value_41 = local_t2p_l10_bfb1783f2d_22
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41._value if not value_41._state else value_41.get()
                        value_43 = (value_42._fields[8].get() if value_42._addressed & (1 << 8) else value_42._fields[8])
                        value_44 = value_43 == ""
                        value_40 = value_44
                    value_45 = value_40
                    if value_40:
                        value_46 = local_t2p_l10_bfb1783f2d_22
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46._value if not value_46._state else value_46.get()
                        value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                        value_49 = local_t2p_l8_73d7c64049_2
                        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_48, value_49, True)
                        value_45 = value_50
                    return value_45
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_51 = local_t2p_l9_48b1474cb7_3
                value_52 = value_51 + 1.0
                local_t2p_l9_48b1474cb7_3 = value_52
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_message_clone_ts_weakRejection_27_c3ee2ffb6a = False
def fn_t2p_rt_message_clone_ts_weakRejection_27_c3ee2ffb6a(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4, _by_value=False):
    "Generated function: fn_t2p_rt_message_clone_ts_weakRejection_27_c3ee2ffb6a"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
        local_t2p_l12_ce5cecb714_1 = local_t2p_l12_ce5cecb714_1._value if not local_t2p_l12_ce5cecb714_1._state else local_t2p_l12_ce5cecb714_1.get()
        local_t2p_l13_7c5e0b83ce_2 = local_t2p_l13_7c5e0b83ce_2._value if not local_t2p_l13_7c5e0b83ce_2._state else local_t2p_l13_7c5e0b83ce_2.get()
        local_t2p_l14_1e0578a88a_3 = local_t2p_l14_1e0578a88a_3._value if not local_t2p_l14_1e0578a88a_3._state else local_t2p_l14_1e0578a88a_3.get()
        local_t2p_l15_c11a0aeb31_4 = local_t2p_l15_c11a0aeb31_4._value if not local_t2p_l15_c11a0aeb31_4._state else local_t2p_l15_c11a0aeb31_4.get()
    global _linked_fn_t2p_rt_message_clone_ts_weakRejection_27_c3ee2ffb6a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_message_clone_ts_weakRejection_27_c3ee2ffb6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_message_clone_ts_weakRejection_27_c3ee2ffb6a = True
    try:
        local_t2p_l16_0ee134e0ea_5 = False
        value_7 = local_t2p_l13_7c5e0b83ce_2
        value_8 = value_7.tag
        value_9 = value_8 == 7
        if value_9:
            value_10 = local_t2p_l12_ce5cecb714_1
            value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_10, True)
            value_12 = local_t2p_l13_7c5e0b83ce_2
            value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_11, value_12, True)
            value_14 = value_13
            if value_13:
                value_15 = local_t2p_l13_7c5e0b83ce_2
                if value_15.tag != 7:
                    raise PortableFault(1, None)
                value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_16, True)
                value_18 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
                value_18 = value_18._value if not value_18._state else value_18.get()
                value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_18, True)
                value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_17, value_19, True)
                value_14 = value_20
            value_21 = value_14
            if value_14:
                value_22 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
                value_22 = value_22._value if not value_22._state else value_22.get()
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_22, True)
                value_24 = value_23.tag
                value_25 = value_24 == 1
                value_21 = value_25
            value_26 = value_21
            if value_21:
                value_27 = local_t2p_l12_ce5cecb714_1
                value_28 = fn_t2p_rt_message_clone_ts_hasLocal_2185____1a7dd5f5ab(state, value_27, "constructor", True)
                value_29 = not (value_28)
                value_26 = value_29
            value_30 = value_26
            if value_26:
                value_31 = local_t2p_l12_ce5cecb714_1
                value_32 = fn_t2p_rt_message_clone_ts_hasLocal_2185____1a7dd5f5ab(state, value_31, "toString", True)
                value_33 = not (value_32)
                value_30 = value_33
            value_34 = value_30
            if value_30:
                value_35 = local_t2p_l13_7c5e0b83ce_2
                if value_35.tag != 7:
                    raise PortableFault(1, None)
                value_36 = (value_35._payload[0] if type(value_35._payload) is tuple else value_35._payload[0].get())
                value_37 = fn_t2p_rt_message_clone_ts_hasLocal_2185____1a7dd5f5ab(state, value_36, "toString", True)
                value_38 = not (value_37)
                value_34 = value_38
            value_39 = value_34
            if value_34:
                value_40 = local_t2p_l13_7c5e0b83ce_2
                if value_40.tag != 7:
                    raise PortableFault(1, None)
                value_41 = (value_40._payload[0] if type(value_40._payload) is tuple else value_40._payload[0].get())
                value_42 = local_t2p_l14_1e0578a88a_3
                value_43 = fn_t2p_rt_message_clone_ts_unchangedData_24_1ae5c74dac(state, value_41, "constructor", value_42, True)
                value_39 = value_43
            value_44 = value_39
            if value_39:
                value_45 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
                value_45 = value_45._value if not value_45._state else value_45.get()
                value_46 = state.global_t2p_rt_message_clone_ts_baseToString_917_98aa3e5e4a
                value_46 = value_46._value if not value_46._state else value_46.get()
                value_47 = fn_t2p_rt_message_clone_ts_unchangedData_24_1ae5c74dac(state, value_45, "toString", value_46, True)
                value_44 = value_47
            local_t2p_l16_0ee134e0ea_5 = value_44
        else:
            pass
        value_48 = local_t2p_l16_0ee134e0ea_5
        value_49 = not (value_48)
        if value_49:
            value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: message clone diagnostics need the original native prototype profile", True)
            value_51 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0
            return value_51
        else:
            pass
        value_52 = local_t2p_l11_3de17e38ad_0
        value_53 = local_t2p_l15_c11a0aeb31_4
        value_54 = "#<" + value_53
        value_55 = value_54 + ">"
        value_56 = fn_t2p_rt_message_clone_ts_reject_2014____96de07f33e(state, value_52, value_55, True)
        return value_56
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_message_clone_ts_properties_3782__47ac141309 = False
def fn_t2p_rt_message_clone_ts_properties_3782__47ac141309(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_message_clone_ts_properties_3782__47ac141309"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
        local_t2p_l18_8601e4b9fd_1 = local_t2p_l18_8601e4b9fd_1._value if not local_t2p_l18_8601e4b9fd_1._state else local_t2p_l18_8601e4b9fd_1.get()
        local_t2p_l19_4c1a73dcb3_2 = local_t2p_l19_4c1a73dcb3_2._value if not local_t2p_l19_4c1a73dcb3_2._state else local_t2p_l19_4c1a73dcb3_2.get()
        local_t2p_l20_414de710bd_3 = local_t2p_l20_414de710bd_3._value if not local_t2p_l20_414de710bd_3._state else local_t2p_l20_414de710bd_3.get()
    global _linked_fn_t2p_rt_message_clone_ts_properties_3782__47ac141309, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_message_clone_ts_properties_3782__47ac141309:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_message_clone_ts_properties_3782__47ac141309 = True
    try:
        value_5 = local_t2p_l18_8601e4b9fd_1
        value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_ownKeys_320396____fcba113154(state, value_5, True)
        local_t2p_l21_5df930dc86_6 = value_6
        local_t2p_l22_ac72df1520_7 = 0.0
        while True:
            value_9 = local_t2p_l22_ac72df1520_7
            value_10 = local_t2p_l21_5df930dc86_6
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = len(value_11.cells)
            value_13 = int(value_12) & ((1 << 64) - 1)
            value_14 = float(value_13)
            value_15 = value_9 < value_14
            value_16 = value_15
            if value_15:
                value_17 = local_t2p_l17_abcbcd630c_0
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[3].get() if value_18._addressed & (1 << 3) else value_18._fields[3])
                value_20 = not (value_19)
                value_16 = value_20
            value_21 = value_16
            if not value_21:
                break
            try:
                value_22 = local_t2p_l21_5df930dc86_6
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l22_ac72df1520_7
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
                local_t2p_l23_70c7383ef8_27 = value_27
                value_29 = local_t2p_l20_414de710bd_3
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l23_70c7383ef8_27
                    value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_31, True)
                    value_33 = value_32 < 0.0
                    value_30 = value_33
                value_34 = value_30
                if value_30:
                    value_35 = local_t2p_l18_8601e4b9fd_1
                    value_36 = local_t2p_l23_70c7383ef8_27
                    value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_35, value_36, True)
                    value_34 = value_37
                if value_34:
                    value_38 = local_t2p_l18_8601e4b9fd_1
                    value_39 = local_t2p_l23_70c7383ef8_27
                    value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, value_39, True)
                    local_t2p_l24_80c640f929_40 = value_40
                    value_42 = local_t2p_l19_4c1a73dcb3_2
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = (value_43._fields[3].get() if value_43._addressed & (1 << 3) else value_43._fields[3])
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = local_t2p_l23_70c7383ef8_27
                    value_47 = value_45.capacity
                    try:
                        value_45.cells.append(_Cell(value_46))
                        value_48 = len(value_45.cells)
                        value_45.capacity = value_47 if value_48 <= value_47 else max(value_48, max(1, value_47 * 2))
                        if value_45.capacity != value_47:
                            value_45.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_49 = local_t2p_l19_4c1a73dcb3_2
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49._value if not value_49._state else value_49.get()
                    value_51 = (value_50._fields[4].get() if value_50._addressed & (1 << 4) else value_50._fields[4])
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_53 = local_t2p_l17_abcbcd630c_0
                    value_54 = local_t2p_l24_80c640f929_40
                    value_55 = fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2(state, value_53, value_54, True)
                    value_56 = value_52.capacity
                    try:
                        value_52.cells.append(_Cell(value_55))
                        value_57 = len(value_52.cells)
                        value_52.capacity = value_56 if value_57 <= value_56 else max(value_57, max(1, value_56 * 2))
                        if value_52.capacity != value_56:
                            value_52.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_58 = local_t2p_l22_ac72df1520_7
                value_59 = value_58 + 1.0
                local_t2p_l22_ac72df1520_7 = value_59
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_message_clone_ts_writeEntries_435_2e07c5906f(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_message_clone_ts_writeEntries_435_2e07c5906f"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
        local_t2p_l26_3953cfda15_1 = local_t2p_l26_3953cfda15_1._value if not local_t2p_l26_3953cfda15_1._state else local_t2p_l26_3953cfda15_1.get()
        local_t2p_l27_bbe1d21ecf_2 = local_t2p_l27_bbe1d21ecf_2._value if not local_t2p_l27_bbe1d21ecf_2._state else local_t2p_l27_bbe1d21ecf_2.get()
        local_t2p_l28_fa5f01525c_3 = local_t2p_l28_fa5f01525c_3._value if not local_t2p_l28_fa5f01525c_3._state else local_t2p_l28_fa5f01525c_3.get()
    try:
        value_5 = _Vector([], 0)
        local_t2p_l29_4c5d1997b2_5 = _Cell(value_5)
        value_7 = local_t2p_l29_4c5d1997b2_5
        value_8 = value_7
        local_t2p_l30_f4b3324412_8 = value_8
        local_t2p_l31_c45a39a612_9 = 0.0
        while True:
            value_11 = local_t2p_l31_c45a39a612_9
            value_12 = local_t2p_l26_3953cfda15_1
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_11 < value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l26_3953cfda15_1
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = local_t2p_l31_c45a39a612_9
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
                if value_28:
                    value_29 = local_t2p_l30_f4b3324412_8
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = local_t2p_l26_3953cfda15_1
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = local_t2p_l31_c45a39a612_9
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
                    value_39 = value_30.capacity
                    try:
                        value_30.cells.append(_Cell(value_38))
                        value_40 = len(value_30.cells)
                        value_30.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                        if value_30.capacity != value_39:
                            value_30.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_41 = local_t2p_l28_fa5f01525c_3
                    if value_41:
                        value_42 = local_t2p_l30_f4b3324412_8
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42._value if not value_42._state else value_42.get()
                        value_44 = local_t2p_l26_3953cfda15_1
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44._value if not value_44._state else value_44.get()
                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46._value if not value_46._state else value_46.get()
                        value_48 = local_t2p_l31_c45a39a612_9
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
                        value_52 = value_43.capacity
                        try:
                            value_43.cells.append(_Cell(value_51))
                            value_53 = len(value_43.cells)
                            value_43.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                            if value_43.capacity != value_52:
                                value_43.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_54 = local_t2p_l31_c45a39a612_9
                value_55 = value_54 + 1.0
                local_t2p_l31_c45a39a612_9 = value_55
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l32_adacdc6612_55 = 0.0
        while True:
            value_57 = local_t2p_l32_adacdc6612_55
            value_58 = local_t2p_l30_f4b3324412_8
            if value_58 is None:
                raise PortableFault(1, None)
            value_59 = value_58._value if not value_58._state else value_58.get()
            value_60 = len(value_59.cells)
            value_61 = int(value_60) & ((1 << 64) - 1)
            value_62 = float(value_61)
            value_63 = value_57 < value_62
            value_64 = value_63
            if value_63:
                value_65 = local_t2p_l25_e68f9c066f_0
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65._value if not value_65._state else value_65.get()
                value_67 = (value_66._fields[3].get() if value_66._addressed & (1 << 3) else value_66._fields[3])
                value_68 = not (value_67)
                value_64 = value_68
            value_69 = value_64
            if not value_69:
                break
            try:
                value_70 = local_t2p_l27_bbe1d21ecf_2
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70._value if not value_70._state else value_70.get()
                value_72 = (value_71._fields[4].get() if value_71._addressed & (1 << 4) else value_71._fields[4])
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_74 = local_t2p_l25_e68f9c066f_0
                value_75 = local_t2p_l30_f4b3324412_8
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75._value if not value_75._state else value_75.get()
                value_77 = local_t2p_l32_adacdc6612_55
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
                value_81 = fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2(state, value_74, value_80, True)
                value_82 = value_73.capacity
                try:
                    value_73.cells.append(_Cell(value_81))
                    value_83 = len(value_73.cells)
                    value_73.capacity = value_82 if value_83 <= value_82 else max(value_83, max(1, value_82 * 2))
                    if value_73.capacity != value_82:
                        value_73.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_84 = local_t2p_l32_adacdc6612_55
                value_85 = value_84 + 1.0
                local_t2p_l32_adacdc6612_55 = value_85
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2 = False
def fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, _by_value=False):
    "Generated function: fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
        local_t2p_l34_ff37ecc8ca_1 = local_t2p_l34_ff37ecc8ca_1._value if not local_t2p_l34_ff37ecc8ca_1._state else local_t2p_l34_ff37ecc8ca_1.get()
    global _linked_fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2 = True
    try:
        value_3 = local_t2p_l34_ff37ecc8ca_1
        value_4 = value_3.tag
        value_5 = value_4 == 0
        if value_5:
            value_6 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0
            return value_6
        else:
            pass
        value_7 = local_t2p_l34_ff37ecc8ca_1
        value_8 = value_7.tag
        value_9 = value_8 == 1
        if value_9:
            value_10 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_1
            return value_10
        else:
            pass
        value_11 = local_t2p_l34_ff37ecc8ca_1
        value_12 = value_11.tag
        value_13 = value_12 == 2
        if value_13:
            value_14 = local_t2p_l34_ff37ecc8ca_1
            if value_14.tag != 2:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            value_16 = value_15
            value_17 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(2, (value_16,))
            return value_17
        else:
            pass
        value_18 = local_t2p_l34_ff37ecc8ca_1
        value_19 = value_18.tag
        value_20 = value_19 == 3
        if value_20:
            value_21 = local_t2p_l34_ff37ecc8ca_1
            if value_21.tag != 3:
                raise PortableFault(1, None)
            value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
            value_23 = value_22
            value_24 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(3, (value_23,))
            return value_24
        else:
            pass
        value_25 = local_t2p_l34_ff37ecc8ca_1
        value_26 = value_25.tag
        value_27 = value_26 == 5
        if value_27:
            value_28 = local_t2p_l34_ff37ecc8ca_1
            if value_28.tag != 5:
                raise PortableFault(1, None)
            value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
            value_30 = value_29
            value_31 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(5, (value_30,))
            return value_31
        else:
            pass
        value_32 = local_t2p_l34_ff37ecc8ca_1
        value_33 = value_32.tag
        value_34 = value_33 == 4
        if value_34:
            value_35 = local_t2p_l34_ff37ecc8ca_1
            if value_35.tag != 4:
                raise PortableFault(1, None)
            value_36 = (value_35._payload[0] if type(value_35._payload) is tuple else value_35._payload[0].get())
            value_37 = value_36
            value_38 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(4, (value_37,))
            return value_38
        else:
            pass
        value_39 = local_t2p_l34_ff37ecc8ca_1
        value_40 = value_39.tag
        value_41 = value_40 == 6
        if value_41:
            value_42 = local_t2p_l34_ff37ecc8ca_1
            if value_42.tag != 6:
                raise PortableFault(1, None)
            value_43 = (value_42._payload[0] if type(value_42._payload) is tuple else value_42._payload[0].get())
            value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_43, True)
            local_t2p_l35_b2aa569bbd_44 = value_44
            value_46 = local_t2p_l35_b2aa569bbd_44
            value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e(state, value_46, True)
            value_48 = value_47 > 100.0
            if value_48:
                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: long Symbol clone diagnostics need native truncation", True)
                value_50 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0
                return value_50
            else:
                pass
            value_51 = local_t2p_l33_2273933e52_0
            value_52 = local_t2p_l35_b2aa569bbd_44
            value_53 = fn_t2p_rt_message_clone_ts_reject_2014____96de07f33e(state, value_51, value_52, True)
            return value_53
        else:
            pass
        value_54 = local_t2p_l34_ff37ecc8ca_1
        value_55 = value_54.tag
        value_56 = value_55 == 8
        if value_56:
            value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: cloning a BigInt message value is not translated yet", True)
            value_58 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0
            return value_58
        else:
            pass
        value_59 = local_t2p_l34_ff37ecc8ca_1
        if value_59.tag != 7:
            raise PortableFault(1, None)
        value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
        local_t2p_l36_817f2a98e4_60 = value_60
        value_62 = local_t2p_l36_817f2a98e4_60
        if value_62 is None:
            raise PortableFault(1, None)
        value_63 = value_62._value if not value_62._state else value_62.get()
        value_64 = (value_63._fields[10].get() if value_63._addressed & (1 << 10) else value_63._fields[10])
        if value_64:
            value_65 = None
            try:
                value_67 = local_t2p_l33_2273933e52_0
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_66 = value_68
            except PortableFault as value_69:
                value_65 = value_69
                value_66 = None
            if value_65 is not None:
                raise value_65
            value_66._cell(3).value = True
            value_70 = None
            try:
                value_72 = local_t2p_l33_2273933e52_0
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_71 = value_73
            except PortableFault as value_74:
                value_70 = value_74
                value_71 = None
            if value_70 is not None:
                raise value_70
            value_71._cell(4).value = "Cannot clone object of unsupported type."
            value_75 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0
            return value_75
        else:
            pass
        value_76 = local_t2p_l33_2273933e52_0
        if value_76 is None:
            raise PortableFault(1, None)
        value_77 = value_76._value if not value_76._state else value_76.get()
        value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
        value_79 = local_t2p_l36_817f2a98e4_60
        value_80 = -(1.0)
        if not isinstance(value_78, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_78.check(state._heap, value_79, 1, "t2p: invalid weak-table handle")
        value_81 = value_78.entries.get(id(value_79))
        if value_81 is None:
            value_82 = value_80
        else:
            value_82 = value_81[1]
        value_83 = value_82
        local_t2p_l37_91a9f6584d_83 = value_83
        value_85 = local_t2p_l37_91a9f6584d_83
        value_86 = value_85 >= 0.0
        if value_86:
            value_87 = local_t2p_l37_91a9f6584d_83
            value_88 = value_87
            value_89 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(6, (value_88,))
            return value_89
        else:
            pass
        value_90 = local_t2p_l36_817f2a98e4_60
        if value_90 is None:
            raise PortableFault(1, None)
        value_91 = value_90._value if not value_90._state else value_90.get()
        value_92 = (value_91._fields[6].get() if value_91._addressed & (1 << 6) else value_91._fields[6])
        value_93 = _storage._copy_f170232bf178d6(value_92, False)
        local_t2p_l38_1ba6fabe56_93 = value_93
        value_95 = local_t2p_l38_1ba6fabe56_93
        value_96 = _storage._read_tag_f170232bf178d6(value_95, None)
        value_97 = value_96 == 19
        if value_97:
            value_98 = local_t2p_l33_2273933e52_0
            value_99 = local_t2p_l36_817f2a98e4_60
            value_100 = state.global_t2p_rt_message_clone_ts_weakMapPrototype_4f1e1afbd2
            value_100 = value_100._value if not value_100._state else value_100.get()
            value_101 = state.global_t2p_rt_message_clone_ts_weakMapConstruct_759e0f06c3
            value_101 = value_101._value if not value_101._state else value_101.get()
            value_102 = fn_t2p_rt_message_clone_ts_weakRejection_27_c3ee2ffb6a(state, value_98, value_99, value_100, value_101, "WeakMap", True)
            return value_102
        else:
            pass
        value_103 = local_t2p_l38_1ba6fabe56_93
        value_104 = _storage._read_tag_f170232bf178d6(value_103, None)
        value_105 = value_104 == 20
        if value_105:
            value_106 = local_t2p_l33_2273933e52_0
            value_107 = local_t2p_l36_817f2a98e4_60
            value_108 = state.global_t2p_rt_message_clone_ts_weakSetPrototype_083d7cdcfb
            value_108 = value_108._value if not value_108._state else value_108.get()
            value_109 = state.global_t2p_rt_message_clone_ts_weakSetConstruct_8964eccd56
            value_109 = value_109._value if not value_109._state else value_109.get()
            value_110 = fn_t2p_rt_message_clone_ts_weakRejection_27_c3ee2ffb6a(state, value_106, value_107, value_108, value_109, "WeakSet", True)
            return value_110
        else:
            pass
        value_111 = local_t2p_l38_1ba6fabe56_93
        value_112 = _storage._read_tag_f170232bf178d6(value_111, None)
        value_113 = value_112 == 5
        value_114 = value_113
        if value_113:
            value_115 = local_t2p_l38_1ba6fabe56_93
            if value_115.tag != 5:
                raise PortableFault(1, None)
            value_116 = (value_115._payload[3] if type(value_115._payload) is tuple else value_115._payload[3].get())
            value_117 = value_116 != ""
            value_114 = value_117
        value_118 = value_114
        if value_114:
            value_119 = local_t2p_l38_1ba6fabe56_93
            if value_119.tag != 5:
                raise PortableFault(1, None)
            value_120 = (value_119._payload[3] if type(value_119._payload) is tuple else value_119._payload[3].get())
            value_121 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e(state, value_120, True)
            value_122 = value_121 <= 100.0
            value_118 = value_122
        if value_118:
            value_123 = local_t2p_l33_2273933e52_0
            value_124 = local_t2p_l38_1ba6fabe56_93
            if value_124.tag != 5:
                raise PortableFault(1, None)
            value_125 = (value_124._payload[3] if type(value_124._payload) is tuple else value_124._payload[3].get())
            value_126 = fn_t2p_rt_message_clone_ts_reject_2014____96de07f33e(state, value_123, value_125, True)
            return value_126
        else:
            pass
        value_127 = local_t2p_l38_1ba6fabe56_93
        value_128 = _storage._read_tag_f170232bf178d6(value_127, None)
        value_129 = value_128 == 21
        value_130 = value_129
        if value_129:
            value_131 = local_t2p_l38_1ba6fabe56_93
            if value_131.tag != 21:
                raise PortableFault(1, None)
            value_132 = (value_131._payload[0] if type(value_131._payload) is tuple else value_131._payload[0].get())
            value_133 = value_132.tag
            value_134 = value_133 == 6
            value_130 = value_134
        if value_130:
            value_135 = local_t2p_l33_2273933e52_0
            value_136 = fn_t2p_rt_message_clone_ts_reject_2014____96de07f33e(state, value_135, "[object Symbol]", True)
            return value_136
        else:
            pass
        value_137 = local_t2p_l38_1ba6fabe56_93
        value_138 = _storage._read_tag_f170232bf178d6(value_137, None)
        value_139 = value_138 != 0
        value_140 = value_139
        if value_139:
            value_141 = local_t2p_l38_1ba6fabe56_93
            value_142 = _storage._read_tag_f170232bf178d6(value_141, None)
            value_143 = value_142 != 3
            value_140 = value_143
        value_144 = value_140
        if value_140:
            value_145 = local_t2p_l38_1ba6fabe56_93
            value_146 = _storage._read_tag_f170232bf178d6(value_145, None)
            value_147 = value_146 != 17
            value_144 = value_147
        value_148 = value_144
        if value_144:
            value_149 = local_t2p_l38_1ba6fabe56_93
            value_150 = _storage._read_tag_f170232bf178d6(value_149, None)
            value_151 = value_150 != 18
            value_148 = value_151
        if value_148:
            value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: message cloning needs an independently admitted object serialization protocol", True)
            value_153 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0
            return value_153
        else:
            pass
        value_154 = local_t2p_l33_2273933e52_0
        if value_154 is None:
            raise PortableFault(1, None)
        value_155 = value_154._value if not value_154._state else value_154.get()
        value_156 = (value_155._fields[2].get() if value_155._addressed & (1 << 2) else value_155._fields[2])
        if value_156 is None:
            raise PortableFault(1, None)
        value_157 = value_156._value if not value_156._state else value_156.get()
        value_158 = len(value_157.cells)
        value_159 = int(value_158) & ((1 << 64) - 1)
        value_160 = float(value_159)
        local_t2p_l39_f5e4bdac94_160 = value_160
        local_t2p_l40_8779ef86a9_161 = "ordinary"
        value_163 = local_t2p_l38_1ba6fabe56_93
        value_164 = _storage._read_tag_f170232bf178d6(value_163, None)
        value_165 = value_164 == 3
        if value_165:
            local_t2p_l40_8779ef86a9_161 = "array"
        else:
            pass
        value_166 = local_t2p_l38_1ba6fabe56_93
        value_167 = _storage._read_tag_f170232bf178d6(value_166, None)
        value_168 = value_167 == 17
        if value_168:
            local_t2p_l40_8779ef86a9_161 = "map"
        else:
            pass
        value_169 = local_t2p_l38_1ba6fabe56_93
        value_170 = _storage._read_tag_f170232bf178d6(value_169, None)
        value_171 = value_170 == 18
        if value_171:
            local_t2p_l40_8779ef86a9_161 = "set"
        else:
            pass
        value_172 = local_t2p_l40_8779ef86a9_161
        value_173 = _Vector([], 0)
        local_t2p_l41_2e65edf862_173 = _Cell(value_173)
        value_175 = local_t2p_l41_2e65edf862_173
        value_176 = value_175
        value_177 = _Vector([], 0)
        local_t2p_l42_cf6373f4d7_177 = _Cell(value_177)
        value_179 = local_t2p_l42_cf6373f4d7_177
        value_180 = value_179
        value_181 = Type_t2p_rt_message_clone_ts_JsMessageNode_10_4aa42fd595(value_172, 0.0, False, value_176, value_180)
        local_t2p_l43_afdf41e8b9_181 = _Cell(value_181)
        value_183 = local_t2p_l43_afdf41e8b9_181
        value_184 = value_183
        local_t2p_l44_98e87f3811_184 = value_184
        value_186 = local_t2p_l33_2273933e52_0
        if value_186 is None:
            raise PortableFault(1, None)
        value_187 = value_186._value if not value_186._state else value_186.get()
        value_188 = (value_187._fields[2].get() if value_187._addressed & (1 << 2) else value_187._fields[2])
        if value_188 is None:
            raise PortableFault(1, None)
        value_189 = value_188._value if not value_188._state else value_188.get()
        value_190 = local_t2p_l44_98e87f3811_184
        value_191 = value_189.capacity
        try:
            value_189.cells.append(_Cell(value_190))
            value_192 = len(value_189.cells)
            value_189.capacity = value_191 if value_192 <= value_191 else max(value_192, max(1, value_191 * 2))
            if value_189.capacity != value_191:
                value_189.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_193 = local_t2p_l33_2273933e52_0
        if value_193 is None:
            raise PortableFault(1, None)
        value_194 = value_193._value if not value_193._state else value_193.get()
        value_195 = (value_194._fields[1].get() if value_194._addressed & (1 << 1) else value_194._fields[1])
        if value_195 is None:
            raise PortableFault(1, None)
        value_196 = value_195._value if not value_195._state else value_195.get()
        value_197 = local_t2p_l36_817f2a98e4_60
        value_198 = value_196.capacity
        try:
            value_196.cells.append(_Cell(value_197))
            value_199 = len(value_196.cells)
            value_196.capacity = value_198 if value_199 <= value_198 else max(value_199, max(1, value_198 * 2))
            if value_196.capacity != value_198:
                value_196.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_200 = local_t2p_l33_2273933e52_0
        if value_200 is None:
            raise PortableFault(1, None)
        value_201 = value_200._value if not value_200._state else value_200.get()
        value_202 = (value_201._fields[0].get() if value_201._addressed & (1 << 0) else value_201._fields[0])
        value_203 = local_t2p_l36_817f2a98e4_60
        value_204 = local_t2p_l39_f5e4bdac94_160
        if not isinstance(value_202, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_202.check(state._heap, value_203, 1, "t2p: invalid weak-table handle")
        value_202.set_entry(value_203, value_204)
        value_205 = local_t2p_l38_1ba6fabe56_93
        value_206 = _storage._read_tag_f170232bf178d6(value_205, None)
        value_207 = value_206 == 0
        if value_207:
            value_208 = local_t2p_l33_2273933e52_0
            value_209 = local_t2p_l34_ff37ecc8ca_1
            value_210 = local_t2p_l44_98e87f3811_184
            value_211 = fn_t2p_rt_message_clone_ts_properties_3782__47ac141309(state, value_208, value_209, value_210, True, True)
        else:
            value_212 = local_t2p_l38_1ba6fabe56_93
            value_213 = _storage._read_tag_f170232bf178d6(value_212, None)
            value_214 = value_213 == 3
            if value_214:
                value_215 = None
                try:
                    value_217 = local_t2p_l44_98e87f3811_184
                    if value_217 is None:
                        raise PortableFault(1, None)
                    value_218 = value_217._value if not value_217._state else value_217.get()
                    value_216 = value_218
                except PortableFault as value_219:
                    value_215 = value_219
                    value_216 = None
                value_220 = local_t2p_l38_1ba6fabe56_93
                if value_220.tag != 3:
                    raise PortableFault(1, None)
                value_221 = (value_220._payload[2] if type(value_220._payload) is tuple else value_220._payload[2].get())
                if value_221 is None:
                    raise PortableFault(1, None)
                value_222 = value_221._value if not value_221._state else value_221.get()
                value_223 = (value_222._fields[0].get() if value_222._addressed & (1 << 0) else value_222._fields[0])
                if value_215 is not None:
                    raise value_215
                value_216._cell(1).value = value_223
                value_224 = None
                try:
                    value_226 = local_t2p_l44_98e87f3811_184
                    if value_226 is None:
                        raise PortableFault(1, None)
                    value_227 = value_226._value if not value_226._state else value_226.get()
                    value_225 = value_227
                except PortableFault as value_228:
                    value_224 = value_228
                    value_225 = None
                value_229 = local_t2p_l38_1ba6fabe56_93
                if value_229.tag != 3:
                    raise PortableFault(1, None)
                value_230 = (value_229._payload[2] if type(value_229._payload) is tuple else value_229._payload[2].get())
                if value_230 is None:
                    raise PortableFault(1, None)
                value_231 = value_230._value if not value_230._state else value_230.get()
                value_232 = (value_231._fields[1].get() if value_231._addressed & (1 << 1) else value_231._fields[1])
                if value_224 is not None:
                    raise value_224
                value_225._cell(2).value = value_232
                value_233 = local_t2p_l44_98e87f3811_184
                if value_233 is None:
                    raise PortableFault(1, None)
                value_234 = value_233._value if not value_233._state else value_233.get()
                value_235 = (value_234._fields[2].get() if value_234._addressed & (1 << 2) else value_234._fields[2])
                if value_235:
                    local_t2p_l45_43479e4ff3_235 = 0.0
                    while True:
                        value_237 = local_t2p_l45_43479e4ff3_235
                        value_238 = local_t2p_l44_98e87f3811_184
                        if value_238 is None:
                            raise PortableFault(1, None)
                        value_239 = value_238._value if not value_238._state else value_238.get()
                        value_240 = (value_239._fields[1].get() if value_239._addressed & (1 << 1) else value_239._fields[1])
                        value_241 = value_237 < value_240
                        value_242 = value_241
                        if value_241:
                            value_243 = local_t2p_l33_2273933e52_0
                            if value_243 is None:
                                raise PortableFault(1, None)
                            value_244 = value_243._value if not value_243._state else value_243.get()
                            value_245 = (value_244._fields[3].get() if value_244._addressed & (1 << 3) else value_244._fields[3])
                            value_246 = not (value_245)
                            value_242 = value_246
                        value_247 = value_242
                        if not value_247:
                            break
                        try:
                            value_248 = local_t2p_l45_43479e4ff3_235
                            value_249 = local_t2p_l38_1ba6fabe56_93
                            if value_249.tag != 3:
                                raise PortableFault(1, None)
                            value_250 = (value_249._payload[0] if type(value_249._payload) is tuple else value_249._payload[0].get())
                            if value_250 is None:
                                raise PortableFault(1, None)
                            value_251 = value_250._value if not value_250._state else value_250.get()
                            value_252 = len(value_251.cells)
                            value_253 = int(value_252) & ((1 << 64) - 1)
                            value_254 = float(value_253)
                            value_255 = value_248 < value_254
                            value_256 = value_255
                            if value_255:
                                value_257 = local_t2p_l38_1ba6fabe56_93
                                if value_257.tag != 3:
                                    raise PortableFault(1, None)
                                value_258 = (value_257._payload[1] if type(value_257._payload) is tuple else value_257._payload[1].get())
                                if value_258 is None:
                                    raise PortableFault(1, None)
                                value_259 = value_258._value if not value_258._state else value_258.get()
                                value_260 = local_t2p_l45_43479e4ff3_235
                                value_261 = value_260
                                if math.isnan(value_261):
                                    value_261 = 0
                                elif math.isinf(value_261):
                                    value_261 = ((1 << 64) - 1) if value_261 > 0 else 0
                                else:
                                    value_261 = int(value_261)
                                value_262 = int(value_261) & ((1 << 64) - 1)
                                if value_262 < 0 or value_262 >= len(value_259.cells):
                                    raise PortableFault(1, None)
                                value_263 = value_259.cells[value_262]
                                value_263 = value_263._value if not value_263._state else value_263.get()
                                value_256 = value_263
                            if value_256:
                                value_264 = local_t2p_l38_1ba6fabe56_93
                                if value_264.tag != 3:
                                    raise PortableFault(1, None)
                                value_265 = (value_264._payload[0] if type(value_264._payload) is tuple else value_264._payload[0].get())
                                if value_265 is None:
                                    raise PortableFault(1, None)
                                value_266 = value_265._value if not value_265._state else value_265.get()
                                value_267 = local_t2p_l45_43479e4ff3_235
                                value_268 = value_267
                                if math.isnan(value_268):
                                    value_268 = 0
                                elif math.isinf(value_268):
                                    value_268 = ((1 << 64) - 1) if value_268 > 0 else 0
                                else:
                                    value_268 = int(value_268)
                                value_269 = int(value_268) & ((1 << 64) - 1)
                                if value_269 < 0 or value_269 >= len(value_266.cells):
                                    raise PortableFault(1, None)
                                value_270 = value_266.cells[value_269]
                                value_270 = value_270._value if not value_270._state else value_270.get()
                                local_t2p_l46_1d7e83e9bb_270 = value_270
                                value_272 = local_t2p_l44_98e87f3811_184
                                if value_272 is None:
                                    raise PortableFault(1, None)
                                value_273 = value_272._value if not value_272._state else value_272.get()
                                value_274 = (value_273._fields[3].get() if value_273._addressed & (1 << 3) else value_273._fields[3])
                                if value_274 is None:
                                    raise PortableFault(1, None)
                                value_275 = value_274._value if not value_274._state else value_274.get()
                                def value_276():
                                    nonlocal local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l37_91a9f6584d_83, local_t2p_l39_f5e4bdac94_160, local_t2p_l40_8779ef86a9_161, local_t2p_l45_43479e4ff3_235
                                    value_277 = local_t2p_l45_43479e4ff3_235
                                    local_t2p_l47_e24738c294_277 = value_277
                                    value_279 = local_t2p_l47_e24738c294_277
                                    value_280 = value_279 == 0.0
                                    if value_280:
                                        value_281 = "0"
                                    else:
                                        value_282 = local_t2p_l47_e24738c294_277
                                        value_283 = _t2p_float_text(value_282, 64, "Decimal")
                                        value_281 = value_283
                                    value_284 = value_281
                                    return value_284
                                value_285 = value_276()
                                value_286 = "" + value_285
                                value_287 = value_275.capacity
                                try:
                                    value_275.cells.append(_Cell(value_286))
                                    value_288 = len(value_275.cells)
                                    value_275.capacity = value_287 if value_288 <= value_287 else max(value_288, max(1, value_287 * 2))
                                    if value_275.capacity != value_287:
                                        value_275.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                                value_289 = local_t2p_l44_98e87f3811_184
                                if value_289 is None:
                                    raise PortableFault(1, None)
                                value_290 = value_289._value if not value_289._state else value_289.get()
                                value_291 = (value_290._fields[4].get() if value_290._addressed & (1 << 4) else value_290._fields[4])
                                if value_291 is None:
                                    raise PortableFault(1, None)
                                value_292 = value_291._value if not value_291._state else value_291.get()
                                value_293 = local_t2p_l33_2273933e52_0
                                value_294 = local_t2p_l46_1d7e83e9bb_270
                                value_295 = fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2(state, value_293, value_294, True)
                                value_296 = value_292.capacity
                                try:
                                    value_292.cells.append(_Cell(value_295))
                                    value_297 = len(value_292.cells)
                                    value_292.capacity = value_296 if value_297 <= value_296 else max(value_297, max(1, value_296 * 2))
                                    if value_292.capacity != value_296:
                                        value_292.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            else:
                                pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_298 = local_t2p_l45_43479e4ff3_235
                            value_299 = value_298 + 1.0
                            local_t2p_l45_43479e4ff3_235 = value_299
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_300 = local_t2p_l33_2273933e52_0
                    if value_300 is None:
                        raise PortableFault(1, None)
                    value_301 = value_300._value if not value_300._state else value_300.get()
                    value_302 = (value_301._fields[3].get() if value_301._addressed & (1 << 3) else value_301._fields[3])
                    value_303 = not (value_302)
                    if value_303:
                        value_304 = local_t2p_l33_2273933e52_0
                        value_305 = local_t2p_l34_ff37ecc8ca_1
                        value_306 = local_t2p_l44_98e87f3811_184
                        value_307 = fn_t2p_rt_message_clone_ts_properties_3782__47ac141309(state, value_304, value_305, value_306, False, True)
                    else:
                        pass
                else:
                    value_308 = local_t2p_l33_2273933e52_0
                    value_309 = local_t2p_l34_ff37ecc8ca_1
                    value_310 = local_t2p_l44_98e87f3811_184
                    value_311 = fn_t2p_rt_message_clone_ts_properties_3782__47ac141309(state, value_308, value_309, value_310, True, True)
            else:
                value_312 = local_t2p_l38_1ba6fabe56_93
                value_313 = _storage._read_tag_f170232bf178d6(value_312, None)
                value_314 = value_313 == 17
                if value_314:
                    value_315 = local_t2p_l33_2273933e52_0
                    value_316 = local_t2p_l38_1ba6fabe56_93
                    if value_316.tag != 17:
                        raise PortableFault(1, None)
                    value_317 = (value_316._payload[0] if type(value_316._payload) is tuple else value_316._payload[0].get())
                    value_318 = local_t2p_l44_98e87f3811_184
                    value_319 = fn_t2p_rt_message_clone_ts_writeEntries_435_2e07c5906f(state, value_315, value_317, value_318, True, True)
                else:
                    value_320 = local_t2p_l38_1ba6fabe56_93
                    value_321 = _storage._read_tag_f170232bf178d6(value_320, None)
                    value_322 = value_321 == 18
                    if value_322:
                        value_323 = local_t2p_l33_2273933e52_0
                        value_324 = local_t2p_l38_1ba6fabe56_93
                        if value_324.tag != 18:
                            raise PortableFault(1, None)
                        value_325 = (value_324._payload[0] if type(value_324._payload) is tuple else value_324._payload[0].get())
                        value_326 = local_t2p_l44_98e87f3811_184
                        value_327 = fn_t2p_rt_message_clone_ts_writeEntries_435_2e07c5906f(state, value_323, value_325, value_326, False, True)
                    else:
                        pass
        value_328 = local_t2p_l39_f5e4bdac94_160
        value_329 = value_328
        value_330 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(6, (value_329,))
        return value_330
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_message_clone_ts_jsMessageWrite_8_ef7bdcafe0(state, local_t2p_l48_6e13c3f6c3_0, _by_value=False):
    "Generated function: fn_t2p_rt_message_clone_ts_jsMessageWrite_8_ef7bdcafe0"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_0 = local_t2p_l48_6e13c3f6c3_0._value if not local_t2p_l48_6e13c3f6c3_0._state else local_t2p_l48_6e13c3f6c3_0.get()
    try:
        value_2 = _WeakMap(state._heap)
        value_3 = _Vector([], 0)
        local_t2p_l49_dfa465f779_3 = _Cell(value_3)
        value_5 = local_t2p_l49_dfa465f779_3
        value_6 = value_5
        value_7 = _Vector([], 0)
        local_t2p_l50_a93244f920_7 = _Cell(value_7)
        value_9 = local_t2p_l50_a93244f920_7
        value_10 = value_9
        value_11 = Type_t2p_rt_message_clone_ts_Writer_1589____d00aec6200(value_2, value_6, value_10, False, "")
        local_t2p_l51_495981ac44_11 = _Cell(value_11)
        value_13 = local_t2p_l51_495981ac44_11
        value_14 = value_13
        local_t2p_l52_4223434bf1_14 = value_14
        value_16 = local_t2p_l52_4223434bf1_14
        value_17 = local_t2p_l48_6e13c3f6c3_0
        value_18 = fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2(state, value_16, value_17, True)
        local_t2p_l53_5fc9cb59f5_18 = value_18
        value_20 = local_t2p_l52_4223434bf1_14
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
        if value_22:
            value_23 = local_t2p_l52_4223434bf1_14
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[4].get() if value_24._addressed & (1 << 4) else value_24._fields[4])
            value_26 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0
            value_27 = _Vector([], 0)
            local_t2p_l54_0591951947_27 = _Cell(value_27)
            value_29 = local_t2p_l54_0591951947_27
            value_30 = value_29
            value_31 = Type_t2p_rt_message_clone_ts_JsMessageSnapsho_168a01fca2(value_26, value_30)
            local_t2p_l55_88de113ff7_31 = _Cell(value_31)
            value_33 = local_t2p_l55_88de113ff7_31
            value_34 = value_33
            value_35 = Type_t2p_rt_message_clone_ts_JsMessageWriteRe_860a985056(False, value_34, value_25)
            local_t2p_l56_3eec12e389_35 = _Cell(value_35)
            value_37 = local_t2p_l56_3eec12e389_35
            value_38 = value_37
            return value_38
        else:
            pass
        value_39 = local_t2p_l53_5fc9cb59f5_18
        value_40 = local_t2p_l52_4223434bf1_14
        if value_40 is None:
            raise PortableFault(1, None)
        value_41 = value_40._value if not value_40._state else value_40.get()
        value_42 = (value_41._fields[2].get() if value_41._addressed & (1 << 2) else value_41._fields[2])
        value_43 = Type_t2p_rt_message_clone_ts_JsMessageSnapsho_168a01fca2(value_39, value_42)
        local_t2p_l57_b6d032597d_43 = _Cell(value_43)
        value_45 = local_t2p_l57_b6d032597d_43
        value_46 = value_45
        value_47 = Type_t2p_rt_message_clone_ts_JsMessageWriteRe_860a985056(True, value_46, "")
        local_t2p_l58_6c79e4146d_47 = _Cell(value_47)
        value_49 = local_t2p_l58_6c79e4146d_47
        value_50 = value_49
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b = False
def fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, _by_value=False):
    "Generated function: fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
        local_t2p_l60_9f8a8b22eb_1 = local_t2p_l60_9f8a8b22eb_1._value if not local_t2p_l60_9f8a8b22eb_1._state else local_t2p_l60_9f8a8b22eb_1.get()
    global _linked_fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b = True
    try:
        value_3 = local_t2p_l59_1390630493_0
        value_4 = value_3.tag
        value_5 = value_4 == 6
        if value_5:
            value_6 = local_t2p_l60_9f8a8b22eb_1
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = local_t2p_l59_1390630493_0
            if value_8.tag != 6:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            value_10 = value_9
            if math.isnan(value_10):
                value_10 = 0
            elif math.isinf(value_10):
                value_10 = ((1 << 64) - 1) if value_10 > 0 else 0
            else:
                value_10 = int(value_10)
            value_11 = int(value_10) & ((1 << 64) - 1)
            if value_11 < 0 or value_11 >= len(value_7.cells):
                raise PortableFault(1, None)
            value_12 = value_7.cells[value_11]
            value_12 = value_12._value if not value_12._state else value_12.get()
            return value_12
        else:
            pass
        value_13 = local_t2p_l59_1390630493_0
        value_14 = value_13.tag
        value_15 = value_14 == 0
        if value_15:
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_16
        else:
            pass
        value_17 = local_t2p_l59_1390630493_0
        value_18 = value_17.tag
        value_19 = value_18 == 1
        if value_19:
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            return value_20
        else:
            pass
        value_21 = local_t2p_l59_1390630493_0
        value_22 = value_21.tag
        value_23 = value_22 == 2
        if value_23:
            value_24 = local_t2p_l59_1390630493_0
            if value_24.tag != 2:
                raise PortableFault(1, None)
            value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
            value_26 = value_25
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
            return value_27
        else:
            pass
        value_28 = local_t2p_l59_1390630493_0
        value_29 = value_28.tag
        value_30 = value_29 == 3
        if value_30:
            value_31 = local_t2p_l59_1390630493_0
            if value_31.tag != 3:
                raise PortableFault(1, None)
            value_32 = (value_31._payload[0] if type(value_31._payload) is tuple else value_31._payload[0].get())
            value_33 = value_32
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_33,))
            return value_34
        else:
            pass
        value_35 = local_t2p_l59_1390630493_0
        value_36 = value_35.tag
        value_37 = value_36 == 5
        if value_37:
            value_38 = local_t2p_l59_1390630493_0
            if value_38.tag != 5:
                raise PortableFault(1, None)
            value_39 = (value_38._payload[0] if type(value_38._payload) is tuple else value_38._payload[0].get())
            value_40 = value_39
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(5, (value_40,))
            return value_41
        else:
            pass
        value_42 = local_t2p_l59_1390630493_0
        if value_42.tag != 4:
            raise PortableFault(1, None)
        value_43 = (value_42._payload[0] if type(value_42._payload) is tuple else value_42._payload[0].get())
        value_44 = value_43
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        return value_45
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_message_clone_ts_readEntries_9782_8df740f961(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_message_clone_ts_readEntries_9782_8df740f961"
    if not _by_value:
        local_t2p_l61_2f58a2b6a6_0 = local_t2p_l61_2f58a2b6a6_0._value if not local_t2p_l61_2f58a2b6a6_0._state else local_t2p_l61_2f58a2b6a6_0.get()
        local_t2p_l62_b3013a9588_1 = local_t2p_l62_b3013a9588_1._value if not local_t2p_l62_b3013a9588_1._state else local_t2p_l62_b3013a9588_1.get()
        local_t2p_l63_db453540ac_2 = local_t2p_l63_db453540ac_2._value if not local_t2p_l63_db453540ac_2._state else local_t2p_l63_db453540ac_2.get()
        local_t2p_l64_adcd6ff785_3 = local_t2p_l64_adcd6ff785_3._value if not local_t2p_l64_adcd6ff785_3._state else local_t2p_l64_adcd6ff785_3.get()
    try:
        value_5 = local_t2p_l64_adcd6ff785_3
        if value_5:
            value_6 = 2.0
        else:
            value_6 = 1.0
        local_t2p_l65_f9c133897b_6 = value_6
        local_t2p_l66_5e235f308e_7 = 0.0
        while True:
            value_9 = local_t2p_l66_5e235f308e_7
            value_10 = local_t2p_l62_b3013a9588_1
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_9 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l62_b3013a9588_1
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[4].get() if value_20._addressed & (1 << 4) else value_20._fields[4])
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l66_5e235f308e_7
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
                value_27 = local_t2p_l63_db453540ac_2
                value_28 = fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b(state, value_26, value_27, True)
                local_t2p_l67_c324e1f797_28 = value_28
                value_30 = local_t2p_l61_2f58a2b6a6_0
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = local_t2p_l67_c324e1f797_28
                value_35 = value_33.capacity
                try:
                    value_33.cells.append(_Cell(value_34))
                    value_36 = len(value_33.cells)
                    value_33.capacity = value_35 if value_36 <= value_35 else max(value_36, max(1, value_35 * 2))
                    if value_33.capacity != value_35:
                        value_33.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_37 = local_t2p_l61_2f58a2b6a6_0
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = local_t2p_l64_adcd6ff785_3
                if value_41:
                    value_43 = local_t2p_l62_b3013a9588_1
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43._value if not value_43._state else value_43.get()
                    value_45 = (value_44._fields[4].get() if value_44._addressed & (1 << 4) else value_44._fields[4])
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45._value if not value_45._state else value_45.get()
                    value_47 = local_t2p_l66_5e235f308e_7
                    value_48 = value_47 + 1.0
                    value_49 = value_48
                    if math.isnan(value_49):
                        value_49 = 0
                    elif math.isinf(value_49):
                        value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                    else:
                        value_49 = int(value_49)
                    value_50 = int(value_49) & ((1 << 64) - 1)
                    if value_50 < 0 or value_50 >= len(value_46.cells):
                        raise PortableFault(1, None)
                    value_51 = value_46.cells[value_50]
                    value_51 = value_51._value if not value_51._state else value_51.get()
                    value_52 = local_t2p_l63_db453540ac_2
                    value_53 = fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b(state, value_51, value_52, True)
                    value_42 = value_53
                else:
                    value_54 = local_t2p_l67_c324e1f797_28
                    value_42 = value_54
                value_55 = value_40.capacity
                try:
                    value_40.cells.append(_Cell(value_42))
                    value_56 = len(value_40.cells)
                    value_40.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
                    if value_40.capacity != value_55:
                        value_40.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_57 = local_t2p_l61_2f58a2b6a6_0
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57._value if not value_57._state else value_57.get()
                value_59 = (value_58._fields[2].get() if value_58._addressed & (1 << 2) else value_58._fields[2])
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = value_60.capacity
                try:
                    value_60.cells.append(_Cell(True))
                    value_62 = len(value_60.cells)
                    value_60.capacity = value_61 if value_62 <= value_61 else max(value_62, max(1, value_61 * 2))
                    if value_60.capacity != value_61:
                        value_60.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_63 = None
                try:
                    value_65 = local_t2p_l61_2f58a2b6a6_0
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65._value if not value_65._state else value_65.get()
                    value_64 = value_66
                except PortableFault as value_67:
                    value_63 = value_67
                    value_64 = None
                value_68 = local_t2p_l61_2f58a2b6a6_0
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68._value if not value_68._state else value_68.get()
                value_70 = (value_69._fields[3].get() if value_69._addressed & (1 << 3) else value_69._fields[3])
                value_71 = value_70 + 1.0
                if value_63 is not None:
                    raise value_63
                value_64._cell(3).value = value_71
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_72 = local_t2p_l66_5e235f308e_7
                value_73 = local_t2p_l65_f9c133897b_6
                value_74 = value_72 + value_73
                local_t2p_l66_5e235f308e_7 = value_74
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6 = False
def fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6(state, local_t2p_l68_7c1e8a52bd_0, _by_value=False):
    "Generated function: fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6"
    if not _by_value:
        local_t2p_l68_7c1e8a52bd_0 = local_t2p_l68_7c1e8a52bd_0._value if not local_t2p_l68_7c1e8a52bd_0._state else local_t2p_l68_7c1e8a52bd_0.get()
    global _linked_fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6 = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l69_b7c6e616fa_2 = _Cell(value_2)
        value_4 = local_t2p_l69_b7c6e616fa_2
        value_5 = value_4
        local_t2p_l70_df915044d4_5 = value_5
        local_t2p_l71_410ee583b3_6 = 0.0
        while True:
            value_8 = local_t2p_l71_410ee583b3_6
            value_9 = local_t2p_l68_7c1e8a52bd_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = len(value_12.cells)
            value_14 = int(value_13) & ((1 << 64) - 1)
            value_15 = float(value_14)
            value_16 = value_8 < value_15
            value_17 = value_16
            if not value_17:
                break
            try:
                value_18 = local_t2p_l68_7c1e8a52bd_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l71_410ee583b3_6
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
                local_t2p_l72_8a8b358134_25 = value_25
                value_27 = local_t2p_l72_8a8b358134_25
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                value_30 = value_29 == "array"
                if value_30:
                    value_31 = local_t2p_l72_8a8b358134_25
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                    local_t2p_l73_0c46b7f83c_33 = value_33
                    local_t2p_l74_dfd2936577_34 = 0.0
                    while True:
                        value_36 = local_t2p_l74_dfd2936577_34
                        value_37 = local_t2p_l72_8a8b358134_25
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37._value if not value_37._state else value_37.get()
                        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                        value_40 = value_36 < value_39
                        value_41 = value_40
                        if value_40:
                            value_42 = local_t2p_l73_0c46b7f83c_33
                            value_41 = value_42
                        value_43 = value_41
                        if not value_43:
                            break
                        try:
                            value_44 = local_t2p_l74_dfd2936577_34
                            value_45 = local_t2p_l72_8a8b358134_25
                            if value_45 is None:
                                raise PortableFault(1, None)
                            value_46 = value_45._value if not value_45._state else value_45.get()
                            value_47 = (value_46._fields[3].get() if value_46._addressed & (1 << 3) else value_46._fields[3])
                            if value_47 is None:
                                raise PortableFault(1, None)
                            value_48 = value_47._value if not value_47._state else value_47.get()
                            value_49 = len(value_48.cells)
                            value_50 = int(value_49) & ((1 << 64) - 1)
                            value_51 = float(value_50)
                            value_52 = value_44 >= value_51
                            value_53 = value_52
                            if not value_52:
                                value_54 = local_t2p_l72_8a8b358134_25
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54._value if not value_54._state else value_54.get()
                                value_56 = (value_55._fields[3].get() if value_55._addressed & (1 << 3) else value_55._fields[3])
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56._value if not value_56._state else value_56.get()
                                value_58 = local_t2p_l74_dfd2936577_34
                                value_59 = value_58
                                if math.isnan(value_59):
                                    value_59 = 0
                                elif math.isinf(value_59):
                                    value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                else:
                                    value_59 = int(value_59)
                                value_60 = int(value_59) & ((1 << 64) - 1)
                                if value_60 < 0 or value_60 >= len(value_57.cells):
                                    raise PortableFault(1, None)
                                value_61 = value_57.cells[value_60]
                                value_61 = value_61._value if not value_61._state else value_61.get()
                                def value_62():
                                    nonlocal local_t2p_l68_7c1e8a52bd_0, local_t2p_l71_410ee583b3_6, local_t2p_l73_0c46b7f83c_33, local_t2p_l74_dfd2936577_34
                                    value_63 = local_t2p_l74_dfd2936577_34
                                    local_t2p_l75_8904cfc5f1_63 = value_63
                                    value_65 = local_t2p_l75_8904cfc5f1_63
                                    value_66 = value_65 == 0.0
                                    if value_66:
                                        value_67 = "0"
                                    else:
                                        value_68 = local_t2p_l75_8904cfc5f1_63
                                        value_69 = _t2p_float_text(value_68, 64, "Decimal")
                                        value_67 = value_69
                                    value_70 = value_67
                                    return value_70
                                value_71 = value_62()
                                value_72 = "" + value_71
                                value_73 = value_61 != value_72
                                value_53 = value_73
                            if value_53:
                                def value_74():
                                    nonlocal local_t2p_l68_7c1e8a52bd_0, local_t2p_l71_410ee583b3_6, local_t2p_l73_0c46b7f83c_33, local_t2p_l74_dfd2936577_34
                                    local_t2p_l73_0c46b7f83c_33 = False
                                value_74()
                            else:
                                pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_75 = local_t2p_l74_dfd2936577_34
                            value_76 = value_75 + 1.0
                            local_t2p_l74_dfd2936577_34 = value_76
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_77 = local_t2p_l73_0c46b7f83c_33
                    if value_77:
                        value_78 = _Vector([], 0)
                        local_t2p_l76_7abea40ec6_78 = _Cell(value_78)
                        value_80 = local_t2p_l76_7abea40ec6_78
                        value_81 = value_80
                        local_t2p_l77_93acd82ba8_81 = value_81
                        local_t2p_l78_74f2c69a00_82 = 0.0
                        while True:
                            value_84 = local_t2p_l78_74f2c69a00_82
                            value_85 = local_t2p_l72_8a8b358134_25
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85._value if not value_85._state else value_85.get()
                            value_87 = (value_86._fields[1].get() if value_86._addressed & (1 << 1) else value_86._fields[1])
                            value_88 = value_84 < value_87
                            value_89 = value_88
                            if not value_89:
                                break
                            try:
                                def value_90():
                                    nonlocal local_t2p_l68_7c1e8a52bd_0, local_t2p_l71_410ee583b3_6, local_t2p_l73_0c46b7f83c_33, local_t2p_l78_74f2c69a00_82
                                    value_91 = local_t2p_l77_93acd82ba8_81
                                    if value_91 is None:
                                        raise PortableFault(1, None)
                                    value_92 = value_91._value if not value_91._state else value_91.get()
                                    value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_94 = value_92.capacity
                                    try:
                                        value_92.cells.append(_Cell(value_93))
                                        value_95 = len(value_92.cells)
                                        value_92.capacity = value_94 if value_95 <= value_94 else max(value_95, max(1, value_94 * 2))
                                        if value_92.capacity != value_94:
                                            value_92.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                value_90()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                def value_96():
                                    nonlocal local_t2p_l68_7c1e8a52bd_0, local_t2p_l71_410ee583b3_6, local_t2p_l73_0c46b7f83c_33, local_t2p_l78_74f2c69a00_82
                                    value_97 = local_t2p_l78_74f2c69a00_82
                                    value_98 = value_97 + 1.0
                                    local_t2p_l78_74f2c69a00_82 = value_98
                                value_96()
                            except _Continue:
                                continue
                            except _Break:
                                break
                        value_99 = local_t2p_l70_df915044d4_5
                        if value_99 is None:
                            raise PortableFault(1, None)
                        value_100 = value_99._value if not value_99._state else value_99.get()
                        value_101 = local_t2p_l77_93acd82ba8_81
                        value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_101, True)
                        value_103 = value_100.capacity
                        try:
                            value_100.cells.append(_Cell(value_102))
                            value_104 = len(value_100.cells)
                            value_100.capacity = value_103 if value_104 <= value_103 else max(value_104, max(1, value_103 * 2))
                            if value_100.capacity != value_103:
                                value_100.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        value_105 = local_t2p_l70_df915044d4_5
                        if value_105 is None:
                            raise PortableFault(1, None)
                        value_106 = value_105._value if not value_105._state else value_105.get()
                        value_107 = local_t2p_l72_8a8b358134_25
                        if value_107 is None:
                            raise PortableFault(1, None)
                        value_108 = value_107._value if not value_107._state else value_107.get()
                        value_109 = (value_108._fields[1].get() if value_108._addressed & (1 << 1) else value_108._fields[1])
                        value_110 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27(state, value_109, True)
                        value_111 = value_106.capacity
                        try:
                            value_106.cells.append(_Cell(value_110))
                            value_112 = len(value_106.cells)
                            value_106.capacity = value_111 if value_112 <= value_111 else max(value_112, max(1, value_111 * 2))
                            if value_106.capacity != value_111:
                                value_106.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                else:
                    value_113 = local_t2p_l72_8a8b358134_25
                    if value_113 is None:
                        raise PortableFault(1, None)
                    value_114 = value_113._value if not value_113._state else value_113.get()
                    value_115 = (value_114._fields[0].get() if value_114._addressed & (1 << 0) else value_114._fields[0])
                    value_116 = value_115 == "map"
                    value_117 = value_116
                    if not value_116:
                        value_118 = local_t2p_l72_8a8b358134_25
                        if value_118 is None:
                            raise PortableFault(1, None)
                        value_119 = value_118._value if not value_118._state else value_118.get()
                        value_120 = (value_119._fields[0].get() if value_119._addressed & (1 << 0) else value_119._fields[0])
                        value_121 = value_120 == "set"
                        value_117 = value_121
                    if value_117:
                        value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_newEntries_303749____42251fbd17(state)
                        local_t2p_l79_e582939d8a_122 = value_122
                        value_124 = local_t2p_l70_df915044d4_5
                        if value_124 is None:
                            raise PortableFault(1, None)
                        value_125 = value_124._value if not value_124._state else value_124.get()
                        value_126 = local_t2p_l72_8a8b358134_25
                        if value_126 is None:
                            raise PortableFault(1, None)
                        value_127 = value_126._value if not value_126._state else value_126.get()
                        value_128 = (value_127._fields[0].get() if value_127._addressed & (1 << 0) else value_127._fields[0])
                        value_129 = value_128 == "map"
                        if value_129:
                            value_131 = state.global_t2p_rt_message_clone_ts_mapPrototype_885_e44c8af49e
                            value_131 = value_131._value if not value_131._state else value_131.get()
                            value_130 = value_131
                        else:
                            value_132 = state.global_t2p_rt_message_clone_ts_setPrototype_890_fe35d4546f
                            value_132 = value_132._value if not value_132._state else value_132.get()
                            value_130 = value_132
                        value_133 = local_t2p_l72_8a8b358134_25
                        if value_133 is None:
                            raise PortableFault(1, None)
                        value_134 = value_133._value if not value_133._state else value_133.get()
                        value_135 = (value_134._fields[0].get() if value_134._addressed & (1 << 0) else value_134._fields[0])
                        value_136 = value_135 == "map"
                        if value_136:
                            value_138 = local_t2p_l79_e582939d8a_122
                            value_139 = value_138
                            value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, (value_139,))
                            value_137 = value_140
                        else:
                            value_141 = local_t2p_l79_e582939d8a_122
                            value_142 = value_141
                            value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(18, (value_142,))
                            value_137 = value_143
                        value_144 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_130, value_137, True)
                        value_145 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_144, True)
                        value_146 = value_125.capacity
                        try:
                            value_125.cells.append(_Cell(value_145))
                            value_147 = len(value_125.cells)
                            value_125.capacity = value_146 if value_147 <= value_146 else max(value_147, max(1, value_146 * 2))
                            if value_125.capacity != value_146:
                                value_125.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        value_148 = local_t2p_l70_df915044d4_5
                        if value_148 is None:
                            raise PortableFault(1, None)
                        value_149 = value_148._value if not value_148._state else value_148.get()
                        value_150 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        value_151 = value_149.capacity
                        try:
                            value_149.cells.append(_Cell(value_150))
                            value_152 = len(value_149.cells)
                            value_149.capacity = value_151 if value_152 <= value_151 else max(value_152, max(1, value_151 * 2))
                            if value_149.capacity != value_151:
                                value_149.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_153 = local_t2p_l71_410ee583b3_6
                value_154 = value_153 + 1.0
                local_t2p_l71_410ee583b3_6 = value_154
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l80_57d75c6e32_154 = 0.0
        while True:
            value_156 = local_t2p_l80_57d75c6e32_154
            value_157 = local_t2p_l68_7c1e8a52bd_0
            if value_157 is None:
                raise PortableFault(1, None)
            value_158 = value_157._value if not value_157._state else value_157.get()
            value_159 = (value_158._fields[1].get() if value_158._addressed & (1 << 1) else value_158._fields[1])
            if value_159 is None:
                raise PortableFault(1, None)
            value_160 = value_159._value if not value_159._state else value_159.get()
            value_161 = len(value_160.cells)
            value_162 = int(value_161) & ((1 << 64) - 1)
            value_163 = float(value_162)
            value_164 = value_156 < value_163
            value_165 = value_164
            if not value_165:
                break
            try:
                value_166 = local_t2p_l68_7c1e8a52bd_0
                if value_166 is None:
                    raise PortableFault(1, None)
                value_167 = value_166._value if not value_166._state else value_166.get()
                value_168 = (value_167._fields[1].get() if value_167._addressed & (1 << 1) else value_167._fields[1])
                if value_168 is None:
                    raise PortableFault(1, None)
                value_169 = value_168._value if not value_168._state else value_168.get()
                value_170 = local_t2p_l80_57d75c6e32_154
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
                local_t2p_l81_ac80d6242e_173 = value_173
                value_175 = local_t2p_l70_df915044d4_5
                if value_175 is None:
                    raise PortableFault(1, None)
                value_176 = value_175._value if not value_175._state else value_175.get()
                value_177 = local_t2p_l80_57d75c6e32_154
                value_178 = value_177
                if math.isnan(value_178):
                    value_178 = 0
                elif math.isinf(value_178):
                    value_178 = ((1 << 64) - 1) if value_178 > 0 else 0
                else:
                    value_178 = int(value_178)
                value_179 = int(value_178) & ((1 << 64) - 1)
                if value_179 < 0 or value_179 >= len(value_176.cells):
                    raise PortableFault(1, None)
                value_180 = value_176.cells[value_179]
                value_180 = value_180._value if not value_180._state else value_180.get()
                local_t2p_l82_620cd159b2_180 = value_180
                value_182 = local_t2p_l82_620cd159b2_180
                value_183 = value_182.tag
                value_184 = value_183 != 7
                if value_184:
                    value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid private message allocation", True)
                    return value_185
                else:
                    pass
                value_186 = local_t2p_l82_620cd159b2_180
                if value_186.tag != 7:
                    raise PortableFault(1, None)
                value_187 = (value_186._payload[0] if type(value_186._payload) is tuple else value_186._payload[0].get())
                if value_187 is None:
                    raise PortableFault(1, None)
                value_188 = value_187._value if not value_187._state else value_187.get()
                value_189 = (value_188._fields[6].get() if value_188._addressed & (1 << 6) else value_188._fields[6])
                value_190 = _storage._copy_f170232bf178d6(value_189, False)
                local_t2p_l83_8862fa430a_190 = value_190
                value_192 = local_t2p_l83_8862fa430a_190
                value_193 = _storage._read_tag_f170232bf178d6(value_192, None)
                value_194 = value_193 == 17
                if value_194:
                    value_195 = local_t2p_l83_8862fa430a_190
                    if value_195.tag != 17:
                        raise PortableFault(1, None)
                    value_196 = (value_195._payload[0] if type(value_195._payload) is tuple else value_195._payload[0].get())
                    value_197 = local_t2p_l81_ac80d6242e_173
                    value_198 = local_t2p_l70_df915044d4_5
                    value_199 = fn_t2p_rt_message_clone_ts_readEntries_9782_8df740f961(state, value_196, value_197, value_198, True, True)
                else:
                    value_200 = local_t2p_l83_8862fa430a_190
                    value_201 = _storage._read_tag_f170232bf178d6(value_200, None)
                    value_202 = value_201 == 18
                    if value_202:
                        value_203 = local_t2p_l83_8862fa430a_190
                        if value_203.tag != 18:
                            raise PortableFault(1, None)
                        value_204 = (value_203._payload[0] if type(value_203._payload) is tuple else value_203._payload[0].get())
                        value_205 = local_t2p_l81_ac80d6242e_173
                        value_206 = local_t2p_l70_df915044d4_5
                        value_207 = fn_t2p_rt_message_clone_ts_readEntries_9782_8df740f961(state, value_204, value_205, value_206, False, True)
                    else:
                        local_t2p_l84_b80febd6a6_207 = 0.0
                        while True:
                            value_209 = local_t2p_l84_b80febd6a6_207
                            value_210 = local_t2p_l81_ac80d6242e_173
                            if value_210 is None:
                                raise PortableFault(1, None)
                            value_211 = value_210._value if not value_210._state else value_210.get()
                            value_212 = (value_211._fields[3].get() if value_211._addressed & (1 << 3) else value_211._fields[3])
                            if value_212 is None:
                                raise PortableFault(1, None)
                            value_213 = value_212._value if not value_212._state else value_212.get()
                            value_214 = len(value_213.cells)
                            value_215 = int(value_214) & ((1 << 64) - 1)
                            value_216 = float(value_215)
                            value_217 = value_209 < value_216
                            value_218 = value_217
                            if not value_218:
                                break
                            try:
                                def value_219():
                                    nonlocal local_t2p_l68_7c1e8a52bd_0, local_t2p_l80_57d75c6e32_154, local_t2p_l84_b80febd6a6_207
                                    value_220 = local_t2p_l81_ac80d6242e_173
                                    if value_220 is None:
                                        raise PortableFault(1, None)
                                    value_221 = value_220._value if not value_220._state else value_220.get()
                                    value_222 = (value_221._fields[4].get() if value_221._addressed & (1 << 4) else value_221._fields[4])
                                    if value_222 is None:
                                        raise PortableFault(1, None)
                                    value_223 = value_222._value if not value_222._state else value_222.get()
                                    value_224 = local_t2p_l84_b80febd6a6_207
                                    value_225 = value_224
                                    if math.isnan(value_225):
                                        value_225 = 0
                                    elif math.isinf(value_225):
                                        value_225 = ((1 << 64) - 1) if value_225 > 0 else 0
                                    else:
                                        value_225 = int(value_225)
                                    value_226 = int(value_225) & ((1 << 64) - 1)
                                    if value_226 < 0 or value_226 >= len(value_223.cells):
                                        raise PortableFault(1, None)
                                    value_227 = value_223.cells[value_226]
                                    value_227 = value_227._value if not value_227._state else value_227.get()
                                    value_228 = local_t2p_l70_df915044d4_5
                                    value_229 = fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b(state, value_227, value_228, True)
                                    local_t2p_l85_d19e62c43f_229 = value_229
                                    value_231 = local_t2p_l81_ac80d6242e_173
                                    if value_231 is None:
                                        raise PortableFault(1, None)
                                    value_232 = value_231._value if not value_231._state else value_231.get()
                                    value_233 = (value_232._fields[3].get() if value_232._addressed & (1 << 3) else value_232._fields[3])
                                    if value_233 is None:
                                        raise PortableFault(1, None)
                                    value_234 = value_233._value if not value_233._state else value_233.get()
                                    value_235 = local_t2p_l84_b80febd6a6_207
                                    value_236 = value_235
                                    if math.isnan(value_236):
                                        value_236 = 0
                                    elif math.isinf(value_236):
                                        value_236 = ((1 << 64) - 1) if value_236 > 0 else 0
                                    else:
                                        value_236 = int(value_236)
                                    value_237 = int(value_236) & ((1 << 64) - 1)
                                    if value_237 < 0 or value_237 >= len(value_234.cells):
                                        raise PortableFault(1, None)
                                    value_238 = value_234.cells[value_237]
                                    value_238 = value_238._value if not value_238._state else value_238.get()
                                    value_239 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_238, True)
                                    local_t2p_l86_e42fdd540d_239 = value_239
                                    value_241 = local_t2p_l83_8862fa430a_190
                                    value_242 = _storage._read_tag_f170232bf178d6(value_241, None)
                                    value_243 = value_242 == 3
                                    value_244 = value_243
                                    if value_243:
                                        value_245 = local_t2p_l86_e42fdd540d_239
                                        value_246 = value_245 >= 0.0
                                        value_244 = value_246
                                    if value_244:
                                        value_247 = local_t2p_l82_620cd159b2_180
                                        value_248 = local_t2p_l81_ac80d6242e_173
                                        if value_248 is None:
                                            raise PortableFault(1, None)
                                        value_249 = value_248._value if not value_248._state else value_248.get()
                                        value_250 = (value_249._fields[3].get() if value_249._addressed & (1 << 3) else value_249._fields[3])
                                        if value_250 is None:
                                            raise PortableFault(1, None)
                                        value_251 = value_250._value if not value_250._state else value_250.get()
                                        value_252 = local_t2p_l84_b80febd6a6_207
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
                                        value_256 = local_t2p_l85_d19e62c43f_229
                                        value_257 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_247, value_255, value_256, True)
                                    else:
                                        value_258 = local_t2p_l82_620cd159b2_180
                                        if value_258.tag != 7:
                                            raise PortableFault(1, None)
                                        value_259 = (value_258._payload[0] if type(value_258._payload) is tuple else value_258._payload[0].get())
                                        value_260 = local_t2p_l81_ac80d6242e_173
                                        if value_260 is None:
                                            raise PortableFault(1, None)
                                        value_261 = value_260._value if not value_260._state else value_260.get()
                                        value_262 = (value_261._fields[3].get() if value_261._addressed & (1 << 3) else value_261._fields[3])
                                        if value_262 is None:
                                            raise PortableFault(1, None)
                                        value_263 = value_262._value if not value_262._state else value_262.get()
                                        value_264 = local_t2p_l84_b80febd6a6_207
                                        value_265 = value_264
                                        if math.isnan(value_265):
                                            value_265 = 0
                                        elif math.isinf(value_265):
                                            value_265 = ((1 << 64) - 1) if value_265 > 0 else 0
                                        else:
                                            value_265 = int(value_265)
                                        value_266 = int(value_265) & ((1 << 64) - 1)
                                        if value_266 < 0 or value_266 >= len(value_263.cells):
                                            raise PortableFault(1, None)
                                        value_267 = value_263.cells[value_266]
                                        value_267 = value_267._value if not value_267._state else value_267.get()
                                        value_268 = local_t2p_l85_d19e62c43f_229
                                        value_269 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_259, value_267, value_268, True, True, True, True)
                                value_219()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                def value_270():
                                    nonlocal local_t2p_l68_7c1e8a52bd_0, local_t2p_l80_57d75c6e32_154, local_t2p_l84_b80febd6a6_207
                                    value_271 = local_t2p_l84_b80febd6a6_207
                                    value_272 = value_271 + 1.0
                                    local_t2p_l84_b80febd6a6_207 = value_272
                                value_270()
                            except _Continue:
                                continue
                            except _Break:
                                break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_273 = local_t2p_l80_57d75c6e32_154
                value_274 = value_273 + 1.0
                local_t2p_l80_57d75c6e32_154 = value_274
            except _Continue:
                continue
            except _Break:
                break
        value_275 = local_t2p_l68_7c1e8a52bd_0
        if value_275 is None:
            raise PortableFault(1, None)
        value_276 = value_275._value if not value_275._state else value_275.get()
        value_277 = (value_276._fields[0].get() if value_276._addressed & (1 << 0) else value_276._fields[0])
        value_278 = local_t2p_l70_df915044d4_5
        value_279 = fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b(state, value_277, value_278, True)
        return value_279
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_message_clone_ts_mapPrototype_885_50247b3c9a = False
def fn_t2p_rt_message_clone_ts_mapPrototype_885_50247b3c9a(state):
    "Generated function: fn_t2p_rt_message_clone_ts_mapPrototype_885_50247b3c9a"
    global _linked_fn_t2p_rt_message_clone_ts_mapPrototype_885_50247b3c9a, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_message_clone_ts_mapPrototype_885_50247b3c9a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_message_clone_ts_mapPrototype_885_50247b3c9a = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsMapClass_313033____60d4aea09c(state)
        value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1, "prototype", True)
        return value_2
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_message_clone_ts_setPrototype_890_0f204ccd16 = False
def fn_t2p_rt_message_clone_ts_setPrototype_890_0f204ccd16(state):
    "Generated function: fn_t2p_rt_message_clone_ts_setPrototype_890_0f204ccd16"
    global _linked_fn_t2p_rt_message_clone_ts_setPrototype_890_0f204ccd16, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_message_clone_ts_setPrototype_890_0f204ccd16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_message_clone_ts_setPrototype_890_0f204ccd16 = True
    try:
        value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetClass_314148____202b591e49(state)
        value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1, "prototype", True)
        return value_2
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_message_clone_ts_weakMapConstruct_e2c255c933 = False
def fn_t2p_rt_message_clone_ts_weakMapConstruct_e2c255c933(state):
    "Generated function: fn_t2p_rt_message_clone_ts_weakMapConstruct_e2c255c933"
    global _linked_fn_t2p_rt_message_clone_ts_weakMapConstruct_e2c255c933, unit_51fda80c043a
    if not _linked_fn_t2p_rt_message_clone_ts_weakMapConstruct_e2c255c933:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_message_clone_ts_weakMapConstruct_e2c255c933 = True
    try:
        value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_message_clone_ts_weakSetConstruct_4cfe4d9e77 = False
def fn_t2p_rt_message_clone_ts_weakSetConstruct_4cfe4d9e77(state):
    "Generated function: fn_t2p_rt_message_clone_ts_weakSetConstruct_4cfe4d9e77"
    global _linked_fn_t2p_rt_message_clone_ts_weakSetConstruct_4cfe4d9e77, unit_51fda80c043a
    if not _linked_fn_t2p_rt_message_clone_ts_weakSetConstruct_4cfe4d9e77:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_message_clone_ts_weakSetConstruct_4cfe4d9e77 = True
    try:
        value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWeakSetClass_303569____1b6c6d8a11(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_message_clone_ts_weakMapPrototype_a6356b39f4 = False
def fn_t2p_rt_message_clone_ts_weakMapPrototype_a6356b39f4(state):
    "Generated function: fn_t2p_rt_message_clone_ts_weakMapPrototype_a6356b39f4"
    global _linked_fn_t2p_rt_message_clone_ts_weakMapPrototype_a6356b39f4, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_message_clone_ts_weakMapPrototype_a6356b39f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_message_clone_ts_weakMapPrototype_a6356b39f4 = True
    try:
        value_1 = state.global_t2p_rt_message_clone_ts_weakMapConstruct_759e0f06c3
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1, "prototype", True)
        return value_2
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_message_clone_ts_weakSetPrototype_e9a9cf70d5 = False
def fn_t2p_rt_message_clone_ts_weakSetPrototype_e9a9cf70d5(state):
    "Generated function: fn_t2p_rt_message_clone_ts_weakSetPrototype_e9a9cf70d5"
    global _linked_fn_t2p_rt_message_clone_ts_weakSetPrototype_e9a9cf70d5, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_message_clone_ts_weakSetPrototype_e9a9cf70d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_message_clone_ts_weakSetPrototype_e9a9cf70d5 = True
    try:
        value_1 = state.global_t2p_rt_message_clone_ts_weakSetConstruct_8964eccd56
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1, "prototype", True)
        return value_2
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_message_clone_ts_baseToString_917_c7504c99ee = False
def fn_t2p_rt_message_clone_ts_baseToString_917_c7504c99ee(state):
    "Generated function: fn_t2p_rt_message_clone_ts_baseToString_917_c7504c99ee"
    global _linked_fn_t2p_rt_message_clone_ts_baseToString_917_c7504c99ee, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_message_clone_ts_baseToString_917_c7504c99ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_message_clone_ts_baseToString_917_c7504c99ee = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_1, True)
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, "toString", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
