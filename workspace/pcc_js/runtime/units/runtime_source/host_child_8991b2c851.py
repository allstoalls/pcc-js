# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_host_child_ts_HostChildStart_117__86693404ef(_RecordFields):
    "Source record: t2p_u7432705f72745f686f73745f6368696c645f7473_s486f73744368696c6453746172745f313137"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(0)

    @property
    def _slot_message_ab530a13e4(self):
        return self._cell(1)

    @property
    def _slot_child_ddc9e66919(self):
        return self._cell(2)

    @property
    def _slot_pid_ce71df4dc5(self):
        return self._cell(3)

class Type_t2p_rt_host_child_ts_HostChildEvent_202__a21bdc562f(_RecordFields):
    "Source record: t2p_u7432705f72745f686f73745f6368696c645f7473_s486f73744368696c644576656e745f323032"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(0)

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(1)

    @property
    def _slot_exitKind_fc4e4cf662(self):
        return self._cell(2)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(3)

class Type_t2p_rt_host_child_ts_HostChildChannelWri_315d4d5264(_RecordFields):
    "Source record: t2p_u7432705f72745f686f73745f6368696c645f7473_s486f73744368696c644368616e6e656c57726974655f333739"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(0)

    @property
    def _slot_queued_d36be64942(self):
        return self._cell(1)

def fn_t2p_rt_host_child_ts_hostChildStart_1165_a4c9dfb58a(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, local_t2p_l3_4724bf89c3_3, _by_value=False):
    "Generated function: fn_t2p_rt_host_child_ts_hostChildStart_1165_a4c9dfb58a"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
        local_t2p_l2_2f5406a576_2 = local_t2p_l2_2f5406a576_2._value if not local_t2p_l2_2f5406a576_2._state else local_t2p_l2_2f5406a576_2.get()
        local_t2p_l3_4724bf89c3_3 = local_t2p_l3_4724bf89c3_3._value if not local_t2p_l3_4724bf89c3_3._state else local_t2p_l3_4724bf89c3_3.get()
    try:
        value_5 = local_t2p_l0_f2d30b3280_0
        value_6 = local_t2p_l1_135d58562b_1
        if value_6 is None:
            raise PortableFault(1, "t2p: invalid owned child operation")
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = [cell.get() for cell in value_7.cells]
        value_9 = local_t2p_l2_2f5406a576_2
        if value_9 is None:
            raise PortableFault(1, "t2p: invalid owned child operation")
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = [cell.get() for cell in value_10.cells]
        value_12 = local_t2p_l3_4724bf89c3_3
        value_13 = state._native.child_start(value_5, value_8, value_11, value_12)
        value_14 = _Tuple([_Cell(value_13[0]), _Cell(value_13[1]), _Cell(value_13[2]), _Cell(value_13[3])])
        local_t2p_l4_683efe3e44_14 = value_14
        value_16 = local_t2p_l4_683efe3e44_14
        value_17 = value_16.cells[0]
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = local_t2p_l4_683efe3e44_14
        value_19 = value_18.cells[1]
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = local_t2p_l4_683efe3e44_14
        value_21 = value_20.cells[2]
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = float(value_21)
        value_23 = local_t2p_l4_683efe3e44_14
        value_24 = value_23.cells[3]
        value_24 = value_24._value if not value_24._state else value_24.get()
        value_25 = float(value_24)
        value_26 = Type_t2p_rt_host_child_ts_HostChildStart_117__86693404ef(value_17, value_19, value_22, value_25)
        local_t2p_l5_b0cb50bf84_26 = _Cell(value_26)
        value_28 = local_t2p_l5_b0cb50bf84_26
        value_29 = value_28
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_child_ts_hostChildStartChann_3929769826(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3, _by_value=False):
    "Generated function: fn_t2p_rt_host_child_ts_hostChildStartChann_3929769826"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
        local_t2p_l7_cf2c831fd4_1 = local_t2p_l7_cf2c831fd4_1._value if not local_t2p_l7_cf2c831fd4_1._state else local_t2p_l7_cf2c831fd4_1.get()
        local_t2p_l8_73d7c64049_2 = local_t2p_l8_73d7c64049_2._value if not local_t2p_l8_73d7c64049_2._state else local_t2p_l8_73d7c64049_2.get()
        local_t2p_l9_48b1474cb7_3 = local_t2p_l9_48b1474cb7_3._value if not local_t2p_l9_48b1474cb7_3._state else local_t2p_l9_48b1474cb7_3.get()
    try:
        value_5 = local_t2p_l6_67104717c4_0
        value_6 = local_t2p_l7_cf2c831fd4_1
        if value_6 is None:
            raise PortableFault(1, "t2p: invalid owned child operation")
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = [cell.get() for cell in value_7.cells]
        value_9 = local_t2p_l8_73d7c64049_2
        if value_9 is None:
            raise PortableFault(1, "t2p: invalid owned child operation")
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = [cell.get() for cell in value_10.cells]
        value_12 = local_t2p_l9_48b1474cb7_3
        value_13 = state._native.child_start_channel(value_5, value_8, value_11, value_12)
        value_14 = _Tuple([_Cell(value_13[0]), _Cell(value_13[1]), _Cell(value_13[2]), _Cell(value_13[3])])
        local_t2p_l10_bfb1783f2d_14 = value_14
        value_16 = local_t2p_l10_bfb1783f2d_14
        value_17 = value_16.cells[0]
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = local_t2p_l10_bfb1783f2d_14
        value_19 = value_18.cells[1]
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = local_t2p_l10_bfb1783f2d_14
        value_21 = value_20.cells[2]
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = float(value_21)
        value_23 = local_t2p_l10_bfb1783f2d_14
        value_24 = value_23.cells[3]
        value_24 = value_24._value if not value_24._state else value_24.get()
        value_25 = float(value_24)
        value_26 = Type_t2p_rt_host_child_ts_HostChildStart_117__86693404ef(value_17, value_19, value_22, value_25)
        local_t2p_l11_3de17e38ad_26 = _Cell(value_26)
        value_28 = local_t2p_l11_3de17e38ad_26
        value_29 = value_28
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_child_ts_hostChildChannelWri_83fd09c410(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_child_ts_hostChildChannelWri_83fd09c410"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
        local_t2p_l13_7c5e0b83ce_1 = local_t2p_l13_7c5e0b83ce_1._value if not local_t2p_l13_7c5e0b83ce_1._state else local_t2p_l13_7c5e0b83ce_1.get()
    try:
        value_3 = local_t2p_l13_7c5e0b83ce_1
        local_t2p_l14_1e0578a88a_3 = value_3
        value_5 = local_t2p_l12_ce5cecb714_0
        value_6 = value_5
        if math.isnan(value_6):
            value_6 = 0
        elif math.isinf(value_6):
            value_6 = ((1 << 64) - 1) if value_6 > 0 else 0
        else:
            value_6 = int(value_6)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = local_t2p_l14_1e0578a88a_3
        if value_8 is None:
            raise PortableFault(1, "t2p: invalid owned child operation")
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = local_t2p_l14_1e0578a88a_3
        if value_10 is None:
            raise PortableFault(1, "t2p: invalid owned child operation")
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        if 0 < 0 or value_13 < 0 or 0 > len(value_9.cells) or value_13 > len(value_9.cells) - 0:
            raise PortableFault(1, "t2p: invalid owned child operation")
        value_14 = []
        for value_15 in range(0, 0 + value_13):
            value_16 = value_9.cells[value_15]
            value_16 = value_16._value if not value_16._state else value_16.get()
            if not (0 <= value_16 <= 255) or value_16 % 1 != 0:
                raise PortableFault(1, "t2p: invalid owned child operation")
            value_14.append(_Cell(int(value_16)))
        value_17 = _Vector(value_14, len(value_14))
        value_18 = bytes(cell.get() for cell in value_17.cells)
        value_19 = state._native.child_channel_write(value_7, value_18)
        if value_19 is None:
            raise PortableFault(1, "t2p: invalid owned child operation")
        value_20 = _Tuple([_Cell(value_19[0]), _Cell(value_19[1])])
        local_t2p_l15_c11a0aeb31_20 = value_20
        value_22 = local_t2p_l15_c11a0aeb31_20
        value_23 = value_22.cells[0]
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = local_t2p_l15_c11a0aeb31_20
        value_25 = value_24.cells[1]
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = float(value_25)
        value_27 = Type_t2p_rt_host_child_ts_HostChildChannelWri_315d4d5264(value_23, value_26)
        local_t2p_l16_0ee134e0ea_27 = _Cell(value_27)
        value_29 = local_t2p_l16_0ee134e0ea_27
        value_30 = value_29
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_child_ts_hostChildChannelClo_1993150e9e(state, local_t2p_l17_abcbcd630c_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_host_child_ts_hostChildChannelClo_1993150e9e"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
    try:
        value_2 = local_t2p_l17_abcbcd630c_0
        value_3 = value_2
        if math.isnan(value_3):
            value_3 = 0
        elif math.isinf(value_3):
            value_3 = ((1 << 64) - 1) if value_3 > 0 else 0
        else:
            value_3 = int(value_3)
        value_4 = int(value_3) & ((1 << 64) - 1)
        value_5 = state._native.child_channel_close(value_4)
        if value_5 is None:
            raise PortableFault(1, "t2p: invalid owned child operation")
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_child_ts_hostChildPoll_1883__c705d990cc(state, local_t2p_l18_8601e4b9fd_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_child_ts_hostChildPoll_1883__c705d990cc"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_0 = local_t2p_l18_8601e4b9fd_0._value if not local_t2p_l18_8601e4b9fd_0._state else local_t2p_l18_8601e4b9fd_0.get()
    try:
        value_2 = local_t2p_l18_8601e4b9fd_0
        value_3 = value_2
        if math.isnan(value_3):
            value_3 = 0
        elif math.isinf(value_3):
            value_3 = ((1 << 64) - 1) if value_3 > 0 else 0
        else:
            value_3 = int(value_3)
        value_4 = int(value_3) & ((1 << 64) - 1)
        value_5 = state._native.child_poll(value_4)
        if value_5 is None:
            raise PortableFault(1, "t2p: invalid owned child operation")
        value_6 = _Tuple([_Cell(value_5[0]), _Cell(_Vector([_Cell(item) for item in value_5[1]], len(value_5[1]))), _Cell(value_5[2]), _Cell(value_5[3])])
        local_t2p_l19_4c1a73dcb3_6 = value_6
        value_8 = local_t2p_l19_4c1a73dcb3_6
        value_9 = value_8.cells[1]
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = local_t2p_l19_4c1a73dcb3_6
        value_11 = value_10.cells[1]
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        if 0 < 0 or value_13 < 0 or 0 > len(value_9.cells) or value_13 > len(value_9.cells) - 0:
            raise PortableFault(1, "t2p: invalid owned child operation")
        value_14 = []
        for value_15 in range(0, 0 + value_13):
            value_16 = value_9.cells[value_15]
            value_16 = value_16._value if not value_16._state else value_16.get()
            if not (0 <= value_16 <= 255) or value_16 % 1 != 0:
                raise PortableFault(1, "t2p: invalid owned child operation")
            value_14.append(_Cell(float(value_16)))
        value_17 = _Vector(value_14, len(value_14))
        local_t2p_l20_414de710bd_17 = _Cell(value_17)
        value_19 = local_t2p_l19_4c1a73dcb3_6
        value_20 = value_19.cells[0]
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = float(value_20)
        value_22 = local_t2p_l20_414de710bd_17
        value_23 = local_t2p_l19_4c1a73dcb3_6
        value_24 = value_23.cells[2]
        value_24 = value_24._value if not value_24._state else value_24.get()
        value_25 = float(value_24)
        value_26 = local_t2p_l19_4c1a73dcb3_6
        value_27 = value_26.cells[3]
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = float(value_27)
        value_29 = Type_t2p_rt_host_child_ts_HostChildEvent_202__a21bdc562f(value_21, value_22, value_25, value_28)
        local_t2p_l21_5df930dc86_29 = _Cell(value_29)
        value_31 = local_t2p_l21_5df930dc86_29
        value_32 = value_31
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_child_ts_hostChildSignal_198_5ca411426a(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_host_child_ts_hostChildSignal_198_5ca411426a"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
        local_t2p_l23_70c7383ef8_1 = local_t2p_l23_70c7383ef8_1._value if not local_t2p_l23_70c7383ef8_1._state else local_t2p_l23_70c7383ef8_1.get()
    try:
        value_3 = local_t2p_l23_70c7383ef8_1
        if value_3:
            value_4 = local_t2p_l22_ac72df1520_0
            value_5 = value_4
            if math.isnan(value_5):
                value_5 = 0
            elif math.isinf(value_5):
                value_5 = ((1 << 64) - 1) if value_5 > 0 else 0
            else:
                value_5 = int(value_5)
            value_6 = int(value_5) & ((1 << 64) - 1)
            value_7 = state._native.child_signal(value_6, True)
            if value_7 is None:
                raise PortableFault(1, "t2p: invalid owned child operation")
            return value_7
        else:
            pass
        value_8 = local_t2p_l22_ac72df1520_0
        value_9 = value_8
        if math.isnan(value_9):
            value_9 = 0
        elif math.isinf(value_9):
            value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
        else:
            value_9 = int(value_9)
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = state._native.child_signal(value_10, False)
        if value_11 is None:
            raise PortableFault(1, "t2p: invalid owned child operation")
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_child_ts_hostChildRelease_21_5b796974f0(state, local_t2p_l24_80c640f929_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_host_child_ts_hostChildRelease_21_5b796974f0"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
    try:
        value_2 = local_t2p_l24_80c640f929_0
        value_3 = value_2
        if math.isnan(value_3):
            value_3 = 0
        elif math.isinf(value_3):
            value_3 = ((1 << 64) - 1) if value_3 > 0 else 0
        else:
            value_3 = int(value_3)
        value_4 = int(value_3) & ((1 << 64) - 1)
        if not state._native.child_release(value_4):
            raise PortableFault(1, "t2p: invalid owned child operation")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_child_ts_hostChildFinish_222_0b60db28ee(state) -> None:
    "Generated function: fn_t2p_rt_host_child_ts_hostChildFinish_222_0b60db28ee"
    try:
        state._native.child_finish()
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_child_ts_t2p_inert_static_bo_1619a6a1e1(state) -> None:
    "Generated function: fn_t2p_rt_host_child_ts_t2p_inert_static_bo_1619a6a1e1"
    try:
        return None
    except _Return as returned:
        return returned.value
