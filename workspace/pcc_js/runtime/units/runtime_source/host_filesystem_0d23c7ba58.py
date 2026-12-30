# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(_RecordFields):
    "Source record: t2p_u7432705f72745f686f73745f66696c6573797374656d5f7473_s486f737446696c6573797374656d526571756573745f313034"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_low_6c1ff09db3(self):
        return self._cell(0)

    @property
    def _slot_high_6ef7c9b15e(self):
        return self._cell(1)

class Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(_RecordFields):
    "Source record: t2p_u7432705f72745f686f73745f66696c6573797374656d5f7473_s486f737446696c6573797374656d5265706c795f313839"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(0)

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(1)

    @property
    def _slot_message_ab530a13e4(self):
        return self._cell(2)

    @property
    def _slot_count_6c35493a2b(self):
        return self._cell(3)

    @property
    def _slot_stage_c7ff6dcd94(self):
        return self._cell(4)

    @property
    def _slot_closeCode_e3a6ccb43a(self):
        return self._cell(5)

    @property
    def _slot_closeMessage_9aa077465f(self):
        return self._cell(6)

    @property
    def _slot_nativeIdentity_3df4707c14(self):
        return self._cell(7)

    @property
    def _slot_closeIdentity_aee01c7a2b(self):
        return self._cell(8)

class Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(_RecordFields):
    "Source record: t2p_u7432705f72745f686f73745f66696c6573797374656d5f7473_s486f737446696c6573797374656d4f70656e5265706c795f33393639"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10]
        self._addressed = 0

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(0)

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(1)

    @property
    def _slot_message_ab530a13e4(self):
        return self._cell(2)

    @property
    def _slot_count_6c35493a2b(self):
        return self._cell(3)

    @property
    def _slot_stage_c7ff6dcd94(self):
        return self._cell(4)

    @property
    def _slot_closeCode_e3a6ccb43a(self):
        return self._cell(5)

    @property
    def _slot_closeMessage_9aa077465f(self):
        return self._cell(6)

    @property
    def _slot_nativeIdentity_3df4707c14(self):
        return self._cell(7)

    @property
    def _slot_closeIdentity_aee01c7a2b(self):
        return self._cell(8)

    @property
    def _slot_low_6c1ff09db3(self):
        return self._cell(9)

    @property
    def _slot_high_6ef7c9b15e(self):
        return self._cell(10)

class Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(_RecordFields):
    "Source record: t2p_u7432705f72745f686f73745f66696c6573797374656d5f7473_s486f737446696c6573797374656d526561645265706c795f34333032"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9]
        self._addressed = 0

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(0)

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(1)

    @property
    def _slot_message_ab530a13e4(self):
        return self._cell(2)

    @property
    def _slot_count_6c35493a2b(self):
        return self._cell(3)

    @property
    def _slot_stage_c7ff6dcd94(self):
        return self._cell(4)

    @property
    def _slot_closeCode_e3a6ccb43a(self):
        return self._cell(5)

    @property
    def _slot_closeMessage_9aa077465f(self):
        return self._cell(6)

    @property
    def _slot_nativeIdentity_3df4707c14(self):
        return self._cell(7)

    @property
    def _slot_closeIdentity_aee01c7a2b(self):
        return self._cell(8)

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(9)

class Type_t2p_rt_host_filesystem_ts_HostFilesystem_7f9c90d52e(_RecordFields):
    "Source record: t2p_u7432705f72745f686f73745f66696c6573797374656d5f7473_s486f737446696c6573797374656d496e73706563745265706c795f37323435"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9]
        self._addressed = 0

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(0)

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(1)

    @property
    def _slot_message_ab530a13e4(self):
        return self._cell(2)

    @property
    def _slot_count_6c35493a2b(self):
        return self._cell(3)

    @property
    def _slot_stage_c7ff6dcd94(self):
        return self._cell(4)

    @property
    def _slot_closeCode_e3a6ccb43a(self):
        return self._cell(5)

    @property
    def _slot_closeMessage_9aa077465f(self):
        return self._cell(6)

    @property
    def _slot_nativeIdentity_3df4707c14(self):
        return self._cell(7)

    @property
    def _slot_closeIdentity_aee01c7a2b(self):
        return self._cell(8)

    @property
    def _slot_regular_667937c3e7(self):
        return self._cell(9)

class Type_t2p_rt_host_filesystem_ts_HostPathIdenti_df21cb45c5(_RecordFields):
    "Source record: t2p_u7432705f72745f686f73745f66696c6573797374656d5f7473_s486f7374506174684964656e746974795265706c795f3135383234"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14]
        self._addressed = 0

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(0)

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(1)

    @property
    def _slot_message_ab530a13e4(self):
        return self._cell(2)

    @property
    def _slot_count_6c35493a2b(self):
        return self._cell(3)

    @property
    def _slot_stage_c7ff6dcd94(self):
        return self._cell(4)

    @property
    def _slot_closeCode_e3a6ccb43a(self):
        return self._cell(5)

    @property
    def _slot_closeMessage_9aa077465f(self):
        return self._cell(6)

    @property
    def _slot_nativeIdentity_3df4707c14(self):
        return self._cell(7)

    @property
    def _slot_closeIdentity_aee01c7a2b(self):
        return self._cell(8)

    @property
    def _slot_mode_e642b12901(self):
        return self._cell(9)

    @property
    def _slot_deviceLow_cb839a1b57(self):
        return self._cell(10)

    @property
    def _slot_deviceHigh_e806bf58a0(self):
        return self._cell(11)

    @property
    def _slot_inodeLow_6e24672d71(self):
        return self._cell(12)

    @property
    def _slot_inodeHigh_0eac2b1ba0(self):
        return self._cell(13)

    @property
    def _slot_stat_40460da8c8(self):
        return self._cell(14)

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_6118474bb2(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_6118474bb2"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    try:
        value_3 = local_t2p_l0_f2d30b3280_0
        value_4 = local_t2p_l1_135d58562b_1
        value_5 = state._native.filesystem(value_3, value_4.encode('utf-8'), 0, 'Rename', False)
        value_6 = _Tuple([_Cell(value_5[0]), _Cell(value_5[1]), _Cell(value_5[2]), _Cell(value_5[3]), _Cell(value_5[4]), _Cell(value_5[5]), _Cell(value_5[6]), _Cell(value_5[7])])
        local_t2p_l2_2f5406a576_6 = value_6
        value_8 = local_t2p_l2_2f5406a576_6
        value_9 = value_8.cells[0]
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = local_t2p_l2_2f5406a576_6
        value_11 = value_10.cells[1]
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = local_t2p_l2_2f5406a576_6
        value_13 = value_12.cells[2]
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = float(value_13)
        value_15 = local_t2p_l2_2f5406a576_6
        value_16 = value_15.cells[3]
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = local_t2p_l2_2f5406a576_6
        value_18 = value_17.cells[4]
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = local_t2p_l2_2f5406a576_6
        value_20 = value_19.cells[5]
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l2_2f5406a576_6
        value_22 = value_21.cells[6]
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = local_t2p_l2_2f5406a576_6
        value_24 = value_23.cells[7]
        value_24 = value_24._value if not value_24._state else value_24.get()
        value_25 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_9, value_11, value_14, value_16, value_18, value_20, value_22, value_24)
        local_t2p_l3_4724bf89c3_25 = _Cell(value_25)
        value_27 = local_t2p_l3_4724bf89c3_25
        value_28 = value_27
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_8da2f414e7(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_8da2f414e7"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
    try:
        value_3 = local_t2p_l4_683efe3e44_0
        value_4 = local_t2p_l5_b0cb50bf84_1
        value_5 = state._native.filesystem(value_3, value_4.encode('utf-8'), 0, 'Symlink', False)
        value_6 = _Tuple([_Cell(value_5[0]), _Cell(value_5[1]), _Cell(value_5[2]), _Cell(value_5[3]), _Cell(value_5[4]), _Cell(value_5[5]), _Cell(value_5[6]), _Cell(value_5[7])])
        local_t2p_l6_67104717c4_6 = value_6
        value_8 = local_t2p_l6_67104717c4_6
        value_9 = value_8.cells[0]
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = local_t2p_l6_67104717c4_6
        value_11 = value_10.cells[1]
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = local_t2p_l6_67104717c4_6
        value_13 = value_12.cells[2]
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = float(value_13)
        value_15 = local_t2p_l6_67104717c4_6
        value_16 = value_15.cells[3]
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = local_t2p_l6_67104717c4_6
        value_18 = value_17.cells[4]
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = local_t2p_l6_67104717c4_6
        value_20 = value_19.cells[5]
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l6_67104717c4_6
        value_22 = value_21.cells[6]
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = local_t2p_l6_67104717c4_6
        value_24 = value_23.cells[7]
        value_24 = value_24._value if not value_24._state else value_24.get()
        value_25 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_9, value_11, value_14, value_16, value_18, value_20, value_22, value_24)
        local_t2p_l7_cf2c831fd4_25 = _Cell(value_25)
        value_27 = local_t2p_l7_cf2c831fd4_25
        value_28 = value_27
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_e92c8c22b0(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_e92c8c22b0"
    if not _by_value:
        local_t2p_l8_73d7c64049_0 = local_t2p_l8_73d7c64049_0._value if not local_t2p_l8_73d7c64049_0._state else local_t2p_l8_73d7c64049_0.get()
        local_t2p_l9_48b1474cb7_1 = local_t2p_l9_48b1474cb7_1._value if not local_t2p_l9_48b1474cb7_1._state else local_t2p_l9_48b1474cb7_1.get()
    try:
        value_3 = local_t2p_l8_73d7c64049_0
        value_4 = local_t2p_l9_48b1474cb7_1
        value_5 = value_4.encode('utf-8')
        value_6 = state._native.fs_start(value_3, value_5, 0, 'Rename', False)
        if not value_6:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l10_bfb1783f2d_6 = value_6
        value_8 = local_t2p_l10_bfb1783f2d_6
        value_9 = value_8 & 4294967295
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        value_12 = local_t2p_l10_bfb1783f2d_6
        value_13 = 32
        value_13 &= 63
        if value_13 >= 64:
            value_14 = 0
        else:
            value_14 = value_12 >> value_13
        value_15 = int(value_14) & ((1 << 64) - 1)
        value_16 = float(value_15)
        value_17 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_11, value_16)
        local_t2p_l11_3de17e38ad_17 = _Cell(value_17)
        value_19 = local_t2p_l11_3de17e38ad_17
        value_20 = value_19
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_f1b71006ef(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_f1b71006ef"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
        local_t2p_l13_7c5e0b83ce_1 = local_t2p_l13_7c5e0b83ce_1._value if not local_t2p_l13_7c5e0b83ce_1._state else local_t2p_l13_7c5e0b83ce_1.get()
    try:
        value_3 = local_t2p_l12_ce5cecb714_0
        value_4 = local_t2p_l13_7c5e0b83ce_1
        value_5 = value_4.encode('utf-8')
        value_6 = state._native.fs_start(value_3, value_5, 0, 'Symlink', False)
        if not value_6:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l14_1e0578a88a_6 = value_6
        value_8 = local_t2p_l14_1e0578a88a_6
        value_9 = value_8 & 4294967295
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        value_12 = local_t2p_l14_1e0578a88a_6
        value_13 = 32
        value_13 &= 63
        if value_13 >= 64:
            value_14 = 0
        else:
            value_14 = value_12 >> value_13
        value_15 = int(value_14) & ((1 << 64) - 1)
        value_16 = float(value_15)
        value_17 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_11, value_16)
        local_t2p_l15_c11a0aeb31_17 = _Cell(value_17)
        value_19 = local_t2p_l15_c11a0aeb31_17
        value_20 = value_19
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_4c3fa81ef1(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_4c3fa81ef1"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
    try:
        value_3 = local_t2p_l16_0ee134e0ea_0
        value_4 = local_t2p_l17_abcbcd630c_1
        value_5 = value_4.encode('utf-8')
        value_6 = state._native.fs_start(value_3, value_5, 0, 'Link', False)
        if not value_6:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l18_8601e4b9fd_6 = value_6
        value_8 = local_t2p_l18_8601e4b9fd_6
        value_9 = value_8 & 4294967295
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        value_12 = local_t2p_l18_8601e4b9fd_6
        value_13 = 32
        value_13 &= 63
        if value_13 >= 64:
            value_14 = 0
        else:
            value_14 = value_12 >> value_13
        value_15 = int(value_14) & ((1 << 64) - 1)
        value_16 = float(value_15)
        value_17 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_11, value_16)
        local_t2p_l19_4c1a73dcb3_17 = _Cell(value_17)
        value_19 = local_t2p_l19_4c1a73dcb3_17
        value_20 = value_19
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_31f787e69a(state, local_t2p_l20_414de710bd_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_31f787e69a"
    if not _by_value:
        local_t2p_l20_414de710bd_0 = local_t2p_l20_414de710bd_0._value if not local_t2p_l20_414de710bd_0._state else local_t2p_l20_414de710bd_0.get()
    try:
        value_2 = local_t2p_l20_414de710bd_0
        value_3 = state._native.fs_start(value_2, b'', 0, "InspectLink", False)
        if not value_3:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l21_5df930dc86_3 = value_3
        value_5 = local_t2p_l21_5df930dc86_3
        value_6 = value_5 & 4294967295
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = local_t2p_l21_5df930dc86_3
        value_10 = 32
        value_10 &= 63
        if value_10 >= 64:
            value_11 = 0
        else:
            value_11 = value_9 >> value_10
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
        local_t2p_l22_ac72df1520_14 = _Cell(value_14)
        value_16 = local_t2p_l22_ac72df1520_14
        value_17 = value_16
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_0eeb99e270(state, local_t2p_l23_70c7383ef8_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_0eeb99e270"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
    try:
        value_2 = local_t2p_l23_70c7383ef8_0
        value_3 = state._native.fs_start(value_2, b'', 0, "Unlink", False)
        if not value_3:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l24_80c640f929_3 = value_3
        value_5 = local_t2p_l24_80c640f929_3
        value_6 = value_5 & 4294967295
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = local_t2p_l24_80c640f929_3
        value_10 = 32
        value_10 &= 63
        if value_10 >= 64:
            value_11 = 0
        else:
            value_11 = value_9 >> value_10
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
        local_t2p_l25_e68f9c066f_14 = _Cell(value_14)
        value_16 = local_t2p_l25_e68f9c066f_14
        value_17 = value_16
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_cb79f56157(state, local_t2p_l26_3953cfda15_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_cb79f56157"
    if not _by_value:
        local_t2p_l26_3953cfda15_0 = local_t2p_l26_3953cfda15_0._value if not local_t2p_l26_3953cfda15_0._state else local_t2p_l26_3953cfda15_0.get()
    try:
        value_2 = local_t2p_l26_3953cfda15_0
        value_3 = state._native.fs_start(value_2, b'', 0, "RemoveDirectory", False)
        if not value_3:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l27_bbe1d21ecf_3 = value_3
        value_5 = local_t2p_l27_bbe1d21ecf_3
        value_6 = value_5 & 4294967295
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = local_t2p_l27_bbe1d21ecf_3
        value_10 = 32
        value_10 &= 63
        if value_10 >= 64:
            value_11 = 0
        else:
            value_11 = value_9 >> value_10
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
        local_t2p_l28_fa5f01525c_14 = _Cell(value_14)
        value_16 = local_t2p_l28_fa5f01525c_14
        value_17 = value_16
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, local_t2p_l29_4c5d1997b2_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
    try:
        value_2 = local_t2p_l29_4c5d1997b2_0
        value_3 = value_2 < 0.0
        value_4 = value_3
        if not value_3:
            value_5 = local_t2p_l29_4c5d1997b2_0
            value_6 = value_5 > 4294967295.0
            value_4 = value_6
        value_7 = value_4
        if not value_4:
            value_8 = local_t2p_l29_4c5d1997b2_0
            if 1.0 == 0.0:
                value_9 = float('nan')
            else:
                try:
                    value_9 = math.fmod(value_8, 1.0)
                except ValueError:
                    value_9 = float('nan')
            value_10 = value_9 != 0.0
            value_7 = value_10
        if value_7:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_3ae42bb936(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_3ae42bb936"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
    try:
        value_3 = local_t2p_l31_c45a39a612_1
        value_4 = value_3 < 0.0
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l31_c45a39a612_1
            value_7 = value_6 > 7.0
            value_5 = value_7
        value_8 = value_5
        if not value_5:
            value_9 = local_t2p_l31_c45a39a612_1
            if 1.0 == 0.0:
                value_10 = float('nan')
            else:
                try:
                    value_10 = math.fmod(value_9, 1.0)
                except ValueError:
                    value_10 = float('nan')
            value_11 = value_10 != 0.0
            value_8 = value_11
        if value_8:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        else:
            pass
        value_12 = local_t2p_l30_f4b3324412_0
        value_13 = local_t2p_l31_c45a39a612_1
        value_14 = value_13
        if math.isnan(value_14):
            value_14 = 0
        elif math.isinf(value_14):
            value_14 = ((1 << 32) - 1) if value_14 > 0 else 0
        else:
            value_14 = int(value_14)
        value_15 = int(value_14) & ((1 << 32) - 1)
        value_16 = state._native.fs_start(value_12, b'', value_15, 'Access', False)
        if not value_16:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l32_adacdc6612_16 = value_16
        value_18 = local_t2p_l32_adacdc6612_16
        value_19 = value_18 & 4294967295
        value_20 = int(value_19) & ((1 << 64) - 1)
        value_21 = float(value_20)
        value_22 = local_t2p_l32_adacdc6612_16
        value_23 = 32
        value_23 &= 63
        if value_23 >= 64:
            value_24 = 0
        else:
            value_24 = value_22 >> value_23
        value_25 = int(value_24) & ((1 << 64) - 1)
        value_26 = float(value_25)
        value_27 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_21, value_26)
        local_t2p_l33_2273933e52_27 = _Cell(value_27)
        value_29 = local_t2p_l33_2273933e52_27
        value_30 = value_29
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_2bb19c3ef0(state, local_t2p_l34_ff37ecc8ca_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_2bb19c3ef0"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
    try:
        value_2 = local_t2p_l34_ff37ecc8ca_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_4, True)
        value_6 = local_t2p_l34_ff37ecc8ca_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_8, True)
        value_10 = local_t2p_l34_ff37ecc8ca_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = value_12
        if math.isnan(value_13):
            value_13 = 0
        elif math.isinf(value_13):
            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
        else:
            value_13 = int(value_13)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = local_t2p_l34_ff37ecc8ca_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = value_17
        if math.isnan(value_18):
            value_18 = 0
        elif math.isinf(value_18):
            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
        else:
            value_18 = int(value_18)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = 32
        value_20 &= 63
        if value_20 >= 64:
            value_21 = 0
        else:
            value_21 = value_19 << value_20
        value_22 = int(value_21) & ((1 << 64) - 1)
        value_23 = value_14 | value_22
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = state._native.fs_take(value_24, False, 0)
        if value_25 is None:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_26 = _Tuple([_Cell(value_25[0]), _Cell(_Tuple([_Cell(value_25[1][0]), _Cell(value_25[1][1]), _Cell(value_25[1][2]), _Cell(value_25[1][3]), _Cell(value_25[1][4]), _Cell(value_25[1][5]), _Cell(value_25[1][6]), _Cell(value_25[1][7])]))])
        local_t2p_l35_b2aa569bbd_26 = value_26
        value_28 = local_t2p_l35_b2aa569bbd_26
        value_29 = value_28.cells[0]
        value_29 = value_29._value if not value_29._state else value_29.get()
        value_30 = local_t2p_l35_b2aa569bbd_26
        value_31 = value_30.cells[1]
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = value_31.cells[0]
        value_32 = value_32._value if not value_32._state else value_32.get()
        value_33 = local_t2p_l35_b2aa569bbd_26
        value_34 = value_33.cells[1]
        value_34 = value_34._value if not value_34._state else value_34.get()
        value_35 = value_34.cells[1]
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = local_t2p_l35_b2aa569bbd_26
        value_37 = value_36.cells[1]
        value_37 = value_37._value if not value_37._state else value_37.get()
        value_38 = value_37.cells[2]
        value_38 = value_38._value if not value_38._state else value_38.get()
        value_39 = float(value_38)
        value_40 = local_t2p_l35_b2aa569bbd_26
        value_41 = value_40.cells[1]
        value_41 = value_41._value if not value_41._state else value_41.get()
        value_42 = value_41.cells[3]
        value_42 = value_42._value if not value_42._state else value_42.get()
        value_43 = local_t2p_l35_b2aa569bbd_26
        value_44 = value_43.cells[1]
        value_44 = value_44._value if not value_44._state else value_44.get()
        value_45 = value_44.cells[4]
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = local_t2p_l35_b2aa569bbd_26
        value_47 = value_46.cells[1]
        value_47 = value_47._value if not value_47._state else value_47.get()
        value_48 = value_47.cells[5]
        value_48 = value_48._value if not value_48._state else value_48.get()
        value_49 = local_t2p_l35_b2aa569bbd_26
        value_50 = value_49.cells[1]
        value_50 = value_50._value if not value_50._state else value_50.get()
        value_51 = value_50.cells[6]
        value_51 = value_51._value if not value_51._state else value_51.get()
        value_52 = local_t2p_l35_b2aa569bbd_26
        value_53 = value_52.cells[1]
        value_53 = value_53._value if not value_53._state else value_53.get()
        value_54 = value_53.cells[7]
        value_54 = value_54._value if not value_54._state else value_54.get()
        value_55 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(value_29, value_32, value_35, value_39, value_42, value_45, value_48, value_51, value_54)
        local_t2p_l36_817f2a98e4_55 = _Cell(value_55)
        value_57 = local_t2p_l36_817f2a98e4_55
        value_58 = value_57
        return value_58
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_14749b846c(state, local_t2p_l37_91a9f6584d_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_14749b846c"
    if not _by_value:
        local_t2p_l37_91a9f6584d_0 = local_t2p_l37_91a9f6584d_0._value if not local_t2p_l37_91a9f6584d_0._state else local_t2p_l37_91a9f6584d_0.get()
    try:
        value_2 = _Vector([], 0)
        local_t2p_l38_1ba6fabe56_2 = _Cell(value_2)
        value_4 = local_t2p_l38_1ba6fabe56_2
        value_5 = value_4
        local_t2p_l39_f5e4bdac94_5 = value_5
        value_7 = _Vector([], 0)
        local_t2p_l40_8779ef86a9_7 = _Cell(value_7)
        value_9 = local_t2p_l40_8779ef86a9_7
        value_10 = value_9
        local_t2p_l41_2e65edf862_10 = value_10
        local_t2p_l42_cf6373f4d7_11 = 0.0
        while True:
            value_13 = local_t2p_l42_cf6373f4d7_11
            value_14 = local_t2p_l37_91a9f6584d_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 < value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l37_91a9f6584d_0
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l42_cf6373f4d7_11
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
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                value_29 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_28, True)
                value_30 = local_t2p_l37_91a9f6584d_0
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = local_t2p_l42_cf6373f4d7_11
                value_33 = value_32
                if math.isnan(value_33):
                    value_33 = 0
                elif math.isinf(value_33):
                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                else:
                    value_33 = int(value_33)
                value_34 = int(value_33) & ((1 << 64) - 1)
                if value_34 < 0 or value_34 >= len(value_31.cells):
                    raise PortableFault(1, None)
                value_35 = value_31.cells[value_34]
                value_35 = value_35._value if not value_35._state else value_35.get()
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                value_38 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_37, True)
                value_39 = local_t2p_l39_f5e4bdac94_5
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = local_t2p_l37_91a9f6584d_0
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = local_t2p_l42_cf6373f4d7_11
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
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                value_49 = value_40.capacity
                try:
                    value_40.cells.append(_Cell(value_48))
                    value_50 = len(value_40.cells)
                    value_40.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
                    if value_40.capacity != value_49:
                        value_40.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_51 = local_t2p_l41_2e65edf862_10
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51._value if not value_51._state else value_51.get()
                value_53 = local_t2p_l37_91a9f6584d_0
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53._value if not value_53._state else value_53.get()
                value_55 = local_t2p_l42_cf6373f4d7_11
                value_56 = value_55
                if math.isnan(value_56):
                    value_56 = 0
                elif math.isinf(value_56):
                    value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                else:
                    value_56 = int(value_56)
                value_57 = int(value_56) & ((1 << 64) - 1)
                if value_57 < 0 or value_57 >= len(value_54.cells):
                    raise PortableFault(1, None)
                value_58 = value_54.cells[value_57]
                value_58 = value_58._value if not value_58._state else value_58.get()
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                value_61 = value_52.capacity
                try:
                    value_52.cells.append(_Cell(value_60))
                    value_62 = len(value_52.cells)
                    value_52.capacity = value_61 if value_62 <= value_61 else max(value_62, max(1, value_61 * 2))
                    if value_52.capacity != value_61:
                        value_52.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_63 = local_t2p_l42_cf6373f4d7_11
                value_64 = value_63 + 1.0
                local_t2p_l42_cf6373f4d7_11 = value_64
            except _Continue:
                continue
            except _Break:
                break
        value_65 = local_t2p_l37_91a9f6584d_0
        if value_65 is None:
            raise PortableFault(1, None)
        value_66 = value_65._value if not value_65._state else value_65.get()
        value_67 = len(value_66.cells)
        value_68 = int(value_67) & ((1 << 64) - 1)
        value_69 = float(value_68)
        value_70 = value_69 == 0.0
        if value_70:
            value_71 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(0.0, 0.0)
            local_t2p_l43_afdf41e8b9_71 = _Cell(value_71)
            value_73 = local_t2p_l43_afdf41e8b9_71
            value_74 = value_73
            return value_74
        else:
            pass
        value_75 = local_t2p_l39_f5e4bdac94_5
        local_t2p_l44_98e87f3811_75 = value_75
        value_77 = local_t2p_l41_2e65edf862_10
        local_t2p_l45_43479e4ff3_77 = value_77
        value_79 = local_t2p_l44_98e87f3811_75
        if value_79 is None:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_80 = value_79._value if not value_79._state else value_79.get()
        value_81 = len(value_80.cells)
        value_82 = int(value_81) & ((1 << 64) - 1)
        local_t2p_l46_1d7e83e9bb_82 = value_82
        value_84 = local_t2p_l46_1d7e83e9bb_82
        value_85 = local_t2p_l45_43479e4ff3_77
        if value_85 is None:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_86 = value_85._value if not value_85._state else value_85.get()
        value_87 = len(value_86.cells)
        value_88 = int(value_87) & ((1 << 64) - 1)
        value_89 = value_84 != value_88
        if value_89:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        else:
            pass
        value_90 = _Vector([], 0)
        local_t2p_l47_e24738c294_90 = value_90
        local_t2p_l48_6e13c3f6c3_91 = 0
        while True:
            value_93 = local_t2p_l48_6e13c3f6c3_91
            value_94 = local_t2p_l46_1d7e83e9bb_82
            value_95 = value_93 < value_94
            value_96 = value_95
            if not value_96:
                break
            try:
                value_97 = local_t2p_l47_e24738c294_90
                value_98 = local_t2p_l44_98e87f3811_75
                if value_98 is None:
                    raise PortableFault(1, "t2p: invalid native filesystem request")
                value_99 = value_98._value if not value_98._state else value_98.get()
                value_100 = local_t2p_l48_6e13c3f6c3_91
                if value_100 < 0 or value_100 >= len(value_99.cells):
                    raise PortableFault(1, "t2p: invalid native filesystem request")
                value_101 = value_99.cells[value_100]
                value_101 = value_101._value if not value_101._state else value_101.get()
                value_102 = value_101
                if math.isnan(value_102):
                    value_102 = 0
                elif math.isinf(value_102):
                    value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                else:
                    value_102 = int(value_102)
                value_103 = int(value_102) & ((1 << 64) - 1)
                value_104 = local_t2p_l45_43479e4ff3_77
                if value_104 is None:
                    raise PortableFault(1, "t2p: invalid native filesystem request")
                value_105 = value_104._value if not value_104._state else value_104.get()
                value_106 = local_t2p_l48_6e13c3f6c3_91
                if value_106 < 0 or value_106 >= len(value_105.cells):
                    raise PortableFault(1, "t2p: invalid native filesystem request")
                value_107 = value_105.cells[value_106]
                value_107 = value_107._value if not value_107._state else value_107.get()
                value_108 = value_107
                if math.isnan(value_108):
                    value_108 = 0
                elif math.isinf(value_108):
                    value_108 = ((1 << 64) - 1) if value_108 > 0 else 0
                else:
                    value_108 = int(value_108)
                value_109 = int(value_108) & ((1 << 64) - 1)
                value_110 = 32
                value_110 &= 63
                if value_110 >= 64:
                    value_111 = 0
                else:
                    value_111 = value_109 << value_110
                value_112 = int(value_111) & ((1 << 64) - 1)
                value_113 = value_103 | value_112
                value_114 = int(value_113) & ((1 << 64) - 1)
                value_115 = value_97.capacity
                try:
                    value_97.cells.append(_Cell(value_114))
                    value_116 = len(value_97.cells)
                    value_97.capacity = value_115 if value_116 <= value_115 else max(value_116, max(1, value_115 * 2))
                    if value_97.capacity != value_115:
                        value_97.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, "t2p: invalid native filesystem request")
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_117 = local_t2p_l48_6e13c3f6c3_91
                value_118 = value_117 + 1
                value_119 = int(value_118) & ((1 << 64) - 1)
                local_t2p_l48_6e13c3f6c3_91 = value_119
            except _Continue:
                continue
            except _Break:
                break
        value_120 = local_t2p_l47_e24738c294_90
        value_121 = [cell.get() for cell in value_120.cells]
        value_122 = state._native.fs_next(value_121, False)
        if value_122 is None:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l49_dfa465f779_122 = value_122
        value_124 = local_t2p_l49_dfa465f779_122
        value_125 = value_124 & 4294967295
        value_126 = int(value_125) & ((1 << 64) - 1)
        value_127 = float(value_126)
        value_128 = local_t2p_l49_dfa465f779_122
        value_129 = 32
        value_129 &= 63
        if value_129 >= 64:
            value_130 = 0
        else:
            value_130 = value_128 >> value_129
        value_131 = int(value_130) & ((1 << 64) - 1)
        value_132 = float(value_131)
        value_133 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_127, value_132)
        local_t2p_l50_a93244f920_133 = _Cell(value_133)
        value_135 = local_t2p_l50_a93244f920_133
        value_136 = value_135
        return value_136
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_25b8c16db2(state, local_t2p_l51_495981ac44_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_25b8c16db2"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
    try:
        value_2 = local_t2p_l51_495981ac44_0
        value_3 = value_2 < 1.0
        value_4 = value_3
        if not value_3:
            value_5 = local_t2p_l51_495981ac44_0
            value_6 = value_5 > 1024.0
            value_4 = value_6
        value_7 = value_4
        if not value_4:
            value_8 = local_t2p_l51_495981ac44_0
            if 1.0 == 0.0:
                value_9 = float('nan')
            else:
                try:
                    value_9 = math.fmod(value_8, 1.0)
                except ValueError:
                    value_9 = float('nan')
            value_10 = value_9 != 0.0
            value_7 = value_10
        if value_7:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        else:
            pass
        value_11 = local_t2p_l51_495981ac44_0
        value_12 = value_11
        if math.isnan(value_12):
            value_12 = 0
        elif math.isinf(value_12):
            value_12 = ((1 << 32) - 1) if value_12 > 0 else 0
        else:
            value_12 = int(value_12)
        value_13 = int(value_12) & ((1 << 32) - 1)
        if not state._native.fs_configure(value_13):
            raise PortableFault(1, "t2p: invalid native filesystem request")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_b28814317a(state, local_t2p_l52_4223434bf1_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_b28814317a"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
    try:
        value_2 = local_t2p_l52_4223434bf1_0
        value_3 = state._native.file_start('file_open', value_2, b'', 0, "ExistingReadOnly", 0)
        if not value_3:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l53_5fc9cb59f5_3 = value_3
        value_5 = local_t2p_l53_5fc9cb59f5_3
        value_6 = value_5 & 4294967295
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = local_t2p_l53_5fc9cb59f5_3
        value_10 = 32
        value_10 &= 63
        if value_10 >= 64:
            value_11 = 0
        else:
            value_11 = value_9 >> value_10
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
        local_t2p_l54_0591951947_14 = _Cell(value_14)
        value_16 = local_t2p_l54_0591951947_14
        value_17 = value_16
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_f0a2a68c8c(state, local_t2p_l55_88de113ff7_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_f0a2a68c8c"
    if not _by_value:
        local_t2p_l55_88de113ff7_0 = local_t2p_l55_88de113ff7_0._value if not local_t2p_l55_88de113ff7_0._state else local_t2p_l55_88de113ff7_0.get()
    try:
        value_2 = local_t2p_l55_88de113ff7_0
        value_3 = state._native.file_start('file_open', value_2, b'', 0, "ExistingDirectory", 0)
        if not value_3:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l56_3eec12e389_3 = value_3
        value_5 = local_t2p_l56_3eec12e389_3
        value_6 = value_5 & 4294967295
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = local_t2p_l56_3eec12e389_3
        value_10 = 32
        value_10 &= 63
        if value_10 >= 64:
            value_11 = 0
        else:
            value_11 = value_9 >> value_10
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
        local_t2p_l57_b6d032597d_14 = _Cell(value_14)
        value_16 = local_t2p_l57_b6d032597d_14
        value_17 = value_16
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_ab3ff85b3c(state, local_t2p_l58_6c79e4146d_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_ab3ff85b3c"
    if not _by_value:
        local_t2p_l58_6c79e4146d_0 = local_t2p_l58_6c79e4146d_0._value if not local_t2p_l58_6c79e4146d_0._state else local_t2p_l58_6c79e4146d_0.get()
    try:
        value_2 = local_t2p_l58_6c79e4146d_0
        value_3 = state._native.fs_realpath_start(value_2)
        if not value_3:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l59_1390630493_3 = value_3
        value_5 = local_t2p_l59_1390630493_3
        value_6 = value_5 & 4294967295
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = local_t2p_l59_1390630493_3
        value_10 = 32
        value_10 &= 63
        if value_10 >= 64:
            value_11 = 0
        else:
            value_11 = value_9 >> value_10
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
        local_t2p_l60_9f8a8b22eb_14 = _Cell(value_14)
        value_16 = local_t2p_l60_9f8a8b22eb_14
        value_17 = value_16
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_a83f1380bd(state, local_t2p_l61_2f58a2b6a6_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_a83f1380bd"
    if not _by_value:
        local_t2p_l61_2f58a2b6a6_0 = local_t2p_l61_2f58a2b6a6_0._value if not local_t2p_l61_2f58a2b6a6_0._state else local_t2p_l61_2f58a2b6a6_0.get()
    try:
        value_2 = local_t2p_l61_2f58a2b6a6_0
        value_3 = state._native.fs_readlink_start(value_2)
        if not value_3:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l62_b3013a9588_3 = value_3
        value_5 = local_t2p_l62_b3013a9588_3
        value_6 = value_5 & 4294967295
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = local_t2p_l62_b3013a9588_3
        value_10 = 32
        value_10 &= 63
        if value_10 >= 64:
            value_11 = 0
        else:
            value_11 = value_9 >> value_10
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
        local_t2p_l63_db453540ac_14 = _Cell(value_14)
        value_16 = local_t2p_l63_db453540ac_14
        value_17 = value_16
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_a16b047316(state, local_t2p_l64_adcd6ff785_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_a16b047316"
    if not _by_value:
        local_t2p_l64_adcd6ff785_0 = local_t2p_l64_adcd6ff785_0._value if not local_t2p_l64_adcd6ff785_0._state else local_t2p_l64_adcd6ff785_0.get()
    try:
        value_2 = local_t2p_l64_adcd6ff785_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_4, True)
        value_6 = local_t2p_l64_adcd6ff785_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_8, True)
        value_10 = local_t2p_l64_adcd6ff785_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = value_12
        if math.isnan(value_13):
            value_13 = 0
        elif math.isinf(value_13):
            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
        else:
            value_13 = int(value_13)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = local_t2p_l64_adcd6ff785_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = value_17
        if math.isnan(value_18):
            value_18 = 0
        elif math.isinf(value_18):
            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
        else:
            value_18 = int(value_18)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = 32
        value_20 &= 63
        if value_20 >= 64:
            value_21 = 0
        else:
            value_21 = value_19 << value_20
        value_22 = int(value_21) & ((1 << 64) - 1)
        value_23 = value_14 | value_22
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = state._native.fs_take(value_24, False, 1)
        if value_25 is None:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_26 = _Tuple([_Cell(value_25[0]), _Cell(_Tuple([_Cell(_Tuple([_Cell(value_25[1][0][0]), _Cell(value_25[1][0][1]), _Cell(value_25[1][0][2]), _Cell(value_25[1][0][3]), _Cell(value_25[1][0][4]), _Cell(value_25[1][0][5]), _Cell(value_25[1][0][6]), _Cell(value_25[1][0][7])])), _Cell(value_25[1][1])]))])
        local_t2p_l65_f9c133897b_26 = value_26
        value_28 = local_t2p_l65_f9c133897b_26
        value_29 = value_28.cells[0]
        value_29 = value_29._value if not value_29._state else value_29.get()
        value_30 = local_t2p_l65_f9c133897b_26
        value_31 = value_30.cells[1]
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = value_31.cells[0]
        value_32 = value_32._value if not value_32._state else value_32.get()
        value_33 = value_32.cells[0]
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = local_t2p_l65_f9c133897b_26
        value_35 = value_34.cells[1]
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = value_35.cells[0]
        value_36 = value_36._value if not value_36._state else value_36.get()
        value_37 = value_36.cells[1]
        value_37 = value_37._value if not value_37._state else value_37.get()
        value_38 = local_t2p_l65_f9c133897b_26
        value_39 = value_38.cells[1]
        value_39 = value_39._value if not value_39._state else value_39.get()
        value_40 = value_39.cells[0]
        value_40 = value_40._value if not value_40._state else value_40.get()
        value_41 = value_40.cells[2]
        value_41 = value_41._value if not value_41._state else value_41.get()
        value_42 = float(value_41)
        value_43 = local_t2p_l65_f9c133897b_26
        value_44 = value_43.cells[1]
        value_44 = value_44._value if not value_44._state else value_44.get()
        value_45 = value_44.cells[0]
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = value_45.cells[3]
        value_46 = value_46._value if not value_46._state else value_46.get()
        value_47 = local_t2p_l65_f9c133897b_26
        value_48 = value_47.cells[1]
        value_48 = value_48._value if not value_48._state else value_48.get()
        value_49 = value_48.cells[0]
        value_49 = value_49._value if not value_49._state else value_49.get()
        value_50 = value_49.cells[4]
        value_50 = value_50._value if not value_50._state else value_50.get()
        value_51 = local_t2p_l65_f9c133897b_26
        value_52 = value_51.cells[1]
        value_52 = value_52._value if not value_52._state else value_52.get()
        value_53 = value_52.cells[0]
        value_53 = value_53._value if not value_53._state else value_53.get()
        value_54 = value_53.cells[5]
        value_54 = value_54._value if not value_54._state else value_54.get()
        value_55 = local_t2p_l65_f9c133897b_26
        value_56 = value_55.cells[1]
        value_56 = value_56._value if not value_56._state else value_56.get()
        value_57 = value_56.cells[0]
        value_57 = value_57._value if not value_57._state else value_57.get()
        value_58 = value_57.cells[6]
        value_58 = value_58._value if not value_58._state else value_58.get()
        value_59 = local_t2p_l65_f9c133897b_26
        value_60 = value_59.cells[1]
        value_60 = value_60._value if not value_60._state else value_60.get()
        value_61 = value_60.cells[0]
        value_61 = value_61._value if not value_61._state else value_61.get()
        value_62 = value_61.cells[7]
        value_62 = value_62._value if not value_62._state else value_62.get()
        value_63 = local_t2p_l65_f9c133897b_26
        value_64 = value_63.cells[1]
        value_64 = value_64._value if not value_64._state else value_64.get()
        value_65 = value_64.cells[1]
        value_65 = value_65._value if not value_65._state else value_65.get()
        value_66 = value_65 & 4294967295
        value_67 = int(value_66) & ((1 << 64) - 1)
        value_68 = float(value_67)
        value_69 = local_t2p_l65_f9c133897b_26
        value_70 = value_69.cells[1]
        value_70 = value_70._value if not value_70._state else value_70.get()
        value_71 = value_70.cells[1]
        value_71 = value_71._value if not value_71._state else value_71.get()
        value_72 = 32
        value_72 &= 63
        if value_72 >= 64:
            value_73 = 0
        else:
            value_73 = value_71 >> value_72
        value_74 = int(value_73) & ((1 << 64) - 1)
        value_75 = float(value_74)
        value_76 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(value_29, value_33, value_37, value_42, value_46, value_50, value_54, value_58, value_62, value_68, value_75)
        local_t2p_l66_5e235f308e_76 = _Cell(value_76)
        value_78 = local_t2p_l66_5e235f308e_76
        value_79 = value_78
        return value_79
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_c71a33e92f(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_c71a33e92f"
    if not _by_value:
        local_t2p_l67_c324e1f797_0 = local_t2p_l67_c324e1f797_0._value if not local_t2p_l67_c324e1f797_0._state else local_t2p_l67_c324e1f797_0.get()
        local_t2p_l68_7c1e8a52bd_1 = local_t2p_l68_7c1e8a52bd_1._value if not local_t2p_l68_7c1e8a52bd_1._state else local_t2p_l68_7c1e8a52bd_1.get()
    try:
        value_3 = local_t2p_l67_c324e1f797_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_5, True)
        value_7 = local_t2p_l67_c324e1f797_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_9, True)
        value_11 = local_t2p_l68_7c1e8a52bd_1
        value_12 = value_11 < 0.0
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l68_7c1e8a52bd_1
            value_15 = value_14 > 1048576.0
            value_13 = value_15
        value_16 = value_13
        if not value_13:
            value_17 = local_t2p_l68_7c1e8a52bd_1
            if 1.0 == 0.0:
                value_18 = float('nan')
            else:
                try:
                    value_18 = math.fmod(value_17, 1.0)
                except ValueError:
                    value_18 = float('nan')
            value_19 = value_18 != 0.0
            value_16 = value_19
        if value_16:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        else:
            pass
        value_20 = local_t2p_l67_c324e1f797_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
        value_23 = value_22
        if math.isnan(value_23):
            value_23 = 0
        elif math.isinf(value_23):
            value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
        else:
            value_23 = int(value_23)
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = local_t2p_l67_c324e1f797_0
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
        value_28 = value_27
        if math.isnan(value_28):
            value_28 = 0
        elif math.isinf(value_28):
            value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
        else:
            value_28 = int(value_28)
        value_29 = int(value_28) & ((1 << 64) - 1)
        value_30 = 32
        value_30 &= 63
        if value_30 >= 64:
            value_31 = 0
        else:
            value_31 = value_29 << value_30
        value_32 = int(value_31) & ((1 << 64) - 1)
        value_33 = value_24 | value_32
        value_34 = int(value_33) & ((1 << 64) - 1)
        value_35 = local_t2p_l68_7c1e8a52bd_1
        value_36 = value_35
        if math.isnan(value_36):
            value_36 = 0
        elif math.isinf(value_36):
            value_36 = ((1 << 32) - 1) if value_36 > 0 else 0
        else:
            value_36 = int(value_36)
        value_37 = int(value_36) & ((1 << 32) - 1)
        value_38 = state._native.file_start('file_read_some', '', b'', value_37, '', value_34)
        if not value_38:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l69_b7c6e616fa_38 = value_38
        value_40 = local_t2p_l69_b7c6e616fa_38
        value_41 = value_40 & 4294967295
        value_42 = int(value_41) & ((1 << 64) - 1)
        value_43 = float(value_42)
        value_44 = local_t2p_l69_b7c6e616fa_38
        value_45 = 32
        value_45 &= 63
        if value_45 >= 64:
            value_46 = 0
        else:
            value_46 = value_44 >> value_45
        value_47 = int(value_46) & ((1 << 64) - 1)
        value_48 = float(value_47)
        value_49 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_43, value_48)
        local_t2p_l70_df915044d4_49 = _Cell(value_49)
        value_51 = local_t2p_l70_df915044d4_49
        value_52 = value_51
        return value_52
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_2e9eefc695(state, local_t2p_l71_410ee583b3_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_2e9eefc695"
    if not _by_value:
        local_t2p_l71_410ee583b3_0 = local_t2p_l71_410ee583b3_0._value if not local_t2p_l71_410ee583b3_0._state else local_t2p_l71_410ee583b3_0.get()
    try:
        value_2 = local_t2p_l71_410ee583b3_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_4, True)
        value_6 = local_t2p_l71_410ee583b3_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_8, True)
        value_10 = local_t2p_l71_410ee583b3_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = value_12
        if math.isnan(value_13):
            value_13 = 0
        elif math.isinf(value_13):
            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
        else:
            value_13 = int(value_13)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = local_t2p_l71_410ee583b3_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = value_17
        if math.isnan(value_18):
            value_18 = 0
        elif math.isinf(value_18):
            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
        else:
            value_18 = int(value_18)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = 32
        value_20 &= 63
        if value_20 >= 64:
            value_21 = 0
        else:
            value_21 = value_19 << value_20
        value_22 = int(value_21) & ((1 << 64) - 1)
        value_23 = value_14 | value_22
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = state._native.fs_take(value_24, False, 2)
        if value_25 is None:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_26 = _Tuple([_Cell(value_25[0]), _Cell(_Tuple([_Cell(_Tuple([_Cell(value_25[1][0][0]), _Cell(value_25[1][0][1]), _Cell(value_25[1][0][2]), _Cell(value_25[1][0][3]), _Cell(value_25[1][0][4]), _Cell(value_25[1][0][5]), _Cell(value_25[1][0][6]), _Cell(value_25[1][0][7])])), _Cell(_Vector([_Cell(item) for item in value_25[1][1]], len(value_25[1][1])))]))])
        local_t2p_l72_8a8b358134_26 = value_26
        value_28 = local_t2p_l72_8a8b358134_26
        value_29 = value_28.cells[1]
        value_29 = value_29._value if not value_29._state else value_29.get()
        value_30 = value_29.cells[1]
        value_30 = value_30._value if not value_30._state else value_30.get()
        local_t2p_l73_0c46b7f83c_30 = value_30
        value_32 = local_t2p_l73_0c46b7f83c_30
        value_33 = local_t2p_l73_0c46b7f83c_30
        value_34 = len(value_33.cells)
        value_35 = int(value_34) & ((1 << 64) - 1)
        if 0 < 0 or value_35 < 0 or 0 > len(value_32.cells) or value_35 > len(value_32.cells) - 0:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_36 = []
        for value_37 in range(0, 0 + value_35):
            value_38 = value_32.cells[value_37]
            value_38 = value_38._value if not value_38._state else value_38.get()
            if not (0 <= value_38 <= 255) or value_38 % 1 != 0:
                raise PortableFault(1, "t2p: invalid native filesystem request")
            value_36.append(_Cell(float(value_38)))
        value_39 = _Vector(value_36, len(value_36))
        local_t2p_l74_dfd2936577_39 = _Cell(value_39)
        value_41 = local_t2p_l72_8a8b358134_26
        value_42 = value_41.cells[0]
        value_42 = value_42._value if not value_42._state else value_42.get()
        value_43 = local_t2p_l72_8a8b358134_26
        value_44 = value_43.cells[1]
        value_44 = value_44._value if not value_44._state else value_44.get()
        value_45 = value_44.cells[0]
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = value_45.cells[0]
        value_46 = value_46._value if not value_46._state else value_46.get()
        value_47 = local_t2p_l72_8a8b358134_26
        value_48 = value_47.cells[1]
        value_48 = value_48._value if not value_48._state else value_48.get()
        value_49 = value_48.cells[0]
        value_49 = value_49._value if not value_49._state else value_49.get()
        value_50 = value_49.cells[1]
        value_50 = value_50._value if not value_50._state else value_50.get()
        value_51 = local_t2p_l72_8a8b358134_26
        value_52 = value_51.cells[1]
        value_52 = value_52._value if not value_52._state else value_52.get()
        value_53 = value_52.cells[0]
        value_53 = value_53._value if not value_53._state else value_53.get()
        value_54 = value_53.cells[2]
        value_54 = value_54._value if not value_54._state else value_54.get()
        value_55 = float(value_54)
        value_56 = local_t2p_l72_8a8b358134_26
        value_57 = value_56.cells[1]
        value_57 = value_57._value if not value_57._state else value_57.get()
        value_58 = value_57.cells[0]
        value_58 = value_58._value if not value_58._state else value_58.get()
        value_59 = value_58.cells[3]
        value_59 = value_59._value if not value_59._state else value_59.get()
        value_60 = local_t2p_l72_8a8b358134_26
        value_61 = value_60.cells[1]
        value_61 = value_61._value if not value_61._state else value_61.get()
        value_62 = value_61.cells[0]
        value_62 = value_62._value if not value_62._state else value_62.get()
        value_63 = value_62.cells[4]
        value_63 = value_63._value if not value_63._state else value_63.get()
        value_64 = local_t2p_l72_8a8b358134_26
        value_65 = value_64.cells[1]
        value_65 = value_65._value if not value_65._state else value_65.get()
        value_66 = value_65.cells[0]
        value_66 = value_66._value if not value_66._state else value_66.get()
        value_67 = value_66.cells[5]
        value_67 = value_67._value if not value_67._state else value_67.get()
        value_68 = local_t2p_l72_8a8b358134_26
        value_69 = value_68.cells[1]
        value_69 = value_69._value if not value_69._state else value_69.get()
        value_70 = value_69.cells[0]
        value_70 = value_70._value if not value_70._state else value_70.get()
        value_71 = value_70.cells[6]
        value_71 = value_71._value if not value_71._state else value_71.get()
        value_72 = local_t2p_l72_8a8b358134_26
        value_73 = value_72.cells[1]
        value_73 = value_73._value if not value_73._state else value_73.get()
        value_74 = value_73.cells[0]
        value_74 = value_74._value if not value_74._state else value_74.get()
        value_75 = value_74.cells[7]
        value_75 = value_75._value if not value_75._state else value_75.get()
        value_76 = local_t2p_l74_dfd2936577_39
        value_77 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(value_42, value_46, value_50, value_55, value_59, value_63, value_67, value_71, value_75, value_76)
        local_t2p_l75_8904cfc5f1_77 = _Cell(value_77)
        value_79 = local_t2p_l75_8904cfc5f1_77
        value_80 = value_79
        return value_80
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_6f7272924d(state, local_t2p_l76_7abea40ec6_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_6f7272924d"
    if not _by_value:
        local_t2p_l76_7abea40ec6_0 = local_t2p_l76_7abea40ec6_0._value if not local_t2p_l76_7abea40ec6_0._state else local_t2p_l76_7abea40ec6_0.get()
    try:
        value_2 = local_t2p_l76_7abea40ec6_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_4, True)
        value_6 = local_t2p_l76_7abea40ec6_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_8, True)
        value_10 = local_t2p_l76_7abea40ec6_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = value_12
        if math.isnan(value_13):
            value_13 = 0
        elif math.isinf(value_13):
            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
        else:
            value_13 = int(value_13)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = local_t2p_l76_7abea40ec6_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = value_17
        if math.isnan(value_18):
            value_18 = 0
        elif math.isinf(value_18):
            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
        else:
            value_18 = int(value_18)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = 32
        value_20 &= 63
        if value_20 >= 64:
            value_21 = 0
        else:
            value_21 = value_19 << value_20
        value_22 = int(value_21) & ((1 << 64) - 1)
        value_23 = value_14 | value_22
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = state._native.file_start("file_sync", '', b'', 0, '', value_24)
        if not value_25:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l77_93acd82ba8_25 = value_25
        value_27 = local_t2p_l77_93acd82ba8_25
        value_28 = value_27 & 4294967295
        value_29 = int(value_28) & ((1 << 64) - 1)
        value_30 = float(value_29)
        value_31 = local_t2p_l77_93acd82ba8_25
        value_32 = 32
        value_32 &= 63
        if value_32 >= 64:
            value_33 = 0
        else:
            value_33 = value_31 >> value_32
        value_34 = int(value_33) & ((1 << 64) - 1)
        value_35 = float(value_34)
        value_36 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_30, value_35)
        local_t2p_l78_74f2c69a00_36 = _Cell(value_36)
        value_38 = local_t2p_l78_74f2c69a00_36
        value_39 = value_38
        return value_39
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_bd600a32dc(state, local_t2p_l79_e582939d8a_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_bd600a32dc"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
    try:
        value_2 = local_t2p_l79_e582939d8a_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_4, True)
        value_6 = local_t2p_l79_e582939d8a_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_8, True)
        value_10 = local_t2p_l79_e582939d8a_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = value_12
        if math.isnan(value_13):
            value_13 = 0
        elif math.isinf(value_13):
            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
        else:
            value_13 = int(value_13)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = local_t2p_l79_e582939d8a_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = value_17
        if math.isnan(value_18):
            value_18 = 0
        elif math.isinf(value_18):
            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
        else:
            value_18 = int(value_18)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = 32
        value_20 &= 63
        if value_20 >= 64:
            value_21 = 0
        else:
            value_21 = value_19 << value_20
        value_22 = int(value_21) & ((1 << 64) - 1)
        value_23 = value_14 | value_22
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = state._native.file_start("file_close", '', b'', 0, '', value_24)
        if not value_25:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l80_57d75c6e32_25 = value_25
        value_27 = local_t2p_l80_57d75c6e32_25
        value_28 = value_27 & 4294967295
        value_29 = int(value_28) & ((1 << 64) - 1)
        value_30 = float(value_29)
        value_31 = local_t2p_l80_57d75c6e32_25
        value_32 = 32
        value_32 &= 63
        if value_32 >= 64:
            value_33 = 0
        else:
            value_33 = value_31 >> value_32
        value_34 = int(value_33) & ((1 << 64) - 1)
        value_35 = float(value_34)
        value_36 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_30, value_35)
        local_t2p_l81_ac80d6242e_36 = _Cell(value_36)
        value_38 = local_t2p_l81_ac80d6242e_36
        value_39 = value_38
        return value_39
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_0f77c01a83(state, local_t2p_l82_620cd159b2_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_0f77c01a83"
    if not _by_value:
        local_t2p_l82_620cd159b2_0 = local_t2p_l82_620cd159b2_0._value if not local_t2p_l82_620cd159b2_0._state else local_t2p_l82_620cd159b2_0.get()
    try:
        value_2 = local_t2p_l82_620cd159b2_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_4, True)
        value_6 = local_t2p_l82_620cd159b2_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_8, True)
        value_10 = local_t2p_l82_620cd159b2_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = value_12
        if math.isnan(value_13):
            value_13 = 0
        elif math.isinf(value_13):
            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
        else:
            value_13 = int(value_13)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = local_t2p_l82_620cd159b2_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = value_17
        if math.isnan(value_18):
            value_18 = 0
        elif math.isinf(value_18):
            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
        else:
            value_18 = int(value_18)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = 32
        value_20 &= 63
        if value_20 >= 64:
            value_21 = 0
        else:
            value_21 = value_19 << value_20
        value_22 = int(value_21) & ((1 << 64) - 1)
        value_23 = value_14 | value_22
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = state._native.file_start("file_inspect", '', b'', 0, '', value_24)
        if not value_25:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l83_8862fa430a_25 = value_25
        value_27 = local_t2p_l83_8862fa430a_25
        value_28 = value_27 & 4294967295
        value_29 = int(value_28) & ((1 << 64) - 1)
        value_30 = float(value_29)
        value_31 = local_t2p_l83_8862fa430a_25
        value_32 = 32
        value_32 &= 63
        if value_32 >= 64:
            value_33 = 0
        else:
            value_33 = value_31 >> value_32
        value_34 = int(value_33) & ((1 << 64) - 1)
        value_35 = float(value_34)
        value_36 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_30, value_35)
        local_t2p_l84_b80febd6a6_36 = _Cell(value_36)
        value_38 = local_t2p_l84_b80febd6a6_36
        value_39 = value_38
        return value_39
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_5d4769e463(state, local_t2p_l85_d19e62c43f_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_5d4769e463"
    if not _by_value:
        local_t2p_l85_d19e62c43f_0 = local_t2p_l85_d19e62c43f_0._value if not local_t2p_l85_d19e62c43f_0._state else local_t2p_l85_d19e62c43f_0.get()
    try:
        value_2 = local_t2p_l85_d19e62c43f_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_4, True)
        value_6 = local_t2p_l85_d19e62c43f_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_8, True)
        value_10 = local_t2p_l85_d19e62c43f_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = value_12
        if math.isnan(value_13):
            value_13 = 0
        elif math.isinf(value_13):
            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
        else:
            value_13 = int(value_13)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = local_t2p_l85_d19e62c43f_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = value_17
        if math.isnan(value_18):
            value_18 = 0
        elif math.isinf(value_18):
            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
        else:
            value_18 = int(value_18)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = 32
        value_20 &= 63
        if value_20 >= 64:
            value_21 = 0
        else:
            value_21 = value_19 << value_20
        value_22 = int(value_21) & ((1 << 64) - 1)
        value_23 = value_14 | value_22
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = state._native.fs_take(value_24, False, 3)
        if value_25 is None:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_26 = _Tuple([_Cell(value_25[0]), _Cell(_Tuple([_Cell(_Tuple([_Cell(value_25[1][0][0]), _Cell(value_25[1][0][1]), _Cell(value_25[1][0][2]), _Cell(value_25[1][0][3]), _Cell(value_25[1][0][4]), _Cell(value_25[1][0][5]), _Cell(value_25[1][0][6]), _Cell(value_25[1][0][7])])), _Cell(value_25[1][1])]))])
        local_t2p_l86_e42fdd540d_26 = value_26
        value_28 = local_t2p_l86_e42fdd540d_26
        value_29 = value_28.cells[0]
        value_29 = value_29._value if not value_29._state else value_29.get()
        value_30 = local_t2p_l86_e42fdd540d_26
        value_31 = value_30.cells[1]
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = value_31.cells[0]
        value_32 = value_32._value if not value_32._state else value_32.get()
        value_33 = value_32.cells[0]
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = local_t2p_l86_e42fdd540d_26
        value_35 = value_34.cells[1]
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = value_35.cells[0]
        value_36 = value_36._value if not value_36._state else value_36.get()
        value_37 = value_36.cells[1]
        value_37 = value_37._value if not value_37._state else value_37.get()
        value_38 = local_t2p_l86_e42fdd540d_26
        value_39 = value_38.cells[1]
        value_39 = value_39._value if not value_39._state else value_39.get()
        value_40 = value_39.cells[0]
        value_40 = value_40._value if not value_40._state else value_40.get()
        value_41 = value_40.cells[2]
        value_41 = value_41._value if not value_41._state else value_41.get()
        value_42 = float(value_41)
        value_43 = local_t2p_l86_e42fdd540d_26
        value_44 = value_43.cells[1]
        value_44 = value_44._value if not value_44._state else value_44.get()
        value_45 = value_44.cells[0]
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = value_45.cells[3]
        value_46 = value_46._value if not value_46._state else value_46.get()
        value_47 = local_t2p_l86_e42fdd540d_26
        value_48 = value_47.cells[1]
        value_48 = value_48._value if not value_48._state else value_48.get()
        value_49 = value_48.cells[0]
        value_49 = value_49._value if not value_49._state else value_49.get()
        value_50 = value_49.cells[4]
        value_50 = value_50._value if not value_50._state else value_50.get()
        value_51 = local_t2p_l86_e42fdd540d_26
        value_52 = value_51.cells[1]
        value_52 = value_52._value if not value_52._state else value_52.get()
        value_53 = value_52.cells[0]
        value_53 = value_53._value if not value_53._state else value_53.get()
        value_54 = value_53.cells[5]
        value_54 = value_54._value if not value_54._state else value_54.get()
        value_55 = local_t2p_l86_e42fdd540d_26
        value_56 = value_55.cells[1]
        value_56 = value_56._value if not value_56._state else value_56.get()
        value_57 = value_56.cells[0]
        value_57 = value_57._value if not value_57._state else value_57.get()
        value_58 = value_57.cells[6]
        value_58 = value_58._value if not value_58._state else value_58.get()
        value_59 = local_t2p_l86_e42fdd540d_26
        value_60 = value_59.cells[1]
        value_60 = value_60._value if not value_60._state else value_60.get()
        value_61 = value_60.cells[0]
        value_61 = value_61._value if not value_61._state else value_61.get()
        value_62 = value_61.cells[7]
        value_62 = value_62._value if not value_62._state else value_62.get()
        value_63 = local_t2p_l86_e42fdd540d_26
        value_64 = value_63.cells[1]
        value_64 = value_64._value if not value_64._state else value_64.get()
        value_65 = value_64.cells[1]
        value_65 = value_65._value if not value_65._state else value_65.get()
        value_66 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_7f9c90d52e(value_29, value_33, value_37, value_42, value_46, value_50, value_54, value_58, value_62, value_65)
        local_t2p_l87_b8501ed3b0_66 = _Cell(value_66)
        value_68 = local_t2p_l87_b8501ed3b0_66
        value_69 = value_68
        return value_69
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_64c1025126(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_64c1025126"
    if not _by_value:
        local_t2p_l88_53a4f681e3_0 = local_t2p_l88_53a4f681e3_0._value if not local_t2p_l88_53a4f681e3_0._state else local_t2p_l88_53a4f681e3_0.get()
        local_t2p_l89_8ab40717a2_1 = local_t2p_l89_8ab40717a2_1._value if not local_t2p_l89_8ab40717a2_1._state else local_t2p_l89_8ab40717a2_1.get()
        local_t2p_l90_7eadb0def4_2 = local_t2p_l90_7eadb0def4_2._value if not local_t2p_l90_7eadb0def4_2._state else local_t2p_l90_7eadb0def4_2.get()
    try:
        value_4 = local_t2p_l90_7eadb0def4_2
        value_5 = value_4 < 0.0
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l90_7eadb0def4_2
            value_8 = value_7 > 511.0
            value_6 = value_8
        value_9 = value_6
        if not value_6:
            value_10 = local_t2p_l90_7eadb0def4_2
            if 1.0 == 0.0:
                value_11 = float('nan')
            else:
                try:
                    value_11 = math.fmod(value_10, 1.0)
                except ValueError:
                    value_11 = float('nan')
            value_12 = value_11 != 0.0
            value_9 = value_12
        if value_9:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        else:
            pass
        value_13 = local_t2p_l89_8ab40717a2_1
        value_14 = value_13 == "r"
        if value_14:
            value_15 = local_t2p_l88_53a4f681e3_0
            value_16 = fn_t2p_rt_host_filesystem_ts_hostFilesystem_b28814317a(state, value_15, True)
            return value_16
        else:
            pass
        value_17 = local_t2p_l89_8ab40717a2_1
        value_18 = value_17 == "w"
        if value_18:
            value_19 = local_t2p_l88_53a4f681e3_0
            value_20 = local_t2p_l90_7eadb0def4_2
            value_21 = value_20
            if math.isnan(value_21):
                value_21 = 0
            elif math.isinf(value_21):
                value_21 = ((1 << 32) - 1) if value_21 > 0 else 0
            else:
                value_21 = int(value_21)
            value_22 = int(value_21) & ((1 << 32) - 1)
            value_23 = state._native.file_start('file_open', value_19, b'', value_22, "CreateOrTruncate", 0)
            if not value_23:
                raise PortableFault(1, "t2p: invalid native filesystem request")
            local_t2p_l91_73f9084c56_23 = value_23
            value_25 = local_t2p_l91_73f9084c56_23
            value_26 = value_25 & 4294967295
            value_27 = int(value_26) & ((1 << 64) - 1)
            value_28 = float(value_27)
            value_29 = local_t2p_l91_73f9084c56_23
            value_30 = 32
            value_30 &= 63
            if value_30 >= 64:
                value_31 = 0
            else:
                value_31 = value_29 >> value_30
            value_32 = int(value_31) & ((1 << 64) - 1)
            value_33 = float(value_32)
            value_34 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_28, value_33)
            local_t2p_l92_887e886a3b_34 = _Cell(value_34)
            value_36 = local_t2p_l92_887e886a3b_34
            value_37 = value_36
            return value_37
        else:
            pass
        value_38 = local_t2p_l89_8ab40717a2_1
        value_39 = value_38 == "wx"
        value_40 = value_39
        if not value_39:
            value_41 = local_t2p_l89_8ab40717a2_1
            value_42 = value_41 == "xw"
            value_40 = value_42
        if value_40:
            value_43 = local_t2p_l88_53a4f681e3_0
            value_44 = local_t2p_l90_7eadb0def4_2
            value_45 = value_44
            if math.isnan(value_45):
                value_45 = 0
            elif math.isinf(value_45):
                value_45 = ((1 << 32) - 1) if value_45 > 0 else 0
            else:
                value_45 = int(value_45)
            value_46 = int(value_45) & ((1 << 32) - 1)
            value_47 = state._native.file_start('file_open', value_43, b'', value_46, "CreateNew", 0)
            if not value_47:
                raise PortableFault(1, "t2p: invalid native filesystem request")
            local_t2p_l93_bae8f70828_47 = value_47
            value_49 = local_t2p_l93_bae8f70828_47
            value_50 = value_49 & 4294967295
            value_51 = int(value_50) & ((1 << 64) - 1)
            value_52 = float(value_51)
            value_53 = local_t2p_l93_bae8f70828_47
            value_54 = 32
            value_54 &= 63
            if value_54 >= 64:
                value_55 = 0
            else:
                value_55 = value_53 >> value_54
            value_56 = int(value_55) & ((1 << 64) - 1)
            value_57 = float(value_56)
            value_58 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_52, value_57)
            local_t2p_l94_457d2acd90_58 = _Cell(value_58)
            value_60 = local_t2p_l94_457d2acd90_58
            value_61 = value_60
            return value_61
        else:
            pass
        value_62 = local_t2p_l89_8ab40717a2_1
        value_63 = value_62 == "a"
        if value_63:
            value_64 = local_t2p_l88_53a4f681e3_0
            value_65 = local_t2p_l90_7eadb0def4_2
            value_66 = value_65
            if math.isnan(value_66):
                value_66 = 0
            elif math.isinf(value_66):
                value_66 = ((1 << 32) - 1) if value_66 > 0 else 0
            else:
                value_66 = int(value_66)
            value_67 = int(value_66) & ((1 << 32) - 1)
            value_68 = state._native.file_start('file_open', value_64, b'', value_67, "CreateOrAppend", 0)
            if not value_68:
                raise PortableFault(1, "t2p: invalid native filesystem request")
            local_t2p_l95_83189293b8_68 = value_68
            value_70 = local_t2p_l95_83189293b8_68
            value_71 = value_70 & 4294967295
            value_72 = int(value_71) & ((1 << 64) - 1)
            value_73 = float(value_72)
            value_74 = local_t2p_l95_83189293b8_68
            value_75 = 32
            value_75 &= 63
            if value_75 >= 64:
                value_76 = 0
            else:
                value_76 = value_74 >> value_75
            value_77 = int(value_76) & ((1 << 64) - 1)
            value_78 = float(value_77)
            value_79 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_73, value_78)
            local_t2p_l96_15cb31a92e_79 = _Cell(value_79)
            value_81 = local_t2p_l96_15cb31a92e_79
            value_82 = value_81
            return value_82
        else:
            pass
        value_83 = local_t2p_l89_8ab40717a2_1
        value_84 = value_83 == "r+"
        if value_84:
            value_85 = local_t2p_l88_53a4f681e3_0
            value_86 = local_t2p_l90_7eadb0def4_2
            value_87 = value_86
            if math.isnan(value_87):
                value_87 = 0
            elif math.isinf(value_87):
                value_87 = ((1 << 32) - 1) if value_87 > 0 else 0
            else:
                value_87 = int(value_87)
            value_88 = int(value_87) & ((1 << 32) - 1)
            value_89 = state._native.file_start('file_open', value_85, b'', value_88, "ExistingReadWrite", 0)
            if not value_89:
                raise PortableFault(1, "t2p: invalid native filesystem request")
            local_t2p_l97_710aa6b62f_89 = value_89
            value_91 = local_t2p_l97_710aa6b62f_89
            value_92 = value_91 & 4294967295
            value_93 = int(value_92) & ((1 << 64) - 1)
            value_94 = float(value_93)
            value_95 = local_t2p_l97_710aa6b62f_89
            value_96 = 32
            value_96 &= 63
            if value_96 >= 64:
                value_97 = 0
            else:
                value_97 = value_95 >> value_96
            value_98 = int(value_97) & ((1 << 64) - 1)
            value_99 = float(value_98)
            value_100 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_94, value_99)
            local_t2p_l98_fb80d8a83a_100 = _Cell(value_100)
            value_102 = local_t2p_l98_fb80d8a83a_100
            value_103 = value_102
            return value_103
        else:
            pass
        raise PortableFault(1, "t2p: invalid native filesystem request")
        return None
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_00e059c98f(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_00e059c98f"
    if not _by_value:
        local_t2p_l99_92f082e013_0 = local_t2p_l99_92f082e013_0._value if not local_t2p_l99_92f082e013_0._state else local_t2p_l99_92f082e013_0.get()
        local_t2p_l100_b145b592de_1 = local_t2p_l100_b145b592de_1._value if not local_t2p_l100_b145b592de_1._state else local_t2p_l100_b145b592de_1.get()
    try:
        value_3 = local_t2p_l99_92f082e013_0
        value_4 = local_t2p_l100_b145b592de_1
        value_5 = local_t2p_l100_b145b592de_1
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = len(value_6.cells)
        value_8 = int(value_7) & ((1 << 64) - 1)
        value_9 = float(value_8)
        value_10 = fn_t2p_rt_host_filesystem_ts_hostFilesystem_7de37fed98(state, value_3, value_4, 0.0, value_9, True)
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_7de37fed98(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_7de37fed98"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
        local_t2p_l102_cfdbf1cea5_1 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
        local_t2p_l103_c6600a5705_2 = local_t2p_l103_c6600a5705_2._value if not local_t2p_l103_c6600a5705_2._state else local_t2p_l103_c6600a5705_2.get()
        local_t2p_l104_7e36effbcb_3 = local_t2p_l104_7e36effbcb_3._value if not local_t2p_l104_7e36effbcb_3._state else local_t2p_l104_7e36effbcb_3.get()
    try:
        value_5 = local_t2p_l101_11840e347f_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        value_8 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_7, True)
        value_9 = local_t2p_l101_11840e347f_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
        value_12 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_11, True)
        value_13 = local_t2p_l103_c6600a5705_2
        value_14 = value_13 < 0.0
        value_15 = value_14
        if not value_14:
            value_16 = local_t2p_l104_7e36effbcb_3
            value_17 = value_16 < 0.0
            value_15 = value_17
        value_18 = value_15
        if not value_15:
            value_19 = local_t2p_l103_c6600a5705_2
            if 1.0 == 0.0:
                value_20 = float('nan')
            else:
                try:
                    value_20 = math.fmod(value_19, 1.0)
                except ValueError:
                    value_20 = float('nan')
            value_21 = value_20 != 0.0
            value_18 = value_21
        value_22 = value_18
        if not value_18:
            value_23 = local_t2p_l104_7e36effbcb_3
            if 1.0 == 0.0:
                value_24 = float('nan')
            else:
                try:
                    value_24 = math.fmod(value_23, 1.0)
                except ValueError:
                    value_24 = float('nan')
            value_25 = value_24 != 0.0
            value_22 = value_25
        value_26 = value_22
        if not value_22:
            value_27 = local_t2p_l103_c6600a5705_2
            value_28 = local_t2p_l102_cfdbf1cea5_1
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = len(value_29.cells)
            value_31 = int(value_30) & ((1 << 64) - 1)
            value_32 = float(value_31)
            value_33 = value_27 > value_32
            value_26 = value_33
        value_34 = value_26
        if not value_26:
            value_35 = local_t2p_l104_7e36effbcb_3
            value_36 = local_t2p_l102_cfdbf1cea5_1
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = len(value_37.cells)
            value_39 = int(value_38) & ((1 << 64) - 1)
            value_40 = float(value_39)
            value_41 = local_t2p_l103_c6600a5705_2
            value_42 = value_40 - value_41
            value_43 = value_35 > value_42
            value_34 = value_43
        if value_34:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        else:
            pass
        value_44 = local_t2p_l102_cfdbf1cea5_1
        local_t2p_l105_94afa48e74_44 = value_44
        value_46 = local_t2p_l101_11840e347f_0
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
        value_49 = value_48
        if math.isnan(value_49):
            value_49 = 0
        elif math.isinf(value_49):
            value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
        else:
            value_49 = int(value_49)
        value_50 = int(value_49) & ((1 << 64) - 1)
        value_51 = local_t2p_l101_11840e347f_0
        if value_51 is None:
            raise PortableFault(1, None)
        value_52 = value_51._value if not value_51._state else value_51.get()
        value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
        value_54 = value_53
        if math.isnan(value_54):
            value_54 = 0
        elif math.isinf(value_54):
            value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
        else:
            value_54 = int(value_54)
        value_55 = int(value_54) & ((1 << 64) - 1)
        value_56 = 32
        value_56 &= 63
        if value_56 >= 64:
            value_57 = 0
        else:
            value_57 = value_55 << value_56
        value_58 = int(value_57) & ((1 << 64) - 1)
        value_59 = value_50 | value_58
        value_60 = int(value_59) & ((1 << 64) - 1)
        value_61 = local_t2p_l105_94afa48e74_44
        if value_61 is None:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_62 = value_61._value if not value_61._state else value_61.get()
        value_63 = local_t2p_l103_c6600a5705_2
        value_64 = value_63
        if math.isnan(value_64):
            value_64 = 0
        elif math.isinf(value_64):
            value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
        else:
            value_64 = int(value_64)
        value_65 = int(value_64) & ((1 << 64) - 1)
        value_66 = local_t2p_l104_7e36effbcb_3
        value_67 = value_66
        if math.isnan(value_67):
            value_67 = 0
        elif math.isinf(value_67):
            value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
        else:
            value_67 = int(value_67)
        value_68 = int(value_67) & ((1 << 64) - 1)
        if value_65 < 0 or value_68 < 0 or value_65 > len(value_62.cells) or value_68 > len(value_62.cells) - value_65:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_69 = []
        for value_70 in range(value_65, value_65 + value_68):
            value_71 = value_62.cells[value_70]
            value_71 = value_71._value if not value_71._state else value_71.get()
            if not (0 <= value_71 <= 255) or value_71 % 1 != 0:
                raise PortableFault(1, "t2p: invalid native filesystem request")
            value_69.append(_Cell(int(value_71)))
        value_72 = _Vector(value_69, len(value_69))
        value_73 = bytes(cell.get() for cell in value_72.cells)
        value_74 = state._native.file_start('file_write_some', '', value_73, 0, '', value_60)
        if not value_74:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l106_ce297db04e_74 = value_74
        value_76 = local_t2p_l106_ce297db04e_74
        value_77 = value_76 & 4294967295
        value_78 = int(value_77) & ((1 << 64) - 1)
        value_79 = float(value_78)
        value_80 = local_t2p_l106_ce297db04e_74
        value_81 = 32
        value_81 &= 63
        if value_81 >= 64:
            value_82 = 0
        else:
            value_82 = value_80 >> value_81
        value_83 = int(value_82) & ((1 << 64) - 1)
        value_84 = float(value_83)
        value_85 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_79, value_84)
        local_t2p_l107_4e12ac27c8_85 = _Cell(value_85)
        value_87 = local_t2p_l107_4e12ac27c8_85
        value_88 = value_87
        return value_88
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_154c5f6afc(state, local_t2p_l108_d9cd7b3475_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_154c5f6afc"
    if not _by_value:
        local_t2p_l108_d9cd7b3475_0 = local_t2p_l108_d9cd7b3475_0._value if not local_t2p_l108_d9cd7b3475_0._state else local_t2p_l108_d9cd7b3475_0.get()
    try:
        value_2 = local_t2p_l108_d9cd7b3475_0
        value_3 = state._native.filesystem(value_2, b'', 0, 'RemoveTree', False)
        value_4 = _Tuple([_Cell(value_3[0]), _Cell(value_3[1]), _Cell(value_3[2]), _Cell(value_3[3]), _Cell(value_3[4]), _Cell(value_3[5]), _Cell(value_3[6]), _Cell(value_3[7])])
        local_t2p_l109_9cb708f1bd_4 = value_4
        value_6 = local_t2p_l109_9cb708f1bd_4
        value_7 = value_6.cells[0]
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = local_t2p_l109_9cb708f1bd_4
        value_9 = value_8.cells[1]
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = local_t2p_l109_9cb708f1bd_4
        value_11 = value_10.cells[2]
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = float(value_11)
        value_13 = local_t2p_l109_9cb708f1bd_4
        value_14 = value_13.cells[3]
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = local_t2p_l109_9cb708f1bd_4
        value_16 = value_15.cells[4]
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = local_t2p_l109_9cb708f1bd_4
        value_18 = value_17.cells[5]
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = local_t2p_l109_9cb708f1bd_4
        value_20 = value_19.cells[6]
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l109_9cb708f1bd_4
        value_22 = value_21.cells[7]
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_7, value_9, value_12, value_14, value_16, value_18, value_20, value_22)
        local_t2p_l110_ea352cdc7a_23 = _Cell(value_23)
        value_25 = local_t2p_l110_ea352cdc7a_23
        value_26 = value_25
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_13fe7fa469(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_13fe7fa469"
    if not _by_value:
        local_t2p_l111_90fcc95819_0 = local_t2p_l111_90fcc95819_0._value if not local_t2p_l111_90fcc95819_0._state else local_t2p_l111_90fcc95819_0.get()
        local_t2p_l112_d2555c70f0_1 = local_t2p_l112_d2555c70f0_1._value if not local_t2p_l112_d2555c70f0_1._state else local_t2p_l112_d2555c70f0_1.get()
    try:
        value_3 = local_t2p_l112_d2555c70f0_1
        value_4 = value_3 < 0.0
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l112_d2555c70f0_1
            value_7 = value_6 > 511.0
            value_5 = value_7
        value_8 = value_5
        if not value_5:
            value_9 = local_t2p_l112_d2555c70f0_1
            if 1.0 == 0.0:
                value_10 = float('nan')
            else:
                try:
                    value_10 = math.fmod(value_9, 1.0)
                except ValueError:
                    value_10 = float('nan')
            value_11 = value_10 != 0.0
            value_8 = value_11
        if value_8:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        else:
            pass
        value_12 = local_t2p_l111_90fcc95819_0
        value_13 = local_t2p_l112_d2555c70f0_1
        value_14 = value_13
        if math.isnan(value_14):
            value_14 = 0
        elif math.isinf(value_14):
            value_14 = ((1 << 32) - 1) if value_14 > 0 else 0
        else:
            value_14 = int(value_14)
        value_15 = int(value_14) & ((1 << 32) - 1)
        try:
            value_16 = state._native.file_open(value_12, value_15, "CreateNew")
        except (MemoryError, RuntimeError):
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_17 = _Tuple([_Cell(_Tuple([_Cell(value_16[0][0]), _Cell(value_16[0][1]), _Cell(value_16[0][2]), _Cell(value_16[0][3]), _Cell(value_16[0][4]), _Cell(value_16[0][5]), _Cell(value_16[0][6]), _Cell(value_16[0][7])])), _Cell(value_16[1])])
        local_t2p_l113_2af19f2002_17 = value_17
        value_19 = local_t2p_l113_2af19f2002_17
        value_20 = value_19.cells[0]
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = value_20.cells[0]
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = local_t2p_l113_2af19f2002_17
        value_23 = value_22.cells[0]
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = value_23.cells[1]
        value_24 = value_24._value if not value_24._state else value_24.get()
        value_25 = local_t2p_l113_2af19f2002_17
        value_26 = value_25.cells[0]
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = value_26.cells[2]
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = float(value_27)
        value_29 = local_t2p_l113_2af19f2002_17
        value_30 = value_29.cells[0]
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = value_30.cells[3]
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = local_t2p_l113_2af19f2002_17
        value_33 = value_32.cells[0]
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = value_33.cells[4]
        value_34 = value_34._value if not value_34._state else value_34.get()
        value_35 = local_t2p_l113_2af19f2002_17
        value_36 = value_35.cells[0]
        value_36 = value_36._value if not value_36._state else value_36.get()
        value_37 = value_36.cells[5]
        value_37 = value_37._value if not value_37._state else value_37.get()
        value_38 = local_t2p_l113_2af19f2002_17
        value_39 = value_38.cells[0]
        value_39 = value_39._value if not value_39._state else value_39.get()
        value_40 = value_39.cells[6]
        value_40 = value_40._value if not value_40._state else value_40.get()
        value_41 = local_t2p_l113_2af19f2002_17
        value_42 = value_41.cells[0]
        value_42 = value_42._value if not value_42._state else value_42.get()
        value_43 = value_42.cells[7]
        value_43 = value_43._value if not value_43._state else value_43.get()
        value_44 = local_t2p_l113_2af19f2002_17
        value_45 = value_44.cells[1]
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = value_45 & 4294967295
        value_47 = int(value_46) & ((1 << 64) - 1)
        value_48 = float(value_47)
        value_49 = local_t2p_l113_2af19f2002_17
        value_50 = value_49.cells[1]
        value_50 = value_50._value if not value_50._state else value_50.get()
        value_51 = 32
        value_51 &= 63
        if value_51 >= 64:
            value_52 = 0
        else:
            value_52 = value_50 >> value_51
        value_53 = int(value_52) & ((1 << 64) - 1)
        value_54 = float(value_53)
        value_55 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(True, value_21, value_24, value_28, value_31, value_34, value_37, value_40, value_43, value_48, value_54)
        local_t2p_l114_c1b047f1d0_55 = _Cell(value_55)
        value_57 = local_t2p_l114_c1b047f1d0_55
        value_58 = value_57
        return value_58
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, local_t2p_l115_7d3eede67d_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc"
    if not _by_value:
        local_t2p_l115_7d3eede67d_0 = local_t2p_l115_7d3eede67d_0._value if not local_t2p_l115_7d3eede67d_0._state else local_t2p_l115_7d3eede67d_0.get()
    try:
        value_2 = local_t2p_l115_7d3eede67d_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_4, True)
        value_6 = local_t2p_l115_7d3eede67d_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_8, True)
        value_10 = local_t2p_l115_7d3eede67d_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = value_12
        if math.isnan(value_13):
            value_13 = 0
        elif math.isinf(value_13):
            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
        else:
            value_13 = int(value_13)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = local_t2p_l115_7d3eede67d_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = value_17
        if math.isnan(value_18):
            value_18 = 0
        elif math.isinf(value_18):
            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
        else:
            value_18 = int(value_18)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = 32
        value_20 &= 63
        if value_20 >= 64:
            value_21 = 0
        else:
            value_21 = value_19 << value_20
        value_22 = int(value_21) & ((1 << 64) - 1)
        value_23 = value_14 | value_22
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = state._native.file_capture(value_24, True)
        if value_25 is None:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_26 = state._native.file_close(value_25)
        value_27 = _Tuple([_Cell(value_26[0]), _Cell(value_26[1]), _Cell(value_26[2]), _Cell(value_26[3]), _Cell(value_26[4]), _Cell(value_26[5]), _Cell(value_26[6]), _Cell(value_26[7])])
        local_t2p_l116_1b5eaeac14_27 = value_27
        value_29 = local_t2p_l116_1b5eaeac14_27
        value_30 = value_29.cells[0]
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = local_t2p_l116_1b5eaeac14_27
        value_32 = value_31.cells[1]
        value_32 = value_32._value if not value_32._state else value_32.get()
        value_33 = local_t2p_l116_1b5eaeac14_27
        value_34 = value_33.cells[2]
        value_34 = value_34._value if not value_34._state else value_34.get()
        value_35 = float(value_34)
        value_36 = local_t2p_l116_1b5eaeac14_27
        value_37 = value_36.cells[3]
        value_37 = value_37._value if not value_37._state else value_37.get()
        value_38 = local_t2p_l116_1b5eaeac14_27
        value_39 = value_38.cells[4]
        value_39 = value_39._value if not value_39._state else value_39.get()
        value_40 = local_t2p_l116_1b5eaeac14_27
        value_41 = value_40.cells[5]
        value_41 = value_41._value if not value_41._state else value_41.get()
        value_42 = local_t2p_l116_1b5eaeac14_27
        value_43 = value_42.cells[6]
        value_43 = value_43._value if not value_43._state else value_43.get()
        value_44 = local_t2p_l116_1b5eaeac14_27
        value_45 = value_44.cells[7]
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_30, value_32, value_35, value_37, value_39, value_41, value_43, value_45)
        local_t2p_l117_eddef7ff3e_46 = _Cell(value_46)
        value_48 = local_t2p_l117_eddef7ff3e_46
        value_49 = value_48
        return value_49
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_ae203837cb(state, local_t2p_l118_0f6ac37989_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_ae203837cb"
    if not _by_value:
        local_t2p_l118_0f6ac37989_0 = local_t2p_l118_0f6ac37989_0._value if not local_t2p_l118_0f6ac37989_0._state else local_t2p_l118_0f6ac37989_0.get()
    try:
        value_2 = local_t2p_l118_0f6ac37989_0
        value_3 = state._native.filesystem(value_2, b'', 0, "InspectLink", False)
        value_4 = _Tuple([_Cell(value_3[0]), _Cell(value_3[1]), _Cell(value_3[2]), _Cell(value_3[3]), _Cell(value_3[4]), _Cell(value_3[5]), _Cell(value_3[6]), _Cell(value_3[7])])
        local_t2p_l119_ee62bc8e3f_4 = value_4
        value_6 = local_t2p_l119_ee62bc8e3f_4
        value_7 = value_6.cells[0]
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = local_t2p_l119_ee62bc8e3f_4
        value_9 = value_8.cells[1]
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = local_t2p_l119_ee62bc8e3f_4
        value_11 = value_10.cells[2]
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = float(value_11)
        value_13 = local_t2p_l119_ee62bc8e3f_4
        value_14 = value_13.cells[3]
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = local_t2p_l119_ee62bc8e3f_4
        value_16 = value_15.cells[4]
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = local_t2p_l119_ee62bc8e3f_4
        value_18 = value_17.cells[5]
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = local_t2p_l119_ee62bc8e3f_4
        value_20 = value_19.cells[6]
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l119_ee62bc8e3f_4
        value_22 = value_21.cells[7]
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_7, value_9, value_12, value_14, value_16, value_18, value_20, value_22)
        local_t2p_l120_83e9545801_23 = _Cell(value_23)
        value_25 = local_t2p_l120_83e9545801_23
        value_26 = value_25
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_4af1157aac(state, local_t2p_l121_e79894b9e9_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_4af1157aac"
    if not _by_value:
        local_t2p_l121_e79894b9e9_0 = local_t2p_l121_e79894b9e9_0._value if not local_t2p_l121_e79894b9e9_0._state else local_t2p_l121_e79894b9e9_0.get()
    try:
        value_2 = local_t2p_l121_e79894b9e9_0
        value_3 = state._native.filesystem(value_2, b'', 0, "Unlink", False)
        value_4 = _Tuple([_Cell(value_3[0]), _Cell(value_3[1]), _Cell(value_3[2]), _Cell(value_3[3]), _Cell(value_3[4]), _Cell(value_3[5]), _Cell(value_3[6]), _Cell(value_3[7])])
        local_t2p_l122_6062ad4e09_4 = value_4
        value_6 = local_t2p_l122_6062ad4e09_4
        value_7 = value_6.cells[0]
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = local_t2p_l122_6062ad4e09_4
        value_9 = value_8.cells[1]
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = local_t2p_l122_6062ad4e09_4
        value_11 = value_10.cells[2]
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = float(value_11)
        value_13 = local_t2p_l122_6062ad4e09_4
        value_14 = value_13.cells[3]
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = local_t2p_l122_6062ad4e09_4
        value_16 = value_15.cells[4]
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = local_t2p_l122_6062ad4e09_4
        value_18 = value_17.cells[5]
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = local_t2p_l122_6062ad4e09_4
        value_20 = value_19.cells[6]
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l122_6062ad4e09_4
        value_22 = value_21.cells[7]
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_7, value_9, value_12, value_14, value_16, value_18, value_20, value_22)
        local_t2p_l123_b768544202_23 = _Cell(value_23)
        value_25 = local_t2p_l123_b768544202_23
        value_26 = value_25
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_41241340de(state, local_t2p_l124_90f030d837_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_41241340de"
    if not _by_value:
        local_t2p_l124_90f030d837_0 = local_t2p_l124_90f030d837_0._value if not local_t2p_l124_90f030d837_0._state else local_t2p_l124_90f030d837_0.get()
    try:
        value_2 = local_t2p_l124_90f030d837_0
        value_3 = state._native.filesystem(value_2, b'', 0, "RemoveDirectory", False)
        value_4 = _Tuple([_Cell(value_3[0]), _Cell(value_3[1]), _Cell(value_3[2]), _Cell(value_3[3]), _Cell(value_3[4]), _Cell(value_3[5]), _Cell(value_3[6]), _Cell(value_3[7])])
        local_t2p_l125_dfc203f750_4 = value_4
        value_6 = local_t2p_l125_dfc203f750_4
        value_7 = value_6.cells[0]
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = local_t2p_l125_dfc203f750_4
        value_9 = value_8.cells[1]
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = local_t2p_l125_dfc203f750_4
        value_11 = value_10.cells[2]
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = float(value_11)
        value_13 = local_t2p_l125_dfc203f750_4
        value_14 = value_13.cells[3]
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = local_t2p_l125_dfc203f750_4
        value_16 = value_15.cells[4]
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = local_t2p_l125_dfc203f750_4
        value_18 = value_17.cells[5]
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = local_t2p_l125_dfc203f750_4
        value_20 = value_19.cells[6]
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l125_dfc203f750_4
        value_22 = value_21.cells[7]
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_7, value_9, value_12, value_14, value_16, value_18, value_20, value_22)
        local_t2p_l126_a538c967b7_23 = _Cell(value_23)
        value_25 = local_t2p_l126_a538c967b7_23
        value_26 = value_25
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765"
    if not _by_value:
        local_t2p_l127_ca7e0756c7_0 = local_t2p_l127_ca7e0756c7_0._value if not local_t2p_l127_ca7e0756c7_0._state else local_t2p_l127_ca7e0756c7_0.get()
        local_t2p_l128_3a025aedb1_1 = local_t2p_l128_3a025aedb1_1._value if not local_t2p_l128_3a025aedb1_1._state else local_t2p_l128_3a025aedb1_1.get()
        local_t2p_l129_56603719a4_2 = local_t2p_l129_56603719a4_2._value if not local_t2p_l129_56603719a4_2._state else local_t2p_l129_56603719a4_2.get()
    try:
        value_4 = local_t2p_l128_3a025aedb1_1
        value_5 = value_4 < 0.0
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l128_3a025aedb1_1
            value_8 = value_7 > 511.0
            value_6 = value_8
        value_9 = value_6
        if not value_6:
            value_10 = local_t2p_l128_3a025aedb1_1
            if 1.0 == 0.0:
                value_11 = float('nan')
            else:
                try:
                    value_11 = math.fmod(value_10, 1.0)
                except ValueError:
                    value_11 = float('nan')
            value_12 = value_11 != 0.0
            value_9 = value_12
        if value_9:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        else:
            pass
        value_13 = local_t2p_l129_56603719a4_2
        value_14 = value_13 == "a"
        if value_14:
            value_15 = local_t2p_l127_ca7e0756c7_0
            value_16 = local_t2p_l128_3a025aedb1_1
            value_17 = value_16
            if math.isnan(value_17):
                value_17 = 0
            elif math.isinf(value_17):
                value_17 = ((1 << 32) - 1) if value_17 > 0 else 0
            else:
                value_17 = int(value_17)
            value_18 = int(value_17) & ((1 << 32) - 1)
            try:
                value_19 = state._native.file_open(value_15, value_18, "CreateOrAppend")
            except (MemoryError, RuntimeError):
                raise PortableFault(1, "t2p: invalid native filesystem request")
            value_20 = _Tuple([_Cell(_Tuple([_Cell(value_19[0][0]), _Cell(value_19[0][1]), _Cell(value_19[0][2]), _Cell(value_19[0][3]), _Cell(value_19[0][4]), _Cell(value_19[0][5]), _Cell(value_19[0][6]), _Cell(value_19[0][7])])), _Cell(value_19[1])])
            local_t2p_l130_57da4bd172_20 = value_20
            value_22 = local_t2p_l130_57da4bd172_20
            value_23 = value_22.cells[0]
            value_23 = value_23._value if not value_23._state else value_23.get()
            value_24 = value_23.cells[0]
            value_24 = value_24._value if not value_24._state else value_24.get()
            value_25 = local_t2p_l130_57da4bd172_20
            value_26 = value_25.cells[0]
            value_26 = value_26._value if not value_26._state else value_26.get()
            value_27 = value_26.cells[1]
            value_27 = value_27._value if not value_27._state else value_27.get()
            value_28 = local_t2p_l130_57da4bd172_20
            value_29 = value_28.cells[0]
            value_29 = value_29._value if not value_29._state else value_29.get()
            value_30 = value_29.cells[2]
            value_30 = value_30._value if not value_30._state else value_30.get()
            value_31 = float(value_30)
            value_32 = local_t2p_l130_57da4bd172_20
            value_33 = value_32.cells[0]
            value_33 = value_33._value if not value_33._state else value_33.get()
            value_34 = value_33.cells[3]
            value_34 = value_34._value if not value_34._state else value_34.get()
            value_35 = local_t2p_l130_57da4bd172_20
            value_36 = value_35.cells[0]
            value_36 = value_36._value if not value_36._state else value_36.get()
            value_37 = value_36.cells[4]
            value_37 = value_37._value if not value_37._state else value_37.get()
            value_38 = local_t2p_l130_57da4bd172_20
            value_39 = value_38.cells[0]
            value_39 = value_39._value if not value_39._state else value_39.get()
            value_40 = value_39.cells[5]
            value_40 = value_40._value if not value_40._state else value_40.get()
            value_41 = local_t2p_l130_57da4bd172_20
            value_42 = value_41.cells[0]
            value_42 = value_42._value if not value_42._state else value_42.get()
            value_43 = value_42.cells[6]
            value_43 = value_43._value if not value_43._state else value_43.get()
            value_44 = local_t2p_l130_57da4bd172_20
            value_45 = value_44.cells[0]
            value_45 = value_45._value if not value_45._state else value_45.get()
            value_46 = value_45.cells[7]
            value_46 = value_46._value if not value_46._state else value_46.get()
            value_47 = local_t2p_l130_57da4bd172_20
            value_48 = value_47.cells[1]
            value_48 = value_48._value if not value_48._state else value_48.get()
            value_49 = value_48 & 4294967295
            value_50 = int(value_49) & ((1 << 64) - 1)
            value_51 = float(value_50)
            value_52 = local_t2p_l130_57da4bd172_20
            value_53 = value_52.cells[1]
            value_53 = value_53._value if not value_53._state else value_53.get()
            value_54 = 32
            value_54 &= 63
            if value_54 >= 64:
                value_55 = 0
            else:
                value_55 = value_53 >> value_54
            value_56 = int(value_55) & ((1 << 64) - 1)
            value_57 = float(value_56)
            value_58 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(True, value_24, value_27, value_31, value_34, value_37, value_40, value_43, value_46, value_51, value_57)
            local_t2p_l131_8161343142_58 = _Cell(value_58)
            value_60 = local_t2p_l131_8161343142_58
            value_61 = value_60
            return value_61
        else:
            pass
        value_62 = local_t2p_l129_56603719a4_2
        value_63 = value_62 == "w"
        if value_63:
            value_64 = local_t2p_l127_ca7e0756c7_0
            value_65 = local_t2p_l128_3a025aedb1_1
            value_66 = value_65
            if math.isnan(value_66):
                value_66 = 0
            elif math.isinf(value_66):
                value_66 = ((1 << 32) - 1) if value_66 > 0 else 0
            else:
                value_66 = int(value_66)
            value_67 = int(value_66) & ((1 << 32) - 1)
            try:
                value_68 = state._native.file_open(value_64, value_67, "CreateOrTruncate")
            except (MemoryError, RuntimeError):
                raise PortableFault(1, "t2p: invalid native filesystem request")
            value_69 = _Tuple([_Cell(_Tuple([_Cell(value_68[0][0]), _Cell(value_68[0][1]), _Cell(value_68[0][2]), _Cell(value_68[0][3]), _Cell(value_68[0][4]), _Cell(value_68[0][5]), _Cell(value_68[0][6]), _Cell(value_68[0][7])])), _Cell(value_68[1])])
            local_t2p_l132_5f21fb8a24_69 = value_69
            value_71 = local_t2p_l132_5f21fb8a24_69
            value_72 = value_71.cells[0]
            value_72 = value_72._value if not value_72._state else value_72.get()
            value_73 = value_72.cells[0]
            value_73 = value_73._value if not value_73._state else value_73.get()
            value_74 = local_t2p_l132_5f21fb8a24_69
            value_75 = value_74.cells[0]
            value_75 = value_75._value if not value_75._state else value_75.get()
            value_76 = value_75.cells[1]
            value_76 = value_76._value if not value_76._state else value_76.get()
            value_77 = local_t2p_l132_5f21fb8a24_69
            value_78 = value_77.cells[0]
            value_78 = value_78._value if not value_78._state else value_78.get()
            value_79 = value_78.cells[2]
            value_79 = value_79._value if not value_79._state else value_79.get()
            value_80 = float(value_79)
            value_81 = local_t2p_l132_5f21fb8a24_69
            value_82 = value_81.cells[0]
            value_82 = value_82._value if not value_82._state else value_82.get()
            value_83 = value_82.cells[3]
            value_83 = value_83._value if not value_83._state else value_83.get()
            value_84 = local_t2p_l132_5f21fb8a24_69
            value_85 = value_84.cells[0]
            value_85 = value_85._value if not value_85._state else value_85.get()
            value_86 = value_85.cells[4]
            value_86 = value_86._value if not value_86._state else value_86.get()
            value_87 = local_t2p_l132_5f21fb8a24_69
            value_88 = value_87.cells[0]
            value_88 = value_88._value if not value_88._state else value_88.get()
            value_89 = value_88.cells[5]
            value_89 = value_89._value if not value_89._state else value_89.get()
            value_90 = local_t2p_l132_5f21fb8a24_69
            value_91 = value_90.cells[0]
            value_91 = value_91._value if not value_91._state else value_91.get()
            value_92 = value_91.cells[6]
            value_92 = value_92._value if not value_92._state else value_92.get()
            value_93 = local_t2p_l132_5f21fb8a24_69
            value_94 = value_93.cells[0]
            value_94 = value_94._value if not value_94._state else value_94.get()
            value_95 = value_94.cells[7]
            value_95 = value_95._value if not value_95._state else value_95.get()
            value_96 = local_t2p_l132_5f21fb8a24_69
            value_97 = value_96.cells[1]
            value_97 = value_97._value if not value_97._state else value_97.get()
            value_98 = value_97 & 4294967295
            value_99 = int(value_98) & ((1 << 64) - 1)
            value_100 = float(value_99)
            value_101 = local_t2p_l132_5f21fb8a24_69
            value_102 = value_101.cells[1]
            value_102 = value_102._value if not value_102._state else value_102.get()
            value_103 = 32
            value_103 &= 63
            if value_103 >= 64:
                value_104 = 0
            else:
                value_104 = value_102 >> value_103
            value_105 = int(value_104) & ((1 << 64) - 1)
            value_106 = float(value_105)
            value_107 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(True, value_73, value_76, value_80, value_83, value_86, value_89, value_92, value_95, value_100, value_106)
            local_t2p_l133_93c8fd8dd5_107 = _Cell(value_107)
            value_109 = local_t2p_l133_93c8fd8dd5_107
            value_110 = value_109
            return value_110
        else:
            pass
        value_111 = local_t2p_l129_56603719a4_2
        value_112 = value_111 == "wx"
        value_113 = value_112
        if not value_112:
            value_114 = local_t2p_l129_56603719a4_2
            value_115 = value_114 == "xw"
            value_113 = value_115
        if value_113:
            value_116 = local_t2p_l127_ca7e0756c7_0
            value_117 = local_t2p_l128_3a025aedb1_1
            value_118 = value_117
            if math.isnan(value_118):
                value_118 = 0
            elif math.isinf(value_118):
                value_118 = ((1 << 32) - 1) if value_118 > 0 else 0
            else:
                value_118 = int(value_118)
            value_119 = int(value_118) & ((1 << 32) - 1)
            try:
                value_120 = state._native.file_open(value_116, value_119, "CreateNew")
            except (MemoryError, RuntimeError):
                raise PortableFault(1, "t2p: invalid native filesystem request")
            value_121 = _Tuple([_Cell(_Tuple([_Cell(value_120[0][0]), _Cell(value_120[0][1]), _Cell(value_120[0][2]), _Cell(value_120[0][3]), _Cell(value_120[0][4]), _Cell(value_120[0][5]), _Cell(value_120[0][6]), _Cell(value_120[0][7])])), _Cell(value_120[1])])
            local_t2p_l134_a802cd0be7_121 = value_121
            value_123 = local_t2p_l134_a802cd0be7_121
            value_124 = value_123.cells[0]
            value_124 = value_124._value if not value_124._state else value_124.get()
            value_125 = value_124.cells[0]
            value_125 = value_125._value if not value_125._state else value_125.get()
            value_126 = local_t2p_l134_a802cd0be7_121
            value_127 = value_126.cells[0]
            value_127 = value_127._value if not value_127._state else value_127.get()
            value_128 = value_127.cells[1]
            value_128 = value_128._value if not value_128._state else value_128.get()
            value_129 = local_t2p_l134_a802cd0be7_121
            value_130 = value_129.cells[0]
            value_130 = value_130._value if not value_130._state else value_130.get()
            value_131 = value_130.cells[2]
            value_131 = value_131._value if not value_131._state else value_131.get()
            value_132 = float(value_131)
            value_133 = local_t2p_l134_a802cd0be7_121
            value_134 = value_133.cells[0]
            value_134 = value_134._value if not value_134._state else value_134.get()
            value_135 = value_134.cells[3]
            value_135 = value_135._value if not value_135._state else value_135.get()
            value_136 = local_t2p_l134_a802cd0be7_121
            value_137 = value_136.cells[0]
            value_137 = value_137._value if not value_137._state else value_137.get()
            value_138 = value_137.cells[4]
            value_138 = value_138._value if not value_138._state else value_138.get()
            value_139 = local_t2p_l134_a802cd0be7_121
            value_140 = value_139.cells[0]
            value_140 = value_140._value if not value_140._state else value_140.get()
            value_141 = value_140.cells[5]
            value_141 = value_141._value if not value_141._state else value_141.get()
            value_142 = local_t2p_l134_a802cd0be7_121
            value_143 = value_142.cells[0]
            value_143 = value_143._value if not value_143._state else value_143.get()
            value_144 = value_143.cells[6]
            value_144 = value_144._value if not value_144._state else value_144.get()
            value_145 = local_t2p_l134_a802cd0be7_121
            value_146 = value_145.cells[0]
            value_146 = value_146._value if not value_146._state else value_146.get()
            value_147 = value_146.cells[7]
            value_147 = value_147._value if not value_147._state else value_147.get()
            value_148 = local_t2p_l134_a802cd0be7_121
            value_149 = value_148.cells[1]
            value_149 = value_149._value if not value_149._state else value_149.get()
            value_150 = value_149 & 4294967295
            value_151 = int(value_150) & ((1 << 64) - 1)
            value_152 = float(value_151)
            value_153 = local_t2p_l134_a802cd0be7_121
            value_154 = value_153.cells[1]
            value_154 = value_154._value if not value_154._state else value_154.get()
            value_155 = 32
            value_155 &= 63
            if value_155 >= 64:
                value_156 = 0
            else:
                value_156 = value_154 >> value_155
            value_157 = int(value_156) & ((1 << 64) - 1)
            value_158 = float(value_157)
            value_159 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(True, value_125, value_128, value_132, value_135, value_138, value_141, value_144, value_147, value_152, value_158)
            local_t2p_l135_096085a258_159 = _Cell(value_159)
            value_161 = local_t2p_l135_096085a258_159
            value_162 = value_161
            return value_162
        else:
            pass
        value_163 = local_t2p_l129_56603719a4_2
        value_164 = value_163 == "r+"
        if value_164:
            value_165 = local_t2p_l127_ca7e0756c7_0
            value_166 = local_t2p_l128_3a025aedb1_1
            value_167 = value_166
            if math.isnan(value_167):
                value_167 = 0
            elif math.isinf(value_167):
                value_167 = ((1 << 32) - 1) if value_167 > 0 else 0
            else:
                value_167 = int(value_167)
            value_168 = int(value_167) & ((1 << 32) - 1)
            try:
                value_169 = state._native.file_open(value_165, value_168, "ExistingReadWrite")
            except (MemoryError, RuntimeError):
                raise PortableFault(1, "t2p: invalid native filesystem request")
            value_170 = _Tuple([_Cell(_Tuple([_Cell(value_169[0][0]), _Cell(value_169[0][1]), _Cell(value_169[0][2]), _Cell(value_169[0][3]), _Cell(value_169[0][4]), _Cell(value_169[0][5]), _Cell(value_169[0][6]), _Cell(value_169[0][7])])), _Cell(value_169[1])])
            local_t2p_l136_ae846fa7aa_170 = value_170
            value_172 = local_t2p_l136_ae846fa7aa_170
            value_173 = value_172.cells[0]
            value_173 = value_173._value if not value_173._state else value_173.get()
            value_174 = value_173.cells[0]
            value_174 = value_174._value if not value_174._state else value_174.get()
            value_175 = local_t2p_l136_ae846fa7aa_170
            value_176 = value_175.cells[0]
            value_176 = value_176._value if not value_176._state else value_176.get()
            value_177 = value_176.cells[1]
            value_177 = value_177._value if not value_177._state else value_177.get()
            value_178 = local_t2p_l136_ae846fa7aa_170
            value_179 = value_178.cells[0]
            value_179 = value_179._value if not value_179._state else value_179.get()
            value_180 = value_179.cells[2]
            value_180 = value_180._value if not value_180._state else value_180.get()
            value_181 = float(value_180)
            value_182 = local_t2p_l136_ae846fa7aa_170
            value_183 = value_182.cells[0]
            value_183 = value_183._value if not value_183._state else value_183.get()
            value_184 = value_183.cells[3]
            value_184 = value_184._value if not value_184._state else value_184.get()
            value_185 = local_t2p_l136_ae846fa7aa_170
            value_186 = value_185.cells[0]
            value_186 = value_186._value if not value_186._state else value_186.get()
            value_187 = value_186.cells[4]
            value_187 = value_187._value if not value_187._state else value_187.get()
            value_188 = local_t2p_l136_ae846fa7aa_170
            value_189 = value_188.cells[0]
            value_189 = value_189._value if not value_189._state else value_189.get()
            value_190 = value_189.cells[5]
            value_190 = value_190._value if not value_190._state else value_190.get()
            value_191 = local_t2p_l136_ae846fa7aa_170
            value_192 = value_191.cells[0]
            value_192 = value_192._value if not value_192._state else value_192.get()
            value_193 = value_192.cells[6]
            value_193 = value_193._value if not value_193._state else value_193.get()
            value_194 = local_t2p_l136_ae846fa7aa_170
            value_195 = value_194.cells[0]
            value_195 = value_195._value if not value_195._state else value_195.get()
            value_196 = value_195.cells[7]
            value_196 = value_196._value if not value_196._state else value_196.get()
            value_197 = local_t2p_l136_ae846fa7aa_170
            value_198 = value_197.cells[1]
            value_198 = value_198._value if not value_198._state else value_198.get()
            value_199 = value_198 & 4294967295
            value_200 = int(value_199) & ((1 << 64) - 1)
            value_201 = float(value_200)
            value_202 = local_t2p_l136_ae846fa7aa_170
            value_203 = value_202.cells[1]
            value_203 = value_203._value if not value_203._state else value_203.get()
            value_204 = 32
            value_204 &= 63
            if value_204 >= 64:
                value_205 = 0
            else:
                value_205 = value_203 >> value_204
            value_206 = int(value_205) & ((1 << 64) - 1)
            value_207 = float(value_206)
            value_208 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(True, value_174, value_177, value_181, value_184, value_187, value_190, value_193, value_196, value_201, value_207)
            local_t2p_l137_81d478ef98_208 = _Cell(value_208)
            value_210 = local_t2p_l137_81d478ef98_208
            value_211 = value_210
            return value_211
        else:
            pass
        value_212 = local_t2p_l129_56603719a4_2
        value_213 = value_212 == "r"
        if value_213:
            value_214 = local_t2p_l127_ca7e0756c7_0
            value_215 = local_t2p_l128_3a025aedb1_1
            value_216 = value_215
            if math.isnan(value_216):
                value_216 = 0
            elif math.isinf(value_216):
                value_216 = ((1 << 32) - 1) if value_216 > 0 else 0
            else:
                value_216 = int(value_216)
            value_217 = int(value_216) & ((1 << 32) - 1)
            try:
                value_218 = state._native.file_open(value_214, value_217, "ExistingReadOnly")
            except (MemoryError, RuntimeError):
                raise PortableFault(1, "t2p: invalid native filesystem request")
            value_219 = _Tuple([_Cell(_Tuple([_Cell(value_218[0][0]), _Cell(value_218[0][1]), _Cell(value_218[0][2]), _Cell(value_218[0][3]), _Cell(value_218[0][4]), _Cell(value_218[0][5]), _Cell(value_218[0][6]), _Cell(value_218[0][7])])), _Cell(value_218[1])])
            local_t2p_l138_ca7e7b6362_219 = value_219
            value_221 = local_t2p_l138_ca7e7b6362_219
            value_222 = value_221.cells[0]
            value_222 = value_222._value if not value_222._state else value_222.get()
            value_223 = value_222.cells[0]
            value_223 = value_223._value if not value_223._state else value_223.get()
            value_224 = local_t2p_l138_ca7e7b6362_219
            value_225 = value_224.cells[0]
            value_225 = value_225._value if not value_225._state else value_225.get()
            value_226 = value_225.cells[1]
            value_226 = value_226._value if not value_226._state else value_226.get()
            value_227 = local_t2p_l138_ca7e7b6362_219
            value_228 = value_227.cells[0]
            value_228 = value_228._value if not value_228._state else value_228.get()
            value_229 = value_228.cells[2]
            value_229 = value_229._value if not value_229._state else value_229.get()
            value_230 = float(value_229)
            value_231 = local_t2p_l138_ca7e7b6362_219
            value_232 = value_231.cells[0]
            value_232 = value_232._value if not value_232._state else value_232.get()
            value_233 = value_232.cells[3]
            value_233 = value_233._value if not value_233._state else value_233.get()
            value_234 = local_t2p_l138_ca7e7b6362_219
            value_235 = value_234.cells[0]
            value_235 = value_235._value if not value_235._state else value_235.get()
            value_236 = value_235.cells[4]
            value_236 = value_236._value if not value_236._state else value_236.get()
            value_237 = local_t2p_l138_ca7e7b6362_219
            value_238 = value_237.cells[0]
            value_238 = value_238._value if not value_238._state else value_238.get()
            value_239 = value_238.cells[5]
            value_239 = value_239._value if not value_239._state else value_239.get()
            value_240 = local_t2p_l138_ca7e7b6362_219
            value_241 = value_240.cells[0]
            value_241 = value_241._value if not value_241._state else value_241.get()
            value_242 = value_241.cells[6]
            value_242 = value_242._value if not value_242._state else value_242.get()
            value_243 = local_t2p_l138_ca7e7b6362_219
            value_244 = value_243.cells[0]
            value_244 = value_244._value if not value_244._state else value_244.get()
            value_245 = value_244.cells[7]
            value_245 = value_245._value if not value_245._state else value_245.get()
            value_246 = local_t2p_l138_ca7e7b6362_219
            value_247 = value_246.cells[1]
            value_247 = value_247._value if not value_247._state else value_247.get()
            value_248 = value_247 & 4294967295
            value_249 = int(value_248) & ((1 << 64) - 1)
            value_250 = float(value_249)
            value_251 = local_t2p_l138_ca7e7b6362_219
            value_252 = value_251.cells[1]
            value_252 = value_252._value if not value_252._state else value_252.get()
            value_253 = 32
            value_253 &= 63
            if value_253 >= 64:
                value_254 = 0
            else:
                value_254 = value_252 >> value_253
            value_255 = int(value_254) & ((1 << 64) - 1)
            value_256 = float(value_255)
            value_257 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(True, value_223, value_226, value_230, value_233, value_236, value_239, value_242, value_245, value_250, value_256)
            local_t2p_l139_5521bc3a57_257 = _Cell(value_257)
            value_259 = local_t2p_l139_5521bc3a57_257
            value_260 = value_259
            return value_260
        else:
            pass
        raise PortableFault(1, "t2p: invalid native filesystem request")
        value_261 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(False, "", "", 0.0, "", "", "", "", "", 0.0, 0.0)
        local_t2p_l140_e536a2cffc_261 = _Cell(value_261)
        value_263 = local_t2p_l140_e536a2cffc_261
        value_264 = value_263
        return value_264
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_398109413a(state, local_t2p_l141_870182163f_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_398109413a"
    if not _by_value:
        local_t2p_l141_870182163f_0 = local_t2p_l141_870182163f_0._value if not local_t2p_l141_870182163f_0._state else local_t2p_l141_870182163f_0.get()
    try:
        value_2 = local_t2p_l141_870182163f_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_4, True)
        value_6 = local_t2p_l141_870182163f_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_8, True)
        value_10 = local_t2p_l141_870182163f_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = value_12
        if math.isnan(value_13):
            value_13 = 0
        elif math.isinf(value_13):
            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
        else:
            value_13 = int(value_13)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = local_t2p_l141_870182163f_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = value_17
        if math.isnan(value_18):
            value_18 = 0
        elif math.isinf(value_18):
            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
        else:
            value_18 = int(value_18)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = 32
        value_20 &= 63
        if value_20 >= 64:
            value_21 = 0
        else:
            value_21 = value_19 << value_20
        value_22 = int(value_21) & ((1 << 64) - 1)
        value_23 = value_14 | value_22
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = state._native.file_capture(value_24, False)
        if value_25 is None:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_26 = state._native.file_sync(value_25)
        value_27 = _Tuple([_Cell(value_26[0]), _Cell(value_26[1]), _Cell(value_26[2]), _Cell(value_26[3]), _Cell(value_26[4]), _Cell(value_26[5]), _Cell(value_26[6]), _Cell(value_26[7])])
        local_t2p_l142_7614050236_27 = value_27
        value_29 = local_t2p_l142_7614050236_27
        value_30 = value_29.cells[0]
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = local_t2p_l142_7614050236_27
        value_32 = value_31.cells[1]
        value_32 = value_32._value if not value_32._state else value_32.get()
        value_33 = local_t2p_l142_7614050236_27
        value_34 = value_33.cells[2]
        value_34 = value_34._value if not value_34._state else value_34.get()
        value_35 = float(value_34)
        value_36 = local_t2p_l142_7614050236_27
        value_37 = value_36.cells[3]
        value_37 = value_37._value if not value_37._state else value_37.get()
        value_38 = local_t2p_l142_7614050236_27
        value_39 = value_38.cells[4]
        value_39 = value_39._value if not value_39._state else value_39.get()
        value_40 = local_t2p_l142_7614050236_27
        value_41 = value_40.cells[5]
        value_41 = value_41._value if not value_41._state else value_41.get()
        value_42 = local_t2p_l142_7614050236_27
        value_43 = value_42.cells[6]
        value_43 = value_43._value if not value_43._state else value_43.get()
        value_44 = local_t2p_l142_7614050236_27
        value_45 = value_44.cells[7]
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_30, value_32, value_35, value_37, value_39, value_41, value_43, value_45)
        local_t2p_l143_6d81c35155_46 = _Cell(value_46)
        value_48 = local_t2p_l143_6d81c35155_46
        value_49 = value_48
        return value_49
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_61929cc2ea(state, local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1, local_t2p_l146_e0c98ecf34_2, local_t2p_l147_f90dc91665_3, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_61929cc2ea"
    if not _by_value:
        local_t2p_l144_afba9a0f90_0 = local_t2p_l144_afba9a0f90_0._value if not local_t2p_l144_afba9a0f90_0._state else local_t2p_l144_afba9a0f90_0.get()
        local_t2p_l145_0cd52f4c23_1 = local_t2p_l145_0cd52f4c23_1._value if not local_t2p_l145_0cd52f4c23_1._state else local_t2p_l145_0cd52f4c23_1.get()
        local_t2p_l146_e0c98ecf34_2 = local_t2p_l146_e0c98ecf34_2._value if not local_t2p_l146_e0c98ecf34_2._state else local_t2p_l146_e0c98ecf34_2.get()
        local_t2p_l147_f90dc91665_3 = local_t2p_l147_f90dc91665_3._value if not local_t2p_l147_f90dc91665_3._state else local_t2p_l147_f90dc91665_3.get()
    try:
        value_5 = local_t2p_l144_afba9a0f90_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        value_8 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_7, True)
        value_9 = local_t2p_l144_afba9a0f90_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
        value_12 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_11, True)
        value_13 = local_t2p_l146_e0c98ecf34_2
        value_14 = value_13 < 0.0
        value_15 = value_14
        if not value_14:
            value_16 = local_t2p_l147_f90dc91665_3
            value_17 = value_16 < 0.0
            value_15 = value_17
        value_18 = value_15
        if not value_15:
            value_19 = local_t2p_l146_e0c98ecf34_2
            if 1.0 == 0.0:
                value_20 = float('nan')
            else:
                try:
                    value_20 = math.fmod(value_19, 1.0)
                except ValueError:
                    value_20 = float('nan')
            value_21 = value_20 != 0.0
            value_18 = value_21
        value_22 = value_18
        if not value_18:
            value_23 = local_t2p_l147_f90dc91665_3
            if 1.0 == 0.0:
                value_24 = float('nan')
            else:
                try:
                    value_24 = math.fmod(value_23, 1.0)
                except ValueError:
                    value_24 = float('nan')
            value_25 = value_24 != 0.0
            value_22 = value_25
        value_26 = value_22
        if not value_22:
            value_27 = local_t2p_l146_e0c98ecf34_2
            value_28 = local_t2p_l147_f90dc91665_3
            value_29 = value_27 + value_28
            value_30 = local_t2p_l145_0cd52f4c23_1
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = len(value_31.cells)
            value_33 = int(value_32) & ((1 << 64) - 1)
            value_34 = float(value_33)
            value_35 = value_29 > value_34
            value_26 = value_35
        if value_26:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        else:
            pass
        value_36 = local_t2p_l145_0cd52f4c23_1
        local_t2p_l148_6d4368a803_36 = value_36
        value_38 = local_t2p_l144_afba9a0f90_0
        if value_38 is None:
            raise PortableFault(1, None)
        value_39 = value_38._value if not value_38._state else value_38.get()
        value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
        value_41 = value_40
        if math.isnan(value_41):
            value_41 = 0
        elif math.isinf(value_41):
            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
        else:
            value_41 = int(value_41)
        value_42 = int(value_41) & ((1 << 64) - 1)
        value_43 = local_t2p_l144_afba9a0f90_0
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
        value_46 = value_45
        if math.isnan(value_46):
            value_46 = 0
        elif math.isinf(value_46):
            value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
        else:
            value_46 = int(value_46)
        value_47 = int(value_46) & ((1 << 64) - 1)
        value_48 = 32
        value_48 &= 63
        if value_48 >= 64:
            value_49 = 0
        else:
            value_49 = value_47 << value_48
        value_50 = int(value_49) & ((1 << 64) - 1)
        value_51 = value_42 | value_50
        value_52 = int(value_51) & ((1 << 64) - 1)
        value_53 = local_t2p_l148_6d4368a803_36
        if value_53 is None:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = local_t2p_l146_e0c98ecf34_2
        value_56 = value_55
        if math.isnan(value_56):
            value_56 = 0
        elif math.isinf(value_56):
            value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
        else:
            value_56 = int(value_56)
        value_57 = int(value_56) & ((1 << 64) - 1)
        value_58 = local_t2p_l147_f90dc91665_3
        value_59 = value_58
        if math.isnan(value_59):
            value_59 = 0
        elif math.isinf(value_59):
            value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
        else:
            value_59 = int(value_59)
        value_60 = int(value_59) & ((1 << 64) - 1)
        if value_57 < 0 or value_60 < 0 or value_57 > len(value_54.cells) or value_60 > len(value_54.cells) - value_57:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_61 = []
        for value_62 in range(value_57, value_57 + value_60):
            value_63 = value_54.cells[value_62]
            value_63 = value_63._value if not value_63._state else value_63.get()
            if not (0 <= value_63 <= 255) or value_63 % 1 != 0:
                raise PortableFault(1, "t2p: invalid native filesystem request")
            value_61.append(_Cell(int(value_63)))
        value_64 = _Vector(value_61, len(value_61))
        value_65 = bytes(cell.get() for cell in value_64.cells)
        value_66 = state._native.file_capture(value_52, False)
        if value_66 is None:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_67 = state._native.file_write(value_66, value_65)
        value_68 = _Tuple([_Cell(value_67[0]), _Cell(value_67[1]), _Cell(value_67[2]), _Cell(value_67[3]), _Cell(value_67[4]), _Cell(value_67[5]), _Cell(value_67[6]), _Cell(value_67[7])])
        value_69 = value_68
        local_t2p_l149_a3697c3e83_69 = value_69
        value_71 = local_t2p_l149_a3697c3e83_69
        value_72 = value_71.cells[0]
        value_72 = value_72._value if not value_72._state else value_72.get()
        value_73 = local_t2p_l149_a3697c3e83_69
        value_74 = value_73.cells[1]
        value_74 = value_74._value if not value_74._state else value_74.get()
        value_75 = local_t2p_l149_a3697c3e83_69
        value_76 = value_75.cells[2]
        value_76 = value_76._value if not value_76._state else value_76.get()
        value_77 = float(value_76)
        value_78 = local_t2p_l149_a3697c3e83_69
        value_79 = value_78.cells[3]
        value_79 = value_79._value if not value_79._state else value_79.get()
        value_80 = local_t2p_l149_a3697c3e83_69
        value_81 = value_80.cells[4]
        value_81 = value_81._value if not value_81._state else value_81.get()
        value_82 = local_t2p_l149_a3697c3e83_69
        value_83 = value_82.cells[5]
        value_83 = value_83._value if not value_83._state else value_83.get()
        value_84 = local_t2p_l149_a3697c3e83_69
        value_85 = value_84.cells[6]
        value_85 = value_85._value if not value_85._state else value_85.get()
        value_86 = local_t2p_l149_a3697c3e83_69
        value_87 = value_86.cells[7]
        value_87 = value_87._value if not value_87._state else value_87.get()
        value_88 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_72, value_74, value_77, value_79, value_81, value_83, value_85, value_87)
        local_t2p_l150_e87f8ce08f_88 = _Cell(value_88)
        value_90 = local_t2p_l150_e87f8ce08f_88
        value_91 = value_90
        return value_91
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_c8f6008e8e(state, local_t2p_l151_9fc4f6207a_0, local_t2p_l152_3241db987f_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_c8f6008e8e"
    if not _by_value:
        local_t2p_l151_9fc4f6207a_0 = local_t2p_l151_9fc4f6207a_0._value if not local_t2p_l151_9fc4f6207a_0._state else local_t2p_l151_9fc4f6207a_0.get()
        local_t2p_l152_3241db987f_1 = local_t2p_l152_3241db987f_1._value if not local_t2p_l152_3241db987f_1._state else local_t2p_l152_3241db987f_1.get()
    try:
        value_3 = local_t2p_l152_3241db987f_1
        value_4 = value_3 < 0.0
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l152_3241db987f_1
            value_7 = value_6 > 4294967295.0
            value_5 = value_7
        value_8 = value_5
        if not value_5:
            value_9 = local_t2p_l152_3241db987f_1
            if 1.0 == 0.0:
                value_10 = float('nan')
            else:
                try:
                    value_10 = math.fmod(value_9, 1.0)
                except ValueError:
                    value_10 = float('nan')
            value_11 = value_10 != 0.0
            value_8 = value_11
        if value_8:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        else:
            pass
        value_12 = local_t2p_l151_9fc4f6207a_0
        value_13 = local_t2p_l152_3241db987f_1
        value_14 = value_13
        if math.isnan(value_14):
            value_14 = 0
        elif math.isinf(value_14):
            value_14 = ((1 << 32) - 1) if value_14 > 0 else 0
        else:
            value_14 = int(value_14)
        value_15 = int(value_14) & ((1 << 32) - 1)
        value_16 = state._native.fs_start(value_12, b'', value_15, 'Mode', False)
        if not value_16:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l153_32630c5be0_16 = value_16
        value_18 = local_t2p_l153_32630c5be0_16
        value_19 = value_18 & 4294967295
        value_20 = int(value_19) & ((1 << 64) - 1)
        value_21 = float(value_20)
        value_22 = local_t2p_l153_32630c5be0_16
        value_23 = 32
        value_23 &= 63
        if value_23 >= 64:
            value_24 = 0
        else:
            value_24 = value_22 >> value_23
        value_25 = int(value_24) & ((1 << 64) - 1)
        value_26 = float(value_25)
        value_27 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_21, value_26)
        local_t2p_l154_d6377fcd0c_27 = _Cell(value_27)
        value_29 = local_t2p_l154_d6377fcd0c_27
        value_30 = value_29
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_cf5c3e5219(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_cf5c3e5219"
    if not _by_value:
        local_t2p_l155_a896252f35_0 = local_t2p_l155_a896252f35_0._value if not local_t2p_l155_a896252f35_0._state else local_t2p_l155_a896252f35_0.get()
        local_t2p_l156_cfe87aebb9_1 = local_t2p_l156_cfe87aebb9_1._value if not local_t2p_l156_cfe87aebb9_1._state else local_t2p_l156_cfe87aebb9_1.get()
    try:
        value_3 = local_t2p_l156_cfe87aebb9_1
        value_4 = value_3 < 0.0
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l156_cfe87aebb9_1
            value_7 = value_6 > 511.0
            value_5 = value_7
        value_8 = value_5
        if not value_5:
            value_9 = local_t2p_l156_cfe87aebb9_1
            if 1.0 == 0.0:
                value_10 = float('nan')
            else:
                try:
                    value_10 = math.fmod(value_9, 1.0)
                except ValueError:
                    value_10 = float('nan')
            value_11 = value_10 != 0.0
            value_8 = value_11
        if value_8:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        else:
            pass
        value_12 = local_t2p_l155_a896252f35_0
        value_13 = local_t2p_l156_cfe87aebb9_1
        value_14 = value_13
        if math.isnan(value_14):
            value_14 = 0
        elif math.isinf(value_14):
            value_14 = ((1 << 32) - 1) if value_14 > 0 else 0
        else:
            value_14 = int(value_14)
        value_15 = int(value_14) & ((1 << 32) - 1)
        value_16 = state._native.fs_start(value_12, b'', value_15, '', True)
        if not value_16:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l157_50fb04dc1b_16 = value_16
        value_18 = local_t2p_l157_50fb04dc1b_16
        value_19 = value_18 & 4294967295
        value_20 = int(value_19) & ((1 << 64) - 1)
        value_21 = float(value_20)
        value_22 = local_t2p_l157_50fb04dc1b_16
        value_23 = 32
        value_23 &= 63
        if value_23 >= 64:
            value_24 = 0
        else:
            value_24 = value_22 >> value_23
        value_25 = int(value_24) & ((1 << 64) - 1)
        value_26 = float(value_25)
        value_27 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_21, value_26)
        local_t2p_l158_d72a5b5a82_27 = _Cell(value_27)
        value_29 = local_t2p_l158_d72a5b5a82_27
        value_30 = value_29
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_8113a6d0bf(state, local_t2p_l159_6525af1b89_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_8113a6d0bf"
    if not _by_value:
        local_t2p_l159_6525af1b89_0 = local_t2p_l159_6525af1b89_0._value if not local_t2p_l159_6525af1b89_0._state else local_t2p_l159_6525af1b89_0.get()
    try:
        value_2 = local_t2p_l159_6525af1b89_0
        value_3 = state._native.fs_start(value_2, b'', 0, "InspectFollow", False)
        if not value_3:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l160_dba3228c45_3 = value_3
        value_5 = local_t2p_l160_dba3228c45_3
        value_6 = value_5 & 4294967295
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = local_t2p_l160_dba3228c45_3
        value_10 = 32
        value_10 &= 63
        if value_10 >= 64:
            value_11 = 0
        else:
            value_11 = value_9 >> value_10
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
        local_t2p_l161_56399994a4_14 = _Cell(value_14)
        value_16 = local_t2p_l161_56399994a4_14
        value_17 = value_16
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_712a2562fd(state, local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_712a2562fd"
    if not _by_value:
        local_t2p_l162_8080691cd2_0 = local_t2p_l162_8080691cd2_0._value if not local_t2p_l162_8080691cd2_0._state else local_t2p_l162_8080691cd2_0.get()
        local_t2p_l163_2b47db7f96_1 = local_t2p_l163_2b47db7f96_1._value if not local_t2p_l163_2b47db7f96_1._state else local_t2p_l163_2b47db7f96_1.get()
    try:
        value_3 = local_t2p_l163_2b47db7f96_1
        value_4 = value_3 < 0.0
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l163_2b47db7f96_1
            value_7 = value_6 > 7.0
            value_5 = value_7
        value_8 = value_5
        if not value_5:
            value_9 = local_t2p_l163_2b47db7f96_1
            if 1.0 == 0.0:
                value_10 = float('nan')
            else:
                try:
                    value_10 = math.fmod(value_9, 1.0)
                except ValueError:
                    value_10 = float('nan')
            value_11 = value_10 != 0.0
            value_8 = value_11
        if value_8:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        else:
            pass
        value_12 = local_t2p_l162_8080691cd2_0
        value_13 = local_t2p_l163_2b47db7f96_1
        value_14 = value_13
        if math.isnan(value_14):
            value_14 = 0
        elif math.isinf(value_14):
            value_14 = ((1 << 32) - 1) if value_14 > 0 else 0
        else:
            value_14 = int(value_14)
        value_15 = int(value_14) & ((1 << 32) - 1)
        value_16 = state._native.filesystem(value_12, b'', value_15, 'Access', False)
        value_17 = _Tuple([_Cell(value_16[0]), _Cell(value_16[1]), _Cell(value_16[2]), _Cell(value_16[3]), _Cell(value_16[4]), _Cell(value_16[5]), _Cell(value_16[6]), _Cell(value_16[7])])
        local_t2p_l164_eedf7b2887_17 = value_17
        value_19 = local_t2p_l164_eedf7b2887_17
        value_20 = value_19.cells[0]
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l164_eedf7b2887_17
        value_22 = value_21.cells[1]
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = local_t2p_l164_eedf7b2887_17
        value_24 = value_23.cells[2]
        value_24 = value_24._value if not value_24._state else value_24.get()
        value_25 = float(value_24)
        value_26 = local_t2p_l164_eedf7b2887_17
        value_27 = value_26.cells[3]
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = local_t2p_l164_eedf7b2887_17
        value_29 = value_28.cells[4]
        value_29 = value_29._value if not value_29._state else value_29.get()
        value_30 = local_t2p_l164_eedf7b2887_17
        value_31 = value_30.cells[5]
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = local_t2p_l164_eedf7b2887_17
        value_33 = value_32.cells[6]
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = local_t2p_l164_eedf7b2887_17
        value_35 = value_34.cells[7]
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_20, value_22, value_25, value_27, value_29, value_31, value_33, value_35)
        local_t2p_l165_e9f40e69ab_36 = _Cell(value_36)
        value_38 = local_t2p_l165_e9f40e69ab_36
        value_39 = value_38
        return value_39
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_64b6d449ae(state, local_t2p_l166_17780fbaaa_0, local_t2p_l167_539316a31d_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_64b6d449ae"
    if not _by_value:
        local_t2p_l166_17780fbaaa_0 = local_t2p_l166_17780fbaaa_0._value if not local_t2p_l166_17780fbaaa_0._state else local_t2p_l166_17780fbaaa_0.get()
        local_t2p_l167_539316a31d_1 = local_t2p_l167_539316a31d_1._value if not local_t2p_l167_539316a31d_1._state else local_t2p_l167_539316a31d_1.get()
    try:
        value_3 = local_t2p_l167_539316a31d_1
        value_4 = value_3 < 0.0
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l167_539316a31d_1
            value_7 = value_6 > 511.0
            value_5 = value_7
        value_8 = value_5
        if not value_5:
            value_9 = local_t2p_l167_539316a31d_1
            if 1.0 == 0.0:
                value_10 = float('nan')
            else:
                try:
                    value_10 = math.fmod(value_9, 1.0)
                except ValueError:
                    value_10 = float('nan')
            value_11 = value_10 != 0.0
            value_8 = value_11
        if value_8:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        else:
            pass
        value_12 = local_t2p_l166_17780fbaaa_0
        value_13 = local_t2p_l167_539316a31d_1
        value_14 = value_13
        if math.isnan(value_14):
            value_14 = 0
        elif math.isinf(value_14):
            value_14 = ((1 << 32) - 1) if value_14 > 0 else 0
        else:
            value_14 = int(value_14)
        value_15 = int(value_14) & ((1 << 32) - 1)
        value_16 = state._native.filesystem(value_12, b'', value_15, '', True)
        value_17 = _Tuple([_Cell(value_16[0]), _Cell(value_16[1]), _Cell(value_16[2]), _Cell(value_16[3]), _Cell(value_16[4]), _Cell(value_16[5]), _Cell(value_16[6]), _Cell(value_16[7])])
        local_t2p_l168_b0cb593167_17 = value_17
        value_19 = local_t2p_l168_b0cb593167_17
        value_20 = value_19.cells[0]
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l168_b0cb593167_17
        value_22 = value_21.cells[1]
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = local_t2p_l168_b0cb593167_17
        value_24 = value_23.cells[2]
        value_24 = value_24._value if not value_24._state else value_24.get()
        value_25 = float(value_24)
        value_26 = local_t2p_l168_b0cb593167_17
        value_27 = value_26.cells[3]
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = local_t2p_l168_b0cb593167_17
        value_29 = value_28.cells[4]
        value_29 = value_29._value if not value_29._state else value_29.get()
        value_30 = local_t2p_l168_b0cb593167_17
        value_31 = value_30.cells[5]
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = local_t2p_l168_b0cb593167_17
        value_33 = value_32.cells[6]
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = local_t2p_l168_b0cb593167_17
        value_35 = value_34.cells[7]
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_20, value_22, value_25, value_27, value_29, value_31, value_33, value_35)
        local_t2p_l169_cfb1510321_36 = _Cell(value_36)
        value_38 = local_t2p_l169_cfb1510321_36
        value_39 = value_38
        return value_39
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_9bac745cee(state, local_t2p_l170_ee05324780_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_9bac745cee"
    if not _by_value:
        local_t2p_l170_ee05324780_0 = local_t2p_l170_ee05324780_0._value if not local_t2p_l170_ee05324780_0._state else local_t2p_l170_ee05324780_0.get()
    try:
        value_2 = local_t2p_l170_ee05324780_0
        value_3 = state._native.filesystem(value_2, b'', 0, "InspectFollow", False)
        value_4 = _Tuple([_Cell(value_3[0]), _Cell(value_3[1]), _Cell(value_3[2]), _Cell(value_3[3]), _Cell(value_3[4]), _Cell(value_3[5]), _Cell(value_3[6]), _Cell(value_3[7])])
        local_t2p_l171_a234491217_4 = value_4
        value_6 = local_t2p_l171_a234491217_4
        value_7 = value_6.cells[0]
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = local_t2p_l171_a234491217_4
        value_9 = value_8.cells[1]
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = local_t2p_l171_a234491217_4
        value_11 = value_10.cells[2]
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = float(value_11)
        value_13 = local_t2p_l171_a234491217_4
        value_14 = value_13.cells[3]
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = local_t2p_l171_a234491217_4
        value_16 = value_15.cells[4]
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = local_t2p_l171_a234491217_4
        value_18 = value_17.cells[5]
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = local_t2p_l171_a234491217_4
        value_20 = value_19.cells[6]
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l171_a234491217_4
        value_22 = value_21.cells[7]
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_7, value_9, value_12, value_14, value_16, value_18, value_20, value_22)
        local_t2p_l172_329f1406cf_23 = _Cell(value_23)
        value_25 = local_t2p_l172_329f1406cf_23
        value_26 = value_25
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_f75aac13a1(state, local_t2p_l173_06567c6827_0, local_t2p_l174_40543aba3e_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_f75aac13a1"
    if not _by_value:
        local_t2p_l173_06567c6827_0 = local_t2p_l173_06567c6827_0._value if not local_t2p_l173_06567c6827_0._state else local_t2p_l173_06567c6827_0.get()
        local_t2p_l174_40543aba3e_1 = local_t2p_l174_40543aba3e_1._value if not local_t2p_l174_40543aba3e_1._state else local_t2p_l174_40543aba3e_1.get()
    try:
        value_3 = local_t2p_l173_06567c6827_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_5, True)
        value_7 = local_t2p_l173_06567c6827_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_9, True)
        value_11 = local_t2p_l174_40543aba3e_1
        value_12 = value_11 < 0.0
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l174_40543aba3e_1
            value_15 = value_14 > 1048576.0
            value_13 = value_15
        value_16 = value_13
        if not value_13:
            value_17 = local_t2p_l174_40543aba3e_1
            if 1.0 == 0.0:
                value_18 = float('nan')
            else:
                try:
                    value_18 = math.fmod(value_17, 1.0)
                except ValueError:
                    value_18 = float('nan')
            value_19 = value_18 != 0.0
            value_16 = value_19
        if value_16:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        else:
            pass
        value_20 = local_t2p_l173_06567c6827_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
        value_23 = value_22
        if math.isnan(value_23):
            value_23 = 0
        elif math.isinf(value_23):
            value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
        else:
            value_23 = int(value_23)
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = local_t2p_l173_06567c6827_0
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
        value_28 = value_27
        if math.isnan(value_28):
            value_28 = 0
        elif math.isinf(value_28):
            value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
        else:
            value_28 = int(value_28)
        value_29 = int(value_28) & ((1 << 64) - 1)
        value_30 = 32
        value_30 &= 63
        if value_30 >= 64:
            value_31 = 0
        else:
            value_31 = value_29 << value_30
        value_32 = int(value_31) & ((1 << 64) - 1)
        value_33 = value_24 | value_32
        value_34 = int(value_33) & ((1 << 64) - 1)
        value_35 = local_t2p_l174_40543aba3e_1
        value_36 = value_35
        if math.isnan(value_36):
            value_36 = 0
        elif math.isinf(value_36):
            value_36 = ((1 << 32) - 1) if value_36 > 0 else 0
        else:
            value_36 = int(value_36)
        value_37 = int(value_36) & ((1 << 32) - 1)
        value_38 = state._native.file_capture(value_34, False)
        if value_38 is None:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_39 = state._native.file_read(value_38, value_37)
        value_40 = _Tuple([_Cell(_Tuple([_Cell(value_39[0][0]), _Cell(value_39[0][1]), _Cell(value_39[0][2]), _Cell(value_39[0][3]), _Cell(value_39[0][4]), _Cell(value_39[0][5]), _Cell(value_39[0][6]), _Cell(value_39[0][7])])), _Cell(_Vector([_Cell(item) for item in value_39[1]], len(value_39[1])))])
        local_t2p_l175_9a4619eb6b_40 = value_40
        value_42 = local_t2p_l175_9a4619eb6b_40
        value_43 = value_42.cells[1]
        value_43 = value_43._value if not value_43._state else value_43.get()
        local_t2p_l176_e12fe5541c_43 = value_43
        value_45 = local_t2p_l176_e12fe5541c_43
        value_46 = local_t2p_l176_e12fe5541c_43
        value_47 = len(value_46.cells)
        value_48 = int(value_47) & ((1 << 64) - 1)
        if 0 < 0 or value_48 < 0 or 0 > len(value_45.cells) or value_48 > len(value_45.cells) - 0:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_49 = []
        for value_50 in range(0, 0 + value_48):
            value_51 = value_45.cells[value_50]
            value_51 = value_51._value if not value_51._state else value_51.get()
            if not (0 <= value_51 <= 255) or value_51 % 1 != 0:
                raise PortableFault(1, "t2p: invalid native filesystem request")
            value_49.append(_Cell(float(value_51)))
        value_52 = _Vector(value_49, len(value_49))
        local_t2p_l177_6943ff4e80_52 = _Cell(value_52)
        value_54 = local_t2p_l175_9a4619eb6b_40
        value_55 = value_54.cells[0]
        value_55 = value_55._value if not value_55._state else value_55.get()
        value_56 = value_55.cells[0]
        value_56 = value_56._value if not value_56._state else value_56.get()
        value_57 = local_t2p_l175_9a4619eb6b_40
        value_58 = value_57.cells[0]
        value_58 = value_58._value if not value_58._state else value_58.get()
        value_59 = value_58.cells[1]
        value_59 = value_59._value if not value_59._state else value_59.get()
        value_60 = local_t2p_l175_9a4619eb6b_40
        value_61 = value_60.cells[0]
        value_61 = value_61._value if not value_61._state else value_61.get()
        value_62 = value_61.cells[2]
        value_62 = value_62._value if not value_62._state else value_62.get()
        value_63 = float(value_62)
        value_64 = local_t2p_l175_9a4619eb6b_40
        value_65 = value_64.cells[0]
        value_65 = value_65._value if not value_65._state else value_65.get()
        value_66 = value_65.cells[3]
        value_66 = value_66._value if not value_66._state else value_66.get()
        value_67 = local_t2p_l175_9a4619eb6b_40
        value_68 = value_67.cells[0]
        value_68 = value_68._value if not value_68._state else value_68.get()
        value_69 = value_68.cells[4]
        value_69 = value_69._value if not value_69._state else value_69.get()
        value_70 = local_t2p_l175_9a4619eb6b_40
        value_71 = value_70.cells[0]
        value_71 = value_71._value if not value_71._state else value_71.get()
        value_72 = value_71.cells[5]
        value_72 = value_72._value if not value_72._state else value_72.get()
        value_73 = local_t2p_l175_9a4619eb6b_40
        value_74 = value_73.cells[0]
        value_74 = value_74._value if not value_74._state else value_74.get()
        value_75 = value_74.cells[6]
        value_75 = value_75._value if not value_75._state else value_75.get()
        value_76 = local_t2p_l175_9a4619eb6b_40
        value_77 = value_76.cells[0]
        value_77 = value_77._value if not value_77._state else value_77.get()
        value_78 = value_77.cells[7]
        value_78 = value_78._value if not value_78._state else value_78.get()
        value_79 = local_t2p_l177_6943ff4e80_52
        value_80 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(True, value_56, value_59, value_63, value_66, value_69, value_72, value_75, value_78, value_79)
        local_t2p_l178_3fae759af4_80 = _Cell(value_80)
        value_82 = local_t2p_l178_3fae759af4_80
        value_83 = value_82
        return value_83
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_496f2016c4(state, local_t2p_l179_3f91bb9e57_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_496f2016c4"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_0 = local_t2p_l179_3f91bb9e57_0._value if not local_t2p_l179_3f91bb9e57_0._state else local_t2p_l179_3f91bb9e57_0.get()
    try:
        value_2 = local_t2p_l179_3f91bb9e57_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_4, True)
        value_6 = local_t2p_l179_3f91bb9e57_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_8, True)
        value_10 = local_t2p_l179_3f91bb9e57_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = value_12
        if math.isnan(value_13):
            value_13 = 0
        elif math.isinf(value_13):
            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
        else:
            value_13 = int(value_13)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = local_t2p_l179_3f91bb9e57_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = value_17
        if math.isnan(value_18):
            value_18 = 0
        elif math.isinf(value_18):
            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
        else:
            value_18 = int(value_18)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = 32
        value_20 &= 63
        if value_20 >= 64:
            value_21 = 0
        else:
            value_21 = value_19 << value_20
        value_22 = int(value_21) & ((1 << 64) - 1)
        value_23 = value_14 | value_22
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = state._native.file_capture(value_24, False)
        if value_25 is None:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_26 = state._native.file_inspect(value_25)
        value_27 = _Tuple([_Cell(_Tuple([_Cell(value_26[0][0]), _Cell(value_26[0][1]), _Cell(value_26[0][2]), _Cell(value_26[0][3]), _Cell(value_26[0][4]), _Cell(value_26[0][5]), _Cell(value_26[0][6]), _Cell(value_26[0][7])])), _Cell(value_26[1])])
        local_t2p_l180_1b5db7117d_27 = value_27
        value_29 = local_t2p_l180_1b5db7117d_27
        value_30 = value_29.cells[0]
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = value_30.cells[0]
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = local_t2p_l180_1b5db7117d_27
        value_33 = value_32.cells[0]
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = value_33.cells[1]
        value_34 = value_34._value if not value_34._state else value_34.get()
        value_35 = local_t2p_l180_1b5db7117d_27
        value_36 = value_35.cells[0]
        value_36 = value_36._value if not value_36._state else value_36.get()
        value_37 = value_36.cells[2]
        value_37 = value_37._value if not value_37._state else value_37.get()
        value_38 = float(value_37)
        value_39 = local_t2p_l180_1b5db7117d_27
        value_40 = value_39.cells[0]
        value_40 = value_40._value if not value_40._state else value_40.get()
        value_41 = value_40.cells[3]
        value_41 = value_41._value if not value_41._state else value_41.get()
        value_42 = local_t2p_l180_1b5db7117d_27
        value_43 = value_42.cells[0]
        value_43 = value_43._value if not value_43._state else value_43.get()
        value_44 = value_43.cells[4]
        value_44 = value_44._value if not value_44._state else value_44.get()
        value_45 = local_t2p_l180_1b5db7117d_27
        value_46 = value_45.cells[0]
        value_46 = value_46._value if not value_46._state else value_46.get()
        value_47 = value_46.cells[5]
        value_47 = value_47._value if not value_47._state else value_47.get()
        value_48 = local_t2p_l180_1b5db7117d_27
        value_49 = value_48.cells[0]
        value_49 = value_49._value if not value_49._state else value_49.get()
        value_50 = value_49.cells[6]
        value_50 = value_50._value if not value_50._state else value_50.get()
        value_51 = local_t2p_l180_1b5db7117d_27
        value_52 = value_51.cells[0]
        value_52 = value_52._value if not value_52._state else value_52.get()
        value_53 = value_52.cells[7]
        value_53 = value_53._value if not value_53._state else value_53.get()
        value_54 = local_t2p_l180_1b5db7117d_27
        value_55 = value_54.cells[1]
        value_55 = value_55._value if not value_55._state else value_55.get()
        value_56 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_7f9c90d52e(True, value_31, value_34, value_38, value_41, value_44, value_47, value_50, value_53, value_55)
        local_t2p_l181_d33c509333_56 = _Cell(value_56)
        value_58 = local_t2p_l181_d33c509333_56
        value_59 = value_58
        return value_59
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_17a4b5f659(state, local_t2p_l182_cadb927072_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_17a4b5f659"
    if not _by_value:
        local_t2p_l182_cadb927072_0 = local_t2p_l182_cadb927072_0._value if not local_t2p_l182_cadb927072_0._state else local_t2p_l182_cadb927072_0.get()
    try:
        value_2 = local_t2p_l182_cadb927072_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_4, True)
        value_6 = local_t2p_l182_cadb927072_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_8, True)
        value_10 = local_t2p_l182_cadb927072_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = value_12
        if math.isnan(value_13):
            value_13 = 0
        elif math.isinf(value_13):
            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
        else:
            value_13 = int(value_13)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = local_t2p_l182_cadb927072_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = value_17
        if math.isnan(value_18):
            value_18 = 0
        elif math.isinf(value_18):
            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
        else:
            value_18 = int(value_18)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = 32
        value_20 &= 63
        if value_20 >= 64:
            value_21 = 0
        else:
            value_21 = value_19 << value_20
        value_22 = int(value_21) & ((1 << 64) - 1)
        value_23 = value_14 | value_22
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = state._native.file_start('file_control', '', b'', 0, 'Status', value_24)
        if not value_25:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l183_c8ce4b4dfb_25 = value_25
        value_27 = local_t2p_l183_c8ce4b4dfb_25
        value_28 = value_27 & 4294967295
        value_29 = int(value_28) & ((1 << 64) - 1)
        value_30 = float(value_29)
        value_31 = local_t2p_l183_c8ce4b4dfb_25
        value_32 = 32
        value_32 &= 63
        if value_32 >= 64:
            value_33 = 0
        else:
            value_33 = value_31 >> value_32
        value_34 = int(value_33) & ((1 << 64) - 1)
        value_35 = float(value_34)
        value_36 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_30, value_35)
        local_t2p_l184_b59a86a168_36 = _Cell(value_36)
        value_38 = local_t2p_l184_b59a86a168_36
        value_39 = value_38
        return value_39
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_d01a7301a0(state, local_t2p_l185_cf50a3ed13_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_d01a7301a0"
    if not _by_value:
        local_t2p_l185_cf50a3ed13_0 = local_t2p_l185_cf50a3ed13_0._value if not local_t2p_l185_cf50a3ed13_0._state else local_t2p_l185_cf50a3ed13_0.get()
    try:
        value_2 = local_t2p_l185_cf50a3ed13_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_4, True)
        value_6 = local_t2p_l185_cf50a3ed13_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_8, True)
        value_10 = local_t2p_l185_cf50a3ed13_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = value_12
        if math.isnan(value_13):
            value_13 = 0
        elif math.isinf(value_13):
            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
        else:
            value_13 = int(value_13)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = local_t2p_l185_cf50a3ed13_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = value_17
        if math.isnan(value_18):
            value_18 = 0
        elif math.isinf(value_18):
            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
        else:
            value_18 = int(value_18)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = 32
        value_20 &= 63
        if value_20 >= 64:
            value_21 = 0
        else:
            value_21 = value_19 << value_20
        value_22 = int(value_21) & ((1 << 64) - 1)
        value_23 = value_14 | value_22
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = state._native.file_start('file_control', '', b'', 0, 'Lock', value_24)
        if not value_25:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l186_9ff616a9ae_25 = value_25
        value_27 = local_t2p_l186_9ff616a9ae_25
        value_28 = value_27 & 4294967295
        value_29 = int(value_28) & ((1 << 64) - 1)
        value_30 = float(value_29)
        value_31 = local_t2p_l186_9ff616a9ae_25
        value_32 = 32
        value_32 &= 63
        if value_32 >= 64:
            value_33 = 0
        else:
            value_33 = value_31 >> value_32
        value_34 = int(value_33) & ((1 << 64) - 1)
        value_35 = float(value_34)
        value_36 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_30, value_35)
        local_t2p_l187_a8ac76b31e_36 = _Cell(value_36)
        value_38 = local_t2p_l187_a8ac76b31e_36
        value_39 = value_38
        return value_39
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_b17a1bb210(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_b17a1bb210"
    if not _by_value:
        local_t2p_l188_42f5e9db0d_0 = local_t2p_l188_42f5e9db0d_0._value if not local_t2p_l188_42f5e9db0d_0._state else local_t2p_l188_42f5e9db0d_0.get()
        local_t2p_l189_8a5c294126_1 = local_t2p_l189_8a5c294126_1._value if not local_t2p_l189_8a5c294126_1._state else local_t2p_l189_8a5c294126_1.get()
    try:
        value_3 = local_t2p_l188_42f5e9db0d_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_5, True)
        value_7 = local_t2p_l188_42f5e9db0d_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_9, True)
        value_11 = local_t2p_l189_8a5c294126_1
        value_12 = value_11 < 0.0
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l189_8a5c294126_1
            value_15 = value_14 > 9007199254740991.0
            value_13 = value_15
        value_16 = value_13
        if not value_13:
            value_17 = local_t2p_l189_8a5c294126_1
            if 1.0 == 0.0:
                value_18 = float('nan')
            else:
                try:
                    value_18 = math.fmod(value_17, 1.0)
                except ValueError:
                    value_18 = float('nan')
            value_19 = value_18 != 0.0
            value_16 = value_19
        if value_16:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        else:
            pass
        value_20 = local_t2p_l188_42f5e9db0d_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
        value_23 = value_22
        if math.isnan(value_23):
            value_23 = 0
        elif math.isinf(value_23):
            value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
        else:
            value_23 = int(value_23)
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = local_t2p_l188_42f5e9db0d_0
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
        value_28 = value_27
        if math.isnan(value_28):
            value_28 = 0
        elif math.isinf(value_28):
            value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
        else:
            value_28 = int(value_28)
        value_29 = int(value_28) & ((1 << 64) - 1)
        value_30 = 32
        value_30 &= 63
        if value_30 >= 64:
            value_31 = 0
        else:
            value_31 = value_29 << value_30
        value_32 = int(value_31) & ((1 << 64) - 1)
        value_33 = value_24 | value_32
        value_34 = int(value_33) & ((1 << 64) - 1)
        value_35 = local_t2p_l189_8a5c294126_1
        value_36 = value_35
        if math.isnan(value_36):
            value_36 = 0
        elif math.isinf(value_36):
            value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
        else:
            value_36 = int(value_36)
        value_37 = int(value_36) & ((1 << 64) - 1)
        value_38 = state._native.file_start('file_control', '', b'', value_37, 'Truncate', value_34)
        if not value_38:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l190_f685e4f0ec_38 = value_38
        value_40 = local_t2p_l190_f685e4f0ec_38
        value_41 = value_40 & 4294967295
        value_42 = int(value_41) & ((1 << 64) - 1)
        value_43 = float(value_42)
        value_44 = local_t2p_l190_f685e4f0ec_38
        value_45 = 32
        value_45 &= 63
        if value_45 >= 64:
            value_46 = 0
        else:
            value_46 = value_44 >> value_45
        value_47 = int(value_46) & ((1 << 64) - 1)
        value_48 = float(value_47)
        value_49 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_43, value_48)
        local_t2p_l191_cb775d94fb_49 = _Cell(value_49)
        value_51 = local_t2p_l191_cb775d94fb_49
        value_52 = value_51
        return value_52
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_39ea0a973e(state, local_t2p_l192_b4c235048b_0, local_t2p_l193_447a231ebb_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_39ea0a973e"
    if not _by_value:
        local_t2p_l192_b4c235048b_0 = local_t2p_l192_b4c235048b_0._value if not local_t2p_l192_b4c235048b_0._state else local_t2p_l192_b4c235048b_0.get()
        local_t2p_l193_447a231ebb_1 = local_t2p_l193_447a231ebb_1._value if not local_t2p_l193_447a231ebb_1._state else local_t2p_l193_447a231ebb_1.get()
    try:
        value_3 = local_t2p_l193_447a231ebb_1
        if value_3:
            value_4 = local_t2p_l192_b4c235048b_0
            value_5 = state._native.identity(value_4, True)
            value_6 = _Tuple([_Cell(_Tuple([_Cell(value_5[0][0]), _Cell(value_5[0][1]), _Cell(value_5[0][2]), _Cell(value_5[0][3]), _Cell(value_5[0][4]), _Cell(value_5[0][5]), _Cell(value_5[0][6]), _Cell(value_5[0][7])])), _Cell(value_5[1]), _Cell(value_5[2]), _Cell(value_5[3]), _Cell(_Vector([_Cell(float(item)) for item in value_5[4]], len(value_5[4])))])
            local_t2p_l194_cfeac37c04_6 = value_6
            value_8 = local_t2p_l194_cfeac37c04_6
            value_9 = value_8.cells[4]
            value_9 = value_9._value if not value_9._state else value_9.get()
            local_t2p_l195_c327a541d6_9 = _Cell(value_9)
            value_11 = local_t2p_l194_cfeac37c04_6
            value_12 = value_11.cells[0]
            value_12 = value_12._value if not value_12._state else value_12.get()
            value_13 = value_12.cells[0]
            value_13 = value_13._value if not value_13._state else value_13.get()
            value_14 = local_t2p_l194_cfeac37c04_6
            value_15 = value_14.cells[0]
            value_15 = value_15._value if not value_15._state else value_15.get()
            value_16 = value_15.cells[1]
            value_16 = value_16._value if not value_16._state else value_16.get()
            value_17 = local_t2p_l194_cfeac37c04_6
            value_18 = value_17.cells[0]
            value_18 = value_18._value if not value_18._state else value_18.get()
            value_19 = value_18.cells[2]
            value_19 = value_19._value if not value_19._state else value_19.get()
            value_20 = float(value_19)
            value_21 = local_t2p_l194_cfeac37c04_6
            value_22 = value_21.cells[0]
            value_22 = value_22._value if not value_22._state else value_22.get()
            value_23 = value_22.cells[3]
            value_23 = value_23._value if not value_23._state else value_23.get()
            value_24 = local_t2p_l194_cfeac37c04_6
            value_25 = value_24.cells[0]
            value_25 = value_25._value if not value_25._state else value_25.get()
            value_26 = value_25.cells[4]
            value_26 = value_26._value if not value_26._state else value_26.get()
            value_27 = local_t2p_l194_cfeac37c04_6
            value_28 = value_27.cells[0]
            value_28 = value_28._value if not value_28._state else value_28.get()
            value_29 = value_28.cells[5]
            value_29 = value_29._value if not value_29._state else value_29.get()
            value_30 = local_t2p_l194_cfeac37c04_6
            value_31 = value_30.cells[0]
            value_31 = value_31._value if not value_31._state else value_31.get()
            value_32 = value_31.cells[6]
            value_32 = value_32._value if not value_32._state else value_32.get()
            value_33 = local_t2p_l194_cfeac37c04_6
            value_34 = value_33.cells[0]
            value_34 = value_34._value if not value_34._state else value_34.get()
            value_35 = value_34.cells[7]
            value_35 = value_35._value if not value_35._state else value_35.get()
            value_36 = local_t2p_l194_cfeac37c04_6
            value_37 = value_36.cells[1]
            value_37 = value_37._value if not value_37._state else value_37.get()
            value_38 = float(value_37)
            value_39 = local_t2p_l194_cfeac37c04_6
            value_40 = value_39.cells[2]
            value_40 = value_40._value if not value_40._state else value_40.get()
            value_41 = value_40 & 4294967295
            value_42 = int(value_41) & ((1 << 64) - 1)
            value_43 = float(value_42)
            value_44 = local_t2p_l194_cfeac37c04_6
            value_45 = value_44.cells[2]
            value_45 = value_45._value if not value_45._state else value_45.get()
            value_46 = 32
            value_46 &= 63
            if value_46 >= 64:
                value_47 = 0
            else:
                value_47 = value_45 >> value_46
            value_48 = int(value_47) & ((1 << 64) - 1)
            value_49 = float(value_48)
            value_50 = local_t2p_l194_cfeac37c04_6
            value_51 = value_50.cells[3]
            value_51 = value_51._value if not value_51._state else value_51.get()
            value_52 = value_51 & 4294967295
            value_53 = int(value_52) & ((1 << 64) - 1)
            value_54 = float(value_53)
            value_55 = local_t2p_l194_cfeac37c04_6
            value_56 = value_55.cells[3]
            value_56 = value_56._value if not value_56._state else value_56.get()
            value_57 = 32
            value_57 &= 63
            if value_57 >= 64:
                value_58 = 0
            else:
                value_58 = value_56 >> value_57
            value_59 = int(value_58) & ((1 << 64) - 1)
            value_60 = float(value_59)
            value_61 = local_t2p_l195_c327a541d6_9
            value_62 = Type_t2p_rt_host_filesystem_ts_HostPathIdenti_df21cb45c5(True, value_13, value_16, value_20, value_23, value_26, value_29, value_32, value_35, value_38, value_43, value_49, value_54, value_60, value_61)
            local_t2p_l196_c7afb23433_62 = _Cell(value_62)
            value_64 = local_t2p_l196_c7afb23433_62
            value_65 = value_64
            return value_65
        else:
            pass
        value_66 = local_t2p_l192_b4c235048b_0
        value_67 = state._native.identity(value_66, False)
        value_68 = _Tuple([_Cell(_Tuple([_Cell(value_67[0][0]), _Cell(value_67[0][1]), _Cell(value_67[0][2]), _Cell(value_67[0][3]), _Cell(value_67[0][4]), _Cell(value_67[0][5]), _Cell(value_67[0][6]), _Cell(value_67[0][7])])), _Cell(value_67[1]), _Cell(value_67[2]), _Cell(value_67[3]), _Cell(_Vector([_Cell(float(item)) for item in value_67[4]], len(value_67[4])))])
        local_t2p_l197_205f8a75d2_68 = value_68
        value_70 = local_t2p_l197_205f8a75d2_68
        value_71 = value_70.cells[4]
        value_71 = value_71._value if not value_71._state else value_71.get()
        local_t2p_l198_da5bf2b888_71 = _Cell(value_71)
        value_73 = local_t2p_l197_205f8a75d2_68
        value_74 = value_73.cells[0]
        value_74 = value_74._value if not value_74._state else value_74.get()
        value_75 = value_74.cells[0]
        value_75 = value_75._value if not value_75._state else value_75.get()
        value_76 = local_t2p_l197_205f8a75d2_68
        value_77 = value_76.cells[0]
        value_77 = value_77._value if not value_77._state else value_77.get()
        value_78 = value_77.cells[1]
        value_78 = value_78._value if not value_78._state else value_78.get()
        value_79 = local_t2p_l197_205f8a75d2_68
        value_80 = value_79.cells[0]
        value_80 = value_80._value if not value_80._state else value_80.get()
        value_81 = value_80.cells[2]
        value_81 = value_81._value if not value_81._state else value_81.get()
        value_82 = float(value_81)
        value_83 = local_t2p_l197_205f8a75d2_68
        value_84 = value_83.cells[0]
        value_84 = value_84._value if not value_84._state else value_84.get()
        value_85 = value_84.cells[3]
        value_85 = value_85._value if not value_85._state else value_85.get()
        value_86 = local_t2p_l197_205f8a75d2_68
        value_87 = value_86.cells[0]
        value_87 = value_87._value if not value_87._state else value_87.get()
        value_88 = value_87.cells[4]
        value_88 = value_88._value if not value_88._state else value_88.get()
        value_89 = local_t2p_l197_205f8a75d2_68
        value_90 = value_89.cells[0]
        value_90 = value_90._value if not value_90._state else value_90.get()
        value_91 = value_90.cells[5]
        value_91 = value_91._value if not value_91._state else value_91.get()
        value_92 = local_t2p_l197_205f8a75d2_68
        value_93 = value_92.cells[0]
        value_93 = value_93._value if not value_93._state else value_93.get()
        value_94 = value_93.cells[6]
        value_94 = value_94._value if not value_94._state else value_94.get()
        value_95 = local_t2p_l197_205f8a75d2_68
        value_96 = value_95.cells[0]
        value_96 = value_96._value if not value_96._state else value_96.get()
        value_97 = value_96.cells[7]
        value_97 = value_97._value if not value_97._state else value_97.get()
        value_98 = local_t2p_l197_205f8a75d2_68
        value_99 = value_98.cells[1]
        value_99 = value_99._value if not value_99._state else value_99.get()
        value_100 = float(value_99)
        value_101 = local_t2p_l197_205f8a75d2_68
        value_102 = value_101.cells[2]
        value_102 = value_102._value if not value_102._state else value_102.get()
        value_103 = value_102 & 4294967295
        value_104 = int(value_103) & ((1 << 64) - 1)
        value_105 = float(value_104)
        value_106 = local_t2p_l197_205f8a75d2_68
        value_107 = value_106.cells[2]
        value_107 = value_107._value if not value_107._state else value_107.get()
        value_108 = 32
        value_108 &= 63
        if value_108 >= 64:
            value_109 = 0
        else:
            value_109 = value_107 >> value_108
        value_110 = int(value_109) & ((1 << 64) - 1)
        value_111 = float(value_110)
        value_112 = local_t2p_l197_205f8a75d2_68
        value_113 = value_112.cells[3]
        value_113 = value_113._value if not value_113._state else value_113.get()
        value_114 = value_113 & 4294967295
        value_115 = int(value_114) & ((1 << 64) - 1)
        value_116 = float(value_115)
        value_117 = local_t2p_l197_205f8a75d2_68
        value_118 = value_117.cells[3]
        value_118 = value_118._value if not value_118._state else value_118.get()
        value_119 = 32
        value_119 &= 63
        if value_119 >= 64:
            value_120 = 0
        else:
            value_120 = value_118 >> value_119
        value_121 = int(value_120) & ((1 << 64) - 1)
        value_122 = float(value_121)
        value_123 = local_t2p_l198_da5bf2b888_71
        value_124 = Type_t2p_rt_host_filesystem_ts_HostPathIdenti_df21cb45c5(True, value_75, value_78, value_82, value_85, value_88, value_91, value_94, value_97, value_100, value_105, value_111, value_116, value_122, value_123)
        local_t2p_l199_7c77063e68_124 = _Cell(value_124)
        value_126 = local_t2p_l199_7c77063e68_124
        value_127 = value_126
        return value_127
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_919020cc94(state, local_t2p_l200_41909c15b8_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_919020cc94"
    if not _by_value:
        local_t2p_l200_41909c15b8_0 = local_t2p_l200_41909c15b8_0._value if not local_t2p_l200_41909c15b8_0._state else local_t2p_l200_41909c15b8_0.get()
    try:
        value_2 = local_t2p_l200_41909c15b8_0
        value_3 = state._native.readlink(value_2)
        value_4 = _Tuple([_Cell(_Tuple([_Cell(value_3[0][0]), _Cell(value_3[0][1]), _Cell(value_3[0][2]), _Cell(value_3[0][3]), _Cell(value_3[0][4]), _Cell(value_3[0][5]), _Cell(value_3[0][6]), _Cell(value_3[0][7])])), _Cell(_Vector([_Cell(item) for item in value_3[1]], len(value_3[1])))])
        local_t2p_l201_6cec617665_4 = value_4
        value_6 = local_t2p_l201_6cec617665_4
        value_7 = value_6.cells[1]
        value_7 = value_7._value if not value_7._state else value_7.get()
        local_t2p_l202_29620d5fd4_7 = value_7
        value_9 = local_t2p_l202_29620d5fd4_7
        value_10 = local_t2p_l202_29620d5fd4_7
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        if 0 < 0 or value_12 < 0 or 0 > len(value_9.cells) or value_12 > len(value_9.cells) - 0:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_13 = []
        for value_14 in range(0, 0 + value_12):
            value_15 = value_9.cells[value_14]
            value_15 = value_15._value if not value_15._state else value_15.get()
            if not (0 <= value_15 <= 255) or value_15 % 1 != 0:
                raise PortableFault(1, "t2p: invalid native filesystem request")
            value_13.append(_Cell(float(value_15)))
        value_16 = _Vector(value_13, len(value_13))
        local_t2p_l203_4e0e49947a_16 = _Cell(value_16)
        value_18 = local_t2p_l201_6cec617665_4
        value_19 = value_18.cells[0]
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = value_19.cells[0]
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l201_6cec617665_4
        value_22 = value_21.cells[0]
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = value_22.cells[1]
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = local_t2p_l201_6cec617665_4
        value_25 = value_24.cells[0]
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = value_25.cells[2]
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = float(value_26)
        value_28 = local_t2p_l201_6cec617665_4
        value_29 = value_28.cells[0]
        value_29 = value_29._value if not value_29._state else value_29.get()
        value_30 = value_29.cells[3]
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = local_t2p_l201_6cec617665_4
        value_32 = value_31.cells[0]
        value_32 = value_32._value if not value_32._state else value_32.get()
        value_33 = value_32.cells[4]
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = local_t2p_l201_6cec617665_4
        value_35 = value_34.cells[0]
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = value_35.cells[5]
        value_36 = value_36._value if not value_36._state else value_36.get()
        value_37 = local_t2p_l201_6cec617665_4
        value_38 = value_37.cells[0]
        value_38 = value_38._value if not value_38._state else value_38.get()
        value_39 = value_38.cells[6]
        value_39 = value_39._value if not value_39._state else value_39.get()
        value_40 = local_t2p_l201_6cec617665_4
        value_41 = value_40.cells[0]
        value_41 = value_41._value if not value_41._state else value_41.get()
        value_42 = value_41.cells[7]
        value_42 = value_42._value if not value_42._state else value_42.get()
        value_43 = local_t2p_l203_4e0e49947a_16
        value_44 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(True, value_20, value_23, value_27, value_30, value_33, value_36, value_39, value_42, value_43)
        local_t2p_l204_5d2babe075_44 = _Cell(value_44)
        value_46 = local_t2p_l204_5d2babe075_44
        value_47 = value_46
        return value_47
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_cee233c00d(state, local_t2p_l205_1523613f66_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_cee233c00d"
    if not _by_value:
        local_t2p_l205_1523613f66_0 = local_t2p_l205_1523613f66_0._value if not local_t2p_l205_1523613f66_0._state else local_t2p_l205_1523613f66_0.get()
    try:
        value_2 = local_t2p_l205_1523613f66_0
        value_3 = state._native.fs_list_start(value_2)
        if not value_3:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l206_5d7f623191_3 = value_3
        value_5 = local_t2p_l206_5d7f623191_3
        value_6 = value_5 & 4294967295
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = local_t2p_l206_5d7f623191_3
        value_10 = 32
        value_10 &= 63
        if value_10 >= 64:
            value_11 = 0
        else:
            value_11 = value_9 >> value_10
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
        local_t2p_l207_f203ca8f52_14 = _Cell(value_14)
        value_16 = local_t2p_l207_f203ca8f52_14
        value_17 = value_16
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_497f68fb05(state, local_t2p_l208_22c452a454_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_497f68fb05"
    if not _by_value:
        local_t2p_l208_22c452a454_0 = local_t2p_l208_22c452a454_0._value if not local_t2p_l208_22c452a454_0._state else local_t2p_l208_22c452a454_0.get()
    try:
        value_2 = local_t2p_l208_22c452a454_0
        value_3 = state._native.listdir(value_2)
        value_4 = _Tuple([_Cell(_Tuple([_Cell(value_3[0][0]), _Cell(value_3[0][1]), _Cell(value_3[0][2]), _Cell(value_3[0][3]), _Cell(value_3[0][4]), _Cell(value_3[0][5]), _Cell(value_3[0][6]), _Cell(value_3[0][7])])), _Cell(_Vector([_Cell(item) for item in value_3[1]], len(value_3[1])))])
        local_t2p_l209_724b6680cc_4 = value_4
        value_6 = local_t2p_l209_724b6680cc_4
        value_7 = value_6.cells[1]
        value_7 = value_7._value if not value_7._state else value_7.get()
        local_t2p_l210_0f00f135c2_7 = value_7
        value_9 = local_t2p_l210_0f00f135c2_7
        value_10 = local_t2p_l210_0f00f135c2_7
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        if 0 < 0 or value_12 < 0 or 0 > len(value_9.cells) or value_12 > len(value_9.cells) - 0:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_13 = []
        for value_14 in range(0, 0 + value_12):
            value_15 = value_9.cells[value_14]
            value_15 = value_15._value if not value_15._state else value_15.get()
            if not (0 <= value_15 <= 255) or value_15 % 1 != 0:
                raise PortableFault(1, "t2p: invalid native filesystem request")
            value_13.append(_Cell(float(value_15)))
        value_16 = _Vector(value_13, len(value_13))
        local_t2p_l211_804722c2e7_16 = _Cell(value_16)
        value_18 = local_t2p_l209_724b6680cc_4
        value_19 = value_18.cells[0]
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = value_19.cells[0]
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l209_724b6680cc_4
        value_22 = value_21.cells[0]
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = value_22.cells[1]
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = local_t2p_l209_724b6680cc_4
        value_25 = value_24.cells[0]
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = value_25.cells[2]
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = float(value_26)
        value_28 = local_t2p_l209_724b6680cc_4
        value_29 = value_28.cells[0]
        value_29 = value_29._value if not value_29._state else value_29.get()
        value_30 = value_29.cells[3]
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = local_t2p_l209_724b6680cc_4
        value_32 = value_31.cells[0]
        value_32 = value_32._value if not value_32._state else value_32.get()
        value_33 = value_32.cells[4]
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = local_t2p_l209_724b6680cc_4
        value_35 = value_34.cells[0]
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = value_35.cells[5]
        value_36 = value_36._value if not value_36._state else value_36.get()
        value_37 = local_t2p_l209_724b6680cc_4
        value_38 = value_37.cells[0]
        value_38 = value_38._value if not value_38._state else value_38.get()
        value_39 = value_38.cells[6]
        value_39 = value_39._value if not value_39._state else value_39.get()
        value_40 = local_t2p_l209_724b6680cc_4
        value_41 = value_40.cells[0]
        value_41 = value_41._value if not value_41._state else value_41.get()
        value_42 = value_41.cells[7]
        value_42 = value_42._value if not value_42._state else value_42.get()
        value_43 = local_t2p_l211_804722c2e7_16
        value_44 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(True, value_20, value_23, value_27, value_30, value_33, value_36, value_39, value_42, value_43)
        local_t2p_l212_c44a312e45_44 = _Cell(value_44)
        value_46 = local_t2p_l212_c44a312e45_44
        value_47 = value_46
        return value_47
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_1525d05487(state, local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_1525d05487"
    if not _by_value:
        local_t2p_l213_82c75efeee_0 = local_t2p_l213_82c75efeee_0._value if not local_t2p_l213_82c75efeee_0._state else local_t2p_l213_82c75efeee_0.get()
        local_t2p_l214_0cab2ba1c0_1 = local_t2p_l214_0cab2ba1c0_1._value if not local_t2p_l214_0cab2ba1c0_1._state else local_t2p_l214_0cab2ba1c0_1.get()
    try:
        value_3 = local_t2p_l214_0cab2ba1c0_1
        if value_3:
            value_4 = local_t2p_l213_82c75efeee_0
            value_5 = state._native.fs_identity_start(value_4, True)
            if not value_5:
                raise PortableFault(1, "t2p: invalid native filesystem request")
            local_t2p_l215_d22d0faa12_5 = value_5
            value_7 = local_t2p_l215_d22d0faa12_5
            value_8 = value_7 & 4294967295
            value_9 = int(value_8) & ((1 << 64) - 1)
            value_10 = float(value_9)
            value_11 = local_t2p_l215_d22d0faa12_5
            value_12 = 32
            value_12 &= 63
            if value_12 >= 64:
                value_13 = 0
            else:
                value_13 = value_11 >> value_12
            value_14 = int(value_13) & ((1 << 64) - 1)
            value_15 = float(value_14)
            value_16 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_10, value_15)
            local_t2p_l216_8c17a7d239_16 = _Cell(value_16)
            value_18 = local_t2p_l216_8c17a7d239_16
            value_19 = value_18
            return value_19
        else:
            pass
        value_20 = local_t2p_l213_82c75efeee_0
        value_21 = state._native.fs_identity_start(value_20, False)
        if not value_21:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        local_t2p_l217_b4ca42f6f8_21 = value_21
        value_23 = local_t2p_l217_b4ca42f6f8_21
        value_24 = value_23 & 4294967295
        value_25 = int(value_24) & ((1 << 64) - 1)
        value_26 = float(value_25)
        value_27 = local_t2p_l217_b4ca42f6f8_21
        value_28 = 32
        value_28 &= 63
        if value_28 >= 64:
            value_29 = 0
        else:
            value_29 = value_27 >> value_28
        value_30 = int(value_29) & ((1 << 64) - 1)
        value_31 = float(value_30)
        value_32 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_26, value_31)
        local_t2p_l218_d0778f7314_32 = _Cell(value_32)
        value_34 = local_t2p_l218_d0778f7314_32
        value_35 = value_34
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_42d89632ec(state, local_t2p_l219_02df5149c4_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_42d89632ec"
    if not _by_value:
        local_t2p_l219_02df5149c4_0 = local_t2p_l219_02df5149c4_0._value if not local_t2p_l219_02df5149c4_0._state else local_t2p_l219_02df5149c4_0.get()
    try:
        value_2 = local_t2p_l219_02df5149c4_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_4, True)
        value_6 = local_t2p_l219_02df5149c4_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_8, True)
        value_10 = local_t2p_l219_02df5149c4_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = value_12
        if math.isnan(value_13):
            value_13 = 0
        elif math.isinf(value_13):
            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
        else:
            value_13 = int(value_13)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = local_t2p_l219_02df5149c4_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = value_17
        if math.isnan(value_18):
            value_18 = 0
        elif math.isinf(value_18):
            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
        else:
            value_18 = int(value_18)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = 32
        value_20 &= 63
        if value_20 >= 64:
            value_21 = 0
        else:
            value_21 = value_19 << value_20
        value_22 = int(value_21) & ((1 << 64) - 1)
        value_23 = value_14 | value_22
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = state._native.fs_take(value_24, False, 4)
        if value_25 is None:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_26 = _Tuple([_Cell(value_25[0]), _Cell(_Tuple([_Cell(_Tuple([_Cell(value_25[1][0][0]), _Cell(value_25[1][0][1]), _Cell(value_25[1][0][2]), _Cell(value_25[1][0][3]), _Cell(value_25[1][0][4]), _Cell(value_25[1][0][5]), _Cell(value_25[1][0][6]), _Cell(value_25[1][0][7])])), _Cell(value_25[1][1]), _Cell(value_25[1][2]), _Cell(value_25[1][3]), _Cell(_Vector([_Cell(float(item)) for item in value_25[1][4]], len(value_25[1][4])))]))])
        local_t2p_l220_e44eb8cb0e_26 = value_26
        value_28 = local_t2p_l220_e44eb8cb0e_26
        value_29 = value_28.cells[1]
        value_29 = value_29._value if not value_29._state else value_29.get()
        value_30 = value_29.cells[4]
        value_30 = value_30._value if not value_30._state else value_30.get()
        local_t2p_l221_d6c300ab65_30 = _Cell(value_30)
        value_32 = local_t2p_l220_e44eb8cb0e_26
        value_33 = value_32.cells[0]
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = local_t2p_l220_e44eb8cb0e_26
        value_35 = value_34.cells[1]
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = value_35.cells[0]
        value_36 = value_36._value if not value_36._state else value_36.get()
        value_37 = value_36.cells[0]
        value_37 = value_37._value if not value_37._state else value_37.get()
        value_38 = local_t2p_l220_e44eb8cb0e_26
        value_39 = value_38.cells[1]
        value_39 = value_39._value if not value_39._state else value_39.get()
        value_40 = value_39.cells[0]
        value_40 = value_40._value if not value_40._state else value_40.get()
        value_41 = value_40.cells[1]
        value_41 = value_41._value if not value_41._state else value_41.get()
        value_42 = local_t2p_l220_e44eb8cb0e_26
        value_43 = value_42.cells[1]
        value_43 = value_43._value if not value_43._state else value_43.get()
        value_44 = value_43.cells[0]
        value_44 = value_44._value if not value_44._state else value_44.get()
        value_45 = value_44.cells[2]
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = float(value_45)
        value_47 = local_t2p_l220_e44eb8cb0e_26
        value_48 = value_47.cells[1]
        value_48 = value_48._value if not value_48._state else value_48.get()
        value_49 = value_48.cells[0]
        value_49 = value_49._value if not value_49._state else value_49.get()
        value_50 = value_49.cells[3]
        value_50 = value_50._value if not value_50._state else value_50.get()
        value_51 = local_t2p_l220_e44eb8cb0e_26
        value_52 = value_51.cells[1]
        value_52 = value_52._value if not value_52._state else value_52.get()
        value_53 = value_52.cells[0]
        value_53 = value_53._value if not value_53._state else value_53.get()
        value_54 = value_53.cells[4]
        value_54 = value_54._value if not value_54._state else value_54.get()
        value_55 = local_t2p_l220_e44eb8cb0e_26
        value_56 = value_55.cells[1]
        value_56 = value_56._value if not value_56._state else value_56.get()
        value_57 = value_56.cells[0]
        value_57 = value_57._value if not value_57._state else value_57.get()
        value_58 = value_57.cells[5]
        value_58 = value_58._value if not value_58._state else value_58.get()
        value_59 = local_t2p_l220_e44eb8cb0e_26
        value_60 = value_59.cells[1]
        value_60 = value_60._value if not value_60._state else value_60.get()
        value_61 = value_60.cells[0]
        value_61 = value_61._value if not value_61._state else value_61.get()
        value_62 = value_61.cells[6]
        value_62 = value_62._value if not value_62._state else value_62.get()
        value_63 = local_t2p_l220_e44eb8cb0e_26
        value_64 = value_63.cells[1]
        value_64 = value_64._value if not value_64._state else value_64.get()
        value_65 = value_64.cells[0]
        value_65 = value_65._value if not value_65._state else value_65.get()
        value_66 = value_65.cells[7]
        value_66 = value_66._value if not value_66._state else value_66.get()
        value_67 = local_t2p_l220_e44eb8cb0e_26
        value_68 = value_67.cells[1]
        value_68 = value_68._value if not value_68._state else value_68.get()
        value_69 = value_68.cells[1]
        value_69 = value_69._value if not value_69._state else value_69.get()
        value_70 = float(value_69)
        value_71 = local_t2p_l220_e44eb8cb0e_26
        value_72 = value_71.cells[1]
        value_72 = value_72._value if not value_72._state else value_72.get()
        value_73 = value_72.cells[2]
        value_73 = value_73._value if not value_73._state else value_73.get()
        value_74 = value_73 & 4294967295
        value_75 = int(value_74) & ((1 << 64) - 1)
        value_76 = float(value_75)
        value_77 = local_t2p_l220_e44eb8cb0e_26
        value_78 = value_77.cells[1]
        value_78 = value_78._value if not value_78._state else value_78.get()
        value_79 = value_78.cells[2]
        value_79 = value_79._value if not value_79._state else value_79.get()
        value_80 = 32
        value_80 &= 63
        if value_80 >= 64:
            value_81 = 0
        else:
            value_81 = value_79 >> value_80
        value_82 = int(value_81) & ((1 << 64) - 1)
        value_83 = float(value_82)
        value_84 = local_t2p_l220_e44eb8cb0e_26
        value_85 = value_84.cells[1]
        value_85 = value_85._value if not value_85._state else value_85.get()
        value_86 = value_85.cells[3]
        value_86 = value_86._value if not value_86._state else value_86.get()
        value_87 = value_86 & 4294967295
        value_88 = int(value_87) & ((1 << 64) - 1)
        value_89 = float(value_88)
        value_90 = local_t2p_l220_e44eb8cb0e_26
        value_91 = value_90.cells[1]
        value_91 = value_91._value if not value_91._state else value_91.get()
        value_92 = value_91.cells[3]
        value_92 = value_92._value if not value_92._state else value_92.get()
        value_93 = 32
        value_93 &= 63
        if value_93 >= 64:
            value_94 = 0
        else:
            value_94 = value_92 >> value_93
        value_95 = int(value_94) & ((1 << 64) - 1)
        value_96 = float(value_95)
        value_97 = local_t2p_l221_d6c300ab65_30
        value_98 = Type_t2p_rt_host_filesystem_ts_HostPathIdenti_df21cb45c5(value_33, value_37, value_41, value_46, value_50, value_54, value_58, value_62, value_66, value_70, value_76, value_83, value_89, value_96, value_97)
        local_t2p_l222_6f0d581dde_98 = _Cell(value_98)
        value_100 = local_t2p_l222_6f0d581dde_98
        value_101 = value_100
        return value_101
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_filesystem_ts_t2p_inert_stat_17be1a79c5(state) -> None:
    "Generated function: fn_t2p_rt_host_filesystem_ts_t2p_inert_stat_17be1a79c5"
    try:
        return None
    except _Return as returned:
        return returned.value
