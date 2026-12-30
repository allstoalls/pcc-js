# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_6118474bb2(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_6118474bb2"
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l0_f2d30b3280_0.get()
                        value_4 = local_t2p_l1_135d58562b_1.get()
                        value_5 = _roots.keep(state._native.filesystem(value_3, value_4.encode('utf-8'), 0, 'Rename', False))
                        value_6 = _roots.keep(_Tuple([_Cell(value_5[0]), _Cell(value_5[1]), _Cell(value_5[2]), _Cell(value_5[3]), _Cell(value_5[4]), _Cell(value_5[5]), _Cell(value_5[6]), _Cell(value_5[7])]))
                        local_t2p_l2_2f5406a576_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2_2f5406a576_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_8 = local_t2p_l2_2f5406a576_6
                        value_9 = value_8.cells[0].get()
                        value_10 = local_t2p_l2_2f5406a576_6
                        value_11 = value_10.cells[1].get()
                        value_12 = local_t2p_l2_2f5406a576_6
                        value_13 = value_12.cells[2].get()
                        value_14 = float(value_13)
                        value_15 = local_t2p_l2_2f5406a576_6
                        value_16 = value_15.cells[3].get()
                        value_17 = local_t2p_l2_2f5406a576_6
                        value_18 = value_17.cells[4].get()
                        value_19 = local_t2p_l2_2f5406a576_6
                        value_20 = value_19.cells[5].get()
                        value_21 = local_t2p_l2_2f5406a576_6
                        value_22 = value_21.cells[6].get()
                        value_23 = local_t2p_l2_2f5406a576_6
                        value_24 = value_23.cells[7].get()
                        value_25 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_9, value_11, value_14, value_16, value_18, value_20, value_22, value_24)
                        local_t2p_l3_4724bf89c3_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l3_4724bf89c3_25)
                    value_28 = value_27
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_8da2f414e7(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_8da2f414e7"
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l4_683efe3e44_0.get()
                        value_4 = local_t2p_l5_b0cb50bf84_1.get()
                        value_5 = _roots.keep(state._native.filesystem(value_3, value_4.encode('utf-8'), 0, 'Symlink', False))
                        value_6 = _roots.keep(_Tuple([_Cell(value_5[0]), _Cell(value_5[1]), _Cell(value_5[2]), _Cell(value_5[3]), _Cell(value_5[4]), _Cell(value_5[5]), _Cell(value_5[6]), _Cell(value_5[7])]))
                        local_t2p_l6_67104717c4_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l6_67104717c4_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_8 = local_t2p_l6_67104717c4_6
                        value_9 = value_8.cells[0].get()
                        value_10 = local_t2p_l6_67104717c4_6
                        value_11 = value_10.cells[1].get()
                        value_12 = local_t2p_l6_67104717c4_6
                        value_13 = value_12.cells[2].get()
                        value_14 = float(value_13)
                        value_15 = local_t2p_l6_67104717c4_6
                        value_16 = value_15.cells[3].get()
                        value_17 = local_t2p_l6_67104717c4_6
                        value_18 = value_17.cells[4].get()
                        value_19 = local_t2p_l6_67104717c4_6
                        value_20 = value_19.cells[5].get()
                        value_21 = local_t2p_l6_67104717c4_6
                        value_22 = value_21.cells[6].get()
                        value_23 = local_t2p_l6_67104717c4_6
                        value_24 = value_23.cells[7].get()
                        value_25 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_9, value_11, value_14, value_16, value_18, value_20, value_22, value_24)
                        local_t2p_l7_cf2c831fd4_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l7_cf2c831fd4_25)
                    value_28 = value_27
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_e92c8c22b0(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_e92c8c22b0"
    with state._heap.frame(state, (local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l8_73d7c64049_0.get()
                        value_4 = local_t2p_l9_48b1474cb7_1.get()
                        value_5 = _roots.keep(value_4.encode('utf-8'))
                        value_6 = _roots.keep(state._native.fs_start(value_3, value_5, 0, 'Rename', False))
                        if not value_6:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l10_bfb1783f2d_6 = value_6
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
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
                        local_t2p_l11_3de17e38ad_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l11_3de17e38ad_17)
                    value_20 = value_19
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_f1b71006ef(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_f1b71006ef"
    with state._heap.frame(state, (local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l12_ce5cecb714_0.get()
                        value_4 = local_t2p_l13_7c5e0b83ce_1.get()
                        value_5 = _roots.keep(value_4.encode('utf-8'))
                        value_6 = _roots.keep(state._native.fs_start(value_3, value_5, 0, 'Symlink', False))
                        if not value_6:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l14_1e0578a88a_6 = value_6
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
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
                        local_t2p_l15_c11a0aeb31_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l15_c11a0aeb31_17)
                    value_20 = value_19
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_4c3fa81ef1(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_4c3fa81ef1"
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l16_0ee134e0ea_0.get()
                        value_4 = local_t2p_l17_abcbcd630c_1.get()
                        value_5 = _roots.keep(value_4.encode('utf-8'))
                        value_6 = _roots.keep(state._native.fs_start(value_3, value_5, 0, 'Link', False))
                        if not value_6:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l18_8601e4b9fd_6 = value_6
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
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
                        local_t2p_l19_4c1a73dcb3_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l19_4c1a73dcb3_17)
                    value_20 = value_19
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_31f787e69a(state, local_t2p_l20_414de710bd_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_31f787e69a"
    with state._heap.frame(state, (local_t2p_l20_414de710bd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l20_414de710bd_0.get()
                        value_3 = _roots.keep(state._native.fs_start(value_2, b'', 0, "InspectLink", False))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l21_5df930dc86_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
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
                        local_t2p_l22_ac72df1520_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l22_ac72df1520_14)
                    value_17 = value_16
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_0eeb99e270(state, local_t2p_l23_70c7383ef8_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_0eeb99e270"
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l23_70c7383ef8_0.get()
                        value_3 = _roots.keep(state._native.fs_start(value_2, b'', 0, "Unlink", False))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l24_80c640f929_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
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
                        local_t2p_l25_e68f9c066f_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l25_e68f9c066f_14)
                    value_17 = value_16
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_cb79f56157(state, local_t2p_l26_3953cfda15_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_cb79f56157"
    with state._heap.frame(state, (local_t2p_l26_3953cfda15_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l26_3953cfda15_0.get()
                        value_3 = _roots.keep(state._native.fs_start(value_2, b'', 0, "RemoveDirectory", False))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l27_bbe1d21ecf_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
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
                        local_t2p_l28_fa5f01525c_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l28_fa5f01525c_14)
                    value_17 = value_16
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, local_t2p_l29_4c5d1997b2_0) -> None:
    "Generated function: fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c"
    with state._heap.frame(state, (local_t2p_l29_4c5d1997b2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l29_4c5d1997b2_0.get()
                value_3 = value_2 < 0.0
                value_4 = value_3
                if not value_3:
                    value_5 = local_t2p_l29_4c5d1997b2_0.get()
                    value_6 = value_5 > 4294967295.0
                    value_4 = value_6
                value_7 = value_4
                if not value_4:
                    value_8 = local_t2p_l29_4c5d1997b2_0.get()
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
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: invalid native filesystem request")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_3ae42bb936(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_3ae42bb936"
    with state._heap.frame(state, (local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l31_c45a39a612_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l31_c45a39a612_1.get()
                    value_7 = value_6 > 7.0
                    value_5 = value_7
                value_8 = value_5
                if not value_5:
                    value_9 = local_t2p_l31_c45a39a612_1.get()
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
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: invalid native filesystem request")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l30_f4b3324412_0.get()
                        value_13 = local_t2p_l31_c45a39a612_1.get()
                        value_14 = value_13
                        if math.isnan(value_14):
                            value_14 = 0
                        elif math.isinf(value_14):
                            value_14 = ((1 << 32) - 1) if value_14 > 0 else 0
                        else:
                            value_14 = int(value_14)
                        value_15 = int(value_14) & ((1 << 32) - 1)
                        value_16 = _roots.keep(state._native.fs_start(value_12, b'', value_15, 'Access', False))
                        if not value_16:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l32_adacdc6612_16 = value_16
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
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
                        local_t2p_l33_2273933e52_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l33_2273933e52_27)
                    value_30 = value_29
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_2bb19c3ef0(state, local_t2p_l34_ff37ecc8ca_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_2bb19c3ef0"
    with state._heap.frame(state, (local_t2p_l34_ff37ecc8ca_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l34_ff37ecc8ca_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l34_ff37ecc8ca_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l34_ff37ecc8ca_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                        value_15 = value_14
                        if math.isnan(value_15):
                            value_15 = 0
                        elif math.isinf(value_15):
                            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                        else:
                            value_15 = int(value_15)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = local_t2p_l34_ff37ecc8ca_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                        value_20 = value_19
                        if math.isnan(value_20):
                            value_20 = 0
                        elif math.isinf(value_20):
                            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                        else:
                            value_20 = int(value_20)
                        value_21 = int(value_20) & ((1 << 64) - 1)
                        value_22 = 32
                        value_22 &= 63
                        if value_22 >= 64:
                            value_23 = 0
                        else:
                            value_23 = value_21 << value_22
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = value_16 | value_24
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = _roots.keep(state._native.fs_take(value_26, False, 0))
                        if value_27 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_28 = _roots.keep(_Tuple([_Cell(value_27[0]), _Cell(_Tuple([_Cell(value_27[1][0]), _Cell(value_27[1][1]), _Cell(value_27[1][2]), _Cell(value_27[1][3]), _Cell(value_27[1][4]), _Cell(value_27[1][5]), _Cell(value_27[1][6]), _Cell(value_27[1][7])]))]))
                        local_t2p_l35_b2aa569bbd_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_30 = local_t2p_l35_b2aa569bbd_28
                        value_31 = value_30.cells[0].get()
                        value_32 = local_t2p_l35_b2aa569bbd_28
                        value_33 = value_32.cells[1].get()
                        value_34 = value_33.cells[0].get()
                        value_35 = local_t2p_l35_b2aa569bbd_28
                        value_36 = value_35.cells[1].get()
                        value_37 = value_36.cells[1].get()
                        value_38 = local_t2p_l35_b2aa569bbd_28
                        value_39 = value_38.cells[1].get()
                        value_40 = value_39.cells[2].get()
                        value_41 = float(value_40)
                        value_42 = local_t2p_l35_b2aa569bbd_28
                        value_43 = value_42.cells[1].get()
                        value_44 = value_43.cells[3].get()
                        value_45 = local_t2p_l35_b2aa569bbd_28
                        value_46 = value_45.cells[1].get()
                        value_47 = value_46.cells[4].get()
                        value_48 = local_t2p_l35_b2aa569bbd_28
                        value_49 = value_48.cells[1].get()
                        value_50 = value_49.cells[5].get()
                        value_51 = local_t2p_l35_b2aa569bbd_28
                        value_52 = value_51.cells[1].get()
                        value_53 = value_52.cells[6].get()
                        value_54 = local_t2p_l35_b2aa569bbd_28
                        value_55 = value_54.cells[1].get()
                        value_56 = value_55.cells[7].get()
                        value_57 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(value_31, value_34, value_37, value_41, value_44, value_47, value_50, value_53, value_56)
                        local_t2p_l36_817f2a98e4_57 = _roots.bind(_Cell(value_57))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = _roots.keep(local_t2p_l36_817f2a98e4_57)
                    value_60 = value_59
                _roots.operands[0].append(value_60)
                return value_60
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_14749b846c(state, local_t2p_l37_91a9f6584d_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_14749b846c"
    with state._heap.frame(state, (local_t2p_l37_91a9f6584d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l38_1ba6fabe56_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l38_1ba6fabe56_2)
                    value_5 = value_4
                local_t2p_l39_f5e4bdac94_5 = value_5
                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Vector([], 0)
                        local_t2p_l40_8779ef86a9_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l40_8779ef86a9_7)
                    value_10 = value_9
                local_t2p_l41_2e65edf862_10 = value_10
                _roots.scopes[-1].append(local_t2p_l41_2e65edf862_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l42_cf6373f4d7_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l42_cf6373f4d7_11
                            value_14 = local_t2p_l37_91a9f6584d_0.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 < value_18
                            value_20 = value_19
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_20:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l37_91a9f6584d_0.get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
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
                                value_26 = value_22.cells[value_25].get()
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_29)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l37_91a9f6584d_0.get()
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l42_cf6373f4d7_11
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
                                value_36 = value_32.cells[value_35].get()
                                _stmt_stack[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_39)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_41 = local_t2p_l39_f5e4bdac94_5
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l37_91a9f6584d_0.get()
                                _stmt_stack[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = local_t2p_l42_cf6373f4d7_11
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
                                value_48 = value_44.cells[value_47].get()
                                _stmt_stack[-1].append(value_48)
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                                value_51 = value_42.capacity
                                try:
                                    value_42.cells.append(_Cell(value_50))
                                    value_52 = len(value_42.cells)
                                    value_42.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                                    if value_42.capacity != value_51:
                                        value_42.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_53 = local_t2p_l41_2e65edf862_10
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l37_91a9f6584d_0.get()
                                _stmt_stack[-1].append(value_55)
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l42_cf6373f4d7_11
                                value_58 = value_57
                                if math.isnan(value_58):
                                    value_58 = 0
                                elif math.isinf(value_58):
                                    value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                                else:
                                    value_58 = int(value_58)
                                value_59 = int(value_58) & ((1 << 64) - 1)
                                if value_59 < 0 or value_59 >= len(value_56.cells):
                                    raise PortableFault(1, None)
                                value_60 = value_56.cells[value_59].get()
                                _stmt_stack[-1].append(value_60)
                                if value_60 is None:
                                    raise PortableFault(1, None)
                                value_61 = value_60.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                                value_63 = value_54.capacity
                                try:
                                    value_54.cells.append(_Cell(value_62))
                                    value_64 = len(value_54.cells)
                                    value_54.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                                    if value_54.capacity != value_63:
                                        value_54.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_65 = local_t2p_l42_cf6373f4d7_11
                                value_66 = value_65 + 1.0
                                local_t2p_l42_cf6373f4d7_11 = value_66
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_67 = local_t2p_l37_91a9f6584d_0.get()
                _stmt_stack[-1].append(value_67)
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67.get()
                _stmt_stack[-1].append(value_68)
                value_69 = len(value_68.cells)
                value_70 = int(value_69) & ((1 << 64) - 1)
                value_71 = float(value_70)
                value_72 = value_71 == 0.0
                if value_72:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_73 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(0.0, 0.0)
                                local_t2p_l43_afdf41e8b9_73 = _roots.bind(_Cell(value_73))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_75 = _roots.keep(local_t2p_l43_afdf41e8b9_73)
                            value_76 = value_75
                        _roots.operands[0].append(value_76)
                        return value_76
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_77 = local_t2p_l39_f5e4bdac94_5
                        local_t2p_l44_98e87f3811_77 = value_77
                        _roots.scopes[-1].append(local_t2p_l44_98e87f3811_77)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_79 = local_t2p_l41_2e65edf862_10
                        local_t2p_l45_43479e4ff3_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_79)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_81 = local_t2p_l44_98e87f3811_77
                        if value_81 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_82 = value_81.get()
                        value_83 = len(value_82.cells)
                        value_84 = int(value_83) & ((1 << 64) - 1)
                        local_t2p_l46_1d7e83e9bb_84 = value_84
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_86 = local_t2p_l46_1d7e83e9bb_84
                        value_87 = local_t2p_l45_43479e4ff3_79
                        if value_87 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_88 = value_87.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = len(value_88.cells)
                        value_90 = int(value_89) & ((1 << 64) - 1)
                        value_91 = value_86 != value_90
                        if value_91:
                            _stmt_stack.append([])
                            try:
                                raise PortableFault(1, "t2p: invalid native filesystem request")
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_92 = _Vector([], 0)
                        local_t2p_l47_e24738c294_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_92)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l48_6e13c3f6c3_93 = 0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_95 = local_t2p_l48_6e13c3f6c3_93
                                value_96 = local_t2p_l46_1d7e83e9bb_84
                                value_97 = value_95 < value_96
                                value_98 = value_97
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_98:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_99 = local_t2p_l47_e24738c294_92
                                    value_100 = local_t2p_l44_98e87f3811_77
                                    if value_100 is None:
                                        raise PortableFault(1, "t2p: invalid native filesystem request")
                                    value_101 = value_100.get()
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = local_t2p_l48_6e13c3f6c3_93
                                    if value_102 < 0 or value_102 >= len(value_101.cells):
                                        raise PortableFault(1, "t2p: invalid native filesystem request")
                                    value_103 = value_101.cells[value_102].get()
                                    value_104 = value_103
                                    if math.isnan(value_104):
                                        value_104 = 0
                                    elif math.isinf(value_104):
                                        value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                                    else:
                                        value_104 = int(value_104)
                                    value_105 = int(value_104) & ((1 << 64) - 1)
                                    value_106 = local_t2p_l45_43479e4ff3_79
                                    if value_106 is None:
                                        raise PortableFault(1, "t2p: invalid native filesystem request")
                                    value_107 = value_106.get()
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = local_t2p_l48_6e13c3f6c3_93
                                    if value_108 < 0 or value_108 >= len(value_107.cells):
                                        raise PortableFault(1, "t2p: invalid native filesystem request")
                                    value_109 = value_107.cells[value_108].get()
                                    value_110 = value_109
                                    if math.isnan(value_110):
                                        value_110 = 0
                                    elif math.isinf(value_110):
                                        value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                                    else:
                                        value_110 = int(value_110)
                                    value_111 = int(value_110) & ((1 << 64) - 1)
                                    value_112 = 32
                                    value_112 &= 63
                                    if value_112 >= 64:
                                        value_113 = 0
                                    else:
                                        value_113 = value_111 << value_112
                                    value_114 = int(value_113) & ((1 << 64) - 1)
                                    value_115 = value_105 | value_114
                                    value_116 = int(value_115) & ((1 << 64) - 1)
                                    value_117 = value_99.capacity
                                    try:
                                        value_99.cells.append(_Cell(value_116))
                                        value_118 = len(value_99.cells)
                                        value_99.capacity = value_117 if value_118 <= value_117 else max(value_118, max(1, value_117 * 2))
                                        if value_99.capacity != value_117:
                                            value_99.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, "t2p: invalid native filesystem request")
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                try:
                                    value_119 = local_t2p_l48_6e13c3f6c3_93
                                    value_120 = value_119 + 1
                                    value_121 = int(value_120) & ((1 << 64) - 1)
                                    local_t2p_l48_6e13c3f6c3_93 = value_121
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Continue:
                                continue
                            except _Break:
                                break
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_122 = local_t2p_l47_e24738c294_92
                        value_123 = _roots.keep([cell.get() for cell in value_122.cells])
                        value_124 = _roots.keep(state._native.fs_next(value_123, False))
                        if value_124 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l49_dfa465f779_124 = value_124
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_126 = local_t2p_l49_dfa465f779_124
                        value_127 = value_126 & 4294967295
                        value_128 = int(value_127) & ((1 << 64) - 1)
                        value_129 = float(value_128)
                        value_130 = local_t2p_l49_dfa465f779_124
                        value_131 = 32
                        value_131 &= 63
                        if value_131 >= 64:
                            value_132 = 0
                        else:
                            value_132 = value_130 >> value_131
                        value_133 = int(value_132) & ((1 << 64) - 1)
                        value_134 = float(value_133)
                        value_135 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_129, value_134)
                        local_t2p_l50_a93244f920_135 = _roots.bind(_Cell(value_135))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_137 = _roots.keep(local_t2p_l50_a93244f920_135)
                    value_138 = value_137
                _roots.operands[0].append(value_138)
                return value_138
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_25b8c16db2(state, local_t2p_l51_495981ac44_0) -> None:
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_25b8c16db2"
    with state._heap.frame(state, (local_t2p_l51_495981ac44_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l51_495981ac44_0.get()
                value_3 = value_2 < 1.0
                value_4 = value_3
                if not value_3:
                    value_5 = local_t2p_l51_495981ac44_0.get()
                    value_6 = value_5 > 1024.0
                    value_4 = value_6
                value_7 = value_4
                if not value_4:
                    value_8 = local_t2p_l51_495981ac44_0.get()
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
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: invalid native filesystem request")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l51_495981ac44_0.get()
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_b28814317a(state, local_t2p_l52_4223434bf1_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_b28814317a"
    with state._heap.frame(state, (local_t2p_l52_4223434bf1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l52_4223434bf1_0.get()
                        value_3 = _roots.keep(state._native.file_start('file_open', value_2, b'', 0, "ExistingReadOnly", 0))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l53_5fc9cb59f5_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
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
                        local_t2p_l54_0591951947_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l54_0591951947_14)
                    value_17 = value_16
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_f0a2a68c8c(state, local_t2p_l55_88de113ff7_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_f0a2a68c8c"
    with state._heap.frame(state, (local_t2p_l55_88de113ff7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l55_88de113ff7_0.get()
                        value_3 = _roots.keep(state._native.file_start('file_open', value_2, b'', 0, "ExistingDirectory", 0))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l56_3eec12e389_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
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
                        local_t2p_l57_b6d032597d_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l57_b6d032597d_14)
                    value_17 = value_16
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_ab3ff85b3c(state, local_t2p_l58_6c79e4146d_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_ab3ff85b3c"
    with state._heap.frame(state, (local_t2p_l58_6c79e4146d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l58_6c79e4146d_0.get()
                        value_3 = _roots.keep(state._native.fs_realpath_start(value_2))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l59_1390630493_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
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
                        local_t2p_l60_9f8a8b22eb_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l60_9f8a8b22eb_14)
                    value_17 = value_16
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_a83f1380bd(state, local_t2p_l61_2f58a2b6a6_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_a83f1380bd"
    with state._heap.frame(state, (local_t2p_l61_2f58a2b6a6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l61_2f58a2b6a6_0.get()
                        value_3 = _roots.keep(state._native.fs_readlink_start(value_2))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l62_b3013a9588_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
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
                        local_t2p_l63_db453540ac_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l63_db453540ac_14)
                    value_17 = value_16
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_a16b047316(state, local_t2p_l64_adcd6ff785_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_a16b047316"
    with state._heap.frame(state, (local_t2p_l64_adcd6ff785_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l64_adcd6ff785_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l64_adcd6ff785_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l64_adcd6ff785_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                        value_15 = value_14
                        if math.isnan(value_15):
                            value_15 = 0
                        elif math.isinf(value_15):
                            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                        else:
                            value_15 = int(value_15)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = local_t2p_l64_adcd6ff785_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                        value_20 = value_19
                        if math.isnan(value_20):
                            value_20 = 0
                        elif math.isinf(value_20):
                            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                        else:
                            value_20 = int(value_20)
                        value_21 = int(value_20) & ((1 << 64) - 1)
                        value_22 = 32
                        value_22 &= 63
                        if value_22 >= 64:
                            value_23 = 0
                        else:
                            value_23 = value_21 << value_22
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = value_16 | value_24
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = _roots.keep(state._native.fs_take(value_26, False, 1))
                        if value_27 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_28 = _roots.keep(_Tuple([_Cell(value_27[0]), _Cell(_Tuple([_Cell(_Tuple([_Cell(value_27[1][0][0]), _Cell(value_27[1][0][1]), _Cell(value_27[1][0][2]), _Cell(value_27[1][0][3]), _Cell(value_27[1][0][4]), _Cell(value_27[1][0][5]), _Cell(value_27[1][0][6]), _Cell(value_27[1][0][7])])), _Cell(value_27[1][1])]))]))
                        local_t2p_l65_f9c133897b_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l65_f9c133897b_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_30 = local_t2p_l65_f9c133897b_28
                        value_31 = value_30.cells[0].get()
                        value_32 = local_t2p_l65_f9c133897b_28
                        value_33 = value_32.cells[1].get()
                        value_34 = value_33.cells[0].get()
                        value_35 = value_34.cells[0].get()
                        value_36 = local_t2p_l65_f9c133897b_28
                        value_37 = value_36.cells[1].get()
                        value_38 = value_37.cells[0].get()
                        value_39 = value_38.cells[1].get()
                        value_40 = local_t2p_l65_f9c133897b_28
                        value_41 = value_40.cells[1].get()
                        value_42 = value_41.cells[0].get()
                        value_43 = value_42.cells[2].get()
                        value_44 = float(value_43)
                        value_45 = local_t2p_l65_f9c133897b_28
                        value_46 = value_45.cells[1].get()
                        value_47 = value_46.cells[0].get()
                        value_48 = value_47.cells[3].get()
                        value_49 = local_t2p_l65_f9c133897b_28
                        value_50 = value_49.cells[1].get()
                        value_51 = value_50.cells[0].get()
                        value_52 = value_51.cells[4].get()
                        value_53 = local_t2p_l65_f9c133897b_28
                        value_54 = value_53.cells[1].get()
                        value_55 = value_54.cells[0].get()
                        value_56 = value_55.cells[5].get()
                        value_57 = local_t2p_l65_f9c133897b_28
                        value_58 = value_57.cells[1].get()
                        value_59 = value_58.cells[0].get()
                        value_60 = value_59.cells[6].get()
                        value_61 = local_t2p_l65_f9c133897b_28
                        value_62 = value_61.cells[1].get()
                        value_63 = value_62.cells[0].get()
                        value_64 = value_63.cells[7].get()
                        value_65 = local_t2p_l65_f9c133897b_28
                        value_66 = value_65.cells[1].get()
                        value_67 = value_66.cells[1].get()
                        value_68 = value_67 & 4294967295
                        value_69 = int(value_68) & ((1 << 64) - 1)
                        value_70 = float(value_69)
                        value_71 = local_t2p_l65_f9c133897b_28
                        value_72 = value_71.cells[1].get()
                        value_73 = value_72.cells[1].get()
                        value_74 = 32
                        value_74 &= 63
                        if value_74 >= 64:
                            value_75 = 0
                        else:
                            value_75 = value_73 >> value_74
                        value_76 = int(value_75) & ((1 << 64) - 1)
                        value_77 = float(value_76)
                        value_78 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(value_31, value_35, value_39, value_44, value_48, value_52, value_56, value_60, value_64, value_70, value_77)
                        local_t2p_l66_5e235f308e_78 = _roots.bind(_Cell(value_78))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_80 = _roots.keep(local_t2p_l66_5e235f308e_78)
                    value_81 = value_80
                _roots.operands[0].append(value_81)
                return value_81
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_c71a33e92f(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_c71a33e92f"
    with state._heap.frame(state, (local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l67_c324e1f797_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l67_c324e1f797_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l68_7c1e8a52bd_1.get()
                value_14 = value_13 < 0.0
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l68_7c1e8a52bd_1.get()
                    value_17 = value_16 > 1048576.0
                    value_15 = value_17
                value_18 = value_15
                if not value_15:
                    value_19 = local_t2p_l68_7c1e8a52bd_1.get()
                    if 1.0 == 0.0:
                        value_20 = float('nan')
                    else:
                        try:
                            value_20 = math.fmod(value_19, 1.0)
                        except ValueError:
                            value_20 = float('nan')
                    value_21 = value_20 != 0.0
                    value_18 = value_21
                if value_18:
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: invalid native filesystem request")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l67_c324e1f797_0.get()
                        _stmt_stack[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                        value_25 = value_24
                        if math.isnan(value_25):
                            value_25 = 0
                        elif math.isinf(value_25):
                            value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                        else:
                            value_25 = int(value_25)
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = local_t2p_l67_c324e1f797_0.get()
                        _stmt_stack[-1].append(value_27)
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
                        value_30 = value_29
                        if math.isnan(value_30):
                            value_30 = 0
                        elif math.isinf(value_30):
                            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                        else:
                            value_30 = int(value_30)
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        value_32 = 32
                        value_32 &= 63
                        if value_32 >= 64:
                            value_33 = 0
                        else:
                            value_33 = value_31 << value_32
                        value_34 = int(value_33) & ((1 << 64) - 1)
                        value_35 = value_26 | value_34
                        value_36 = int(value_35) & ((1 << 64) - 1)
                        value_37 = local_t2p_l68_7c1e8a52bd_1.get()
                        value_38 = value_37
                        if math.isnan(value_38):
                            value_38 = 0
                        elif math.isinf(value_38):
                            value_38 = ((1 << 32) - 1) if value_38 > 0 else 0
                        else:
                            value_38 = int(value_38)
                        value_39 = int(value_38) & ((1 << 32) - 1)
                        value_40 = _roots.keep(state._native.file_start('file_read_some', '', b'', value_39, '', value_36))
                        if not value_40:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l69_b7c6e616fa_40 = value_40
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_42 = local_t2p_l69_b7c6e616fa_40
                        value_43 = value_42 & 4294967295
                        value_44 = int(value_43) & ((1 << 64) - 1)
                        value_45 = float(value_44)
                        value_46 = local_t2p_l69_b7c6e616fa_40
                        value_47 = 32
                        value_47 &= 63
                        if value_47 >= 64:
                            value_48 = 0
                        else:
                            value_48 = value_46 >> value_47
                        value_49 = int(value_48) & ((1 << 64) - 1)
                        value_50 = float(value_49)
                        value_51 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_45, value_50)
                        local_t2p_l70_df915044d4_51 = _roots.bind(_Cell(value_51))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = _roots.keep(local_t2p_l70_df915044d4_51)
                    value_54 = value_53
                _roots.operands[0].append(value_54)
                return value_54
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_2e9eefc695(state, local_t2p_l71_410ee583b3_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_2e9eefc695"
    with state._heap.frame(state, (local_t2p_l71_410ee583b3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l71_410ee583b3_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l71_410ee583b3_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l71_410ee583b3_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                        value_15 = value_14
                        if math.isnan(value_15):
                            value_15 = 0
                        elif math.isinf(value_15):
                            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                        else:
                            value_15 = int(value_15)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = local_t2p_l71_410ee583b3_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                        value_20 = value_19
                        if math.isnan(value_20):
                            value_20 = 0
                        elif math.isinf(value_20):
                            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                        else:
                            value_20 = int(value_20)
                        value_21 = int(value_20) & ((1 << 64) - 1)
                        value_22 = 32
                        value_22 &= 63
                        if value_22 >= 64:
                            value_23 = 0
                        else:
                            value_23 = value_21 << value_22
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = value_16 | value_24
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = _roots.keep(state._native.fs_take(value_26, False, 2))
                        if value_27 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_28 = _roots.keep(_Tuple([_Cell(value_27[0]), _Cell(_Tuple([_Cell(_Tuple([_Cell(value_27[1][0][0]), _Cell(value_27[1][0][1]), _Cell(value_27[1][0][2]), _Cell(value_27[1][0][3]), _Cell(value_27[1][0][4]), _Cell(value_27[1][0][5]), _Cell(value_27[1][0][6]), _Cell(value_27[1][0][7])])), _Cell(_Vector([_Cell(item) for item in value_27[1][1]], len(value_27[1][1])))]))]))
                        local_t2p_l72_8a8b358134_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l72_8a8b358134_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_30 = local_t2p_l72_8a8b358134_28
                        value_31 = value_30.cells[1].get()
                        value_32 = value_31.cells[1].get()
                        local_t2p_l73_0c46b7f83c_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_32)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l73_0c46b7f83c_32
                        value_35 = local_t2p_l73_0c46b7f83c_32
                        value_36 = len(value_35.cells)
                        value_37 = int(value_36) & ((1 << 64) - 1)
                        if 0 < 0 or value_37 < 0 or 0 > len(value_34.cells) or value_37 > len(value_34.cells) - 0:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_38 = _roots.keep([])
                        for value_39 in range(0, 0 + value_37):
                            value_40 = _roots.keep(value_34.cells[value_39].get())
                            if not (0 <= value_40 <= 255) or value_40 % 1 != 0:
                                raise PortableFault(1, "t2p: invalid native filesystem request")
                            value_38.append(_Cell(float(value_40)))
                        value_41 = _roots.keep(_Vector(value_38, len(value_38)))
                        local_t2p_l74_dfd2936577_41 = _roots.bind(_Cell(value_41))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_43 = local_t2p_l72_8a8b358134_28
                        value_44 = value_43.cells[0].get()
                        value_45 = local_t2p_l72_8a8b358134_28
                        value_46 = value_45.cells[1].get()
                        value_47 = value_46.cells[0].get()
                        value_48 = value_47.cells[0].get()
                        value_49 = local_t2p_l72_8a8b358134_28
                        value_50 = value_49.cells[1].get()
                        value_51 = value_50.cells[0].get()
                        value_52 = value_51.cells[1].get()
                        value_53 = local_t2p_l72_8a8b358134_28
                        value_54 = value_53.cells[1].get()
                        value_55 = value_54.cells[0].get()
                        value_56 = value_55.cells[2].get()
                        value_57 = float(value_56)
                        value_58 = local_t2p_l72_8a8b358134_28
                        value_59 = value_58.cells[1].get()
                        value_60 = value_59.cells[0].get()
                        value_61 = value_60.cells[3].get()
                        value_62 = local_t2p_l72_8a8b358134_28
                        value_63 = value_62.cells[1].get()
                        value_64 = value_63.cells[0].get()
                        value_65 = value_64.cells[4].get()
                        value_66 = local_t2p_l72_8a8b358134_28
                        value_67 = value_66.cells[1].get()
                        value_68 = value_67.cells[0].get()
                        value_69 = value_68.cells[5].get()
                        value_70 = local_t2p_l72_8a8b358134_28
                        value_71 = value_70.cells[1].get()
                        value_72 = value_71.cells[0].get()
                        value_73 = value_72.cells[6].get()
                        value_74 = local_t2p_l72_8a8b358134_28
                        value_75 = value_74.cells[1].get()
                        value_76 = value_75.cells[0].get()
                        value_77 = value_76.cells[7].get()
                        value_78 = local_t2p_l74_dfd2936577_41
                        value_79 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(value_44, value_48, value_52, value_57, value_61, value_65, value_69, value_73, value_77, value_78)
                        local_t2p_l75_8904cfc5f1_79 = _roots.bind(_Cell(value_79))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_81 = _roots.keep(local_t2p_l75_8904cfc5f1_79)
                    value_82 = value_81
                _roots.operands[0].append(value_82)
                return value_82
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_6f7272924d(state, local_t2p_l76_7abea40ec6_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_6f7272924d"
    with state._heap.frame(state, (local_t2p_l76_7abea40ec6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l76_7abea40ec6_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l76_7abea40ec6_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l76_7abea40ec6_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                        value_15 = value_14
                        if math.isnan(value_15):
                            value_15 = 0
                        elif math.isinf(value_15):
                            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                        else:
                            value_15 = int(value_15)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = local_t2p_l76_7abea40ec6_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                        value_20 = value_19
                        if math.isnan(value_20):
                            value_20 = 0
                        elif math.isinf(value_20):
                            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                        else:
                            value_20 = int(value_20)
                        value_21 = int(value_20) & ((1 << 64) - 1)
                        value_22 = 32
                        value_22 &= 63
                        if value_22 >= 64:
                            value_23 = 0
                        else:
                            value_23 = value_21 << value_22
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = value_16 | value_24
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = _roots.keep(state._native.file_start("file_sync", '', b'', 0, '', value_26))
                        if not value_27:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l77_93acd82ba8_27 = value_27
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_29 = local_t2p_l77_93acd82ba8_27
                        value_30 = value_29 & 4294967295
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        value_32 = float(value_31)
                        value_33 = local_t2p_l77_93acd82ba8_27
                        value_34 = 32
                        value_34 &= 63
                        if value_34 >= 64:
                            value_35 = 0
                        else:
                            value_35 = value_33 >> value_34
                        value_36 = int(value_35) & ((1 << 64) - 1)
                        value_37 = float(value_36)
                        value_38 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_32, value_37)
                        local_t2p_l78_74f2c69a00_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l78_74f2c69a00_38)
                    value_41 = value_40
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_bd600a32dc(state, local_t2p_l79_e582939d8a_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_bd600a32dc"
    with state._heap.frame(state, (local_t2p_l79_e582939d8a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l79_e582939d8a_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l79_e582939d8a_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l79_e582939d8a_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                        value_15 = value_14
                        if math.isnan(value_15):
                            value_15 = 0
                        elif math.isinf(value_15):
                            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                        else:
                            value_15 = int(value_15)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = local_t2p_l79_e582939d8a_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                        value_20 = value_19
                        if math.isnan(value_20):
                            value_20 = 0
                        elif math.isinf(value_20):
                            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                        else:
                            value_20 = int(value_20)
                        value_21 = int(value_20) & ((1 << 64) - 1)
                        value_22 = 32
                        value_22 &= 63
                        if value_22 >= 64:
                            value_23 = 0
                        else:
                            value_23 = value_21 << value_22
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = value_16 | value_24
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = _roots.keep(state._native.file_start("file_close", '', b'', 0, '', value_26))
                        if not value_27:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l80_57d75c6e32_27 = value_27
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_29 = local_t2p_l80_57d75c6e32_27
                        value_30 = value_29 & 4294967295
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        value_32 = float(value_31)
                        value_33 = local_t2p_l80_57d75c6e32_27
                        value_34 = 32
                        value_34 &= 63
                        if value_34 >= 64:
                            value_35 = 0
                        else:
                            value_35 = value_33 >> value_34
                        value_36 = int(value_35) & ((1 << 64) - 1)
                        value_37 = float(value_36)
                        value_38 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_32, value_37)
                        local_t2p_l81_ac80d6242e_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l81_ac80d6242e_38)
                    value_41 = value_40
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_0f77c01a83(state, local_t2p_l82_620cd159b2_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_0f77c01a83"
    with state._heap.frame(state, (local_t2p_l82_620cd159b2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l82_620cd159b2_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l82_620cd159b2_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l82_620cd159b2_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                        value_15 = value_14
                        if math.isnan(value_15):
                            value_15 = 0
                        elif math.isinf(value_15):
                            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                        else:
                            value_15 = int(value_15)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = local_t2p_l82_620cd159b2_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                        value_20 = value_19
                        if math.isnan(value_20):
                            value_20 = 0
                        elif math.isinf(value_20):
                            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                        else:
                            value_20 = int(value_20)
                        value_21 = int(value_20) & ((1 << 64) - 1)
                        value_22 = 32
                        value_22 &= 63
                        if value_22 >= 64:
                            value_23 = 0
                        else:
                            value_23 = value_21 << value_22
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = value_16 | value_24
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = _roots.keep(state._native.file_start("file_inspect", '', b'', 0, '', value_26))
                        if not value_27:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l83_8862fa430a_27 = value_27
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_29 = local_t2p_l83_8862fa430a_27
                        value_30 = value_29 & 4294967295
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        value_32 = float(value_31)
                        value_33 = local_t2p_l83_8862fa430a_27
                        value_34 = 32
                        value_34 &= 63
                        if value_34 >= 64:
                            value_35 = 0
                        else:
                            value_35 = value_33 >> value_34
                        value_36 = int(value_35) & ((1 << 64) - 1)
                        value_37 = float(value_36)
                        value_38 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_32, value_37)
                        local_t2p_l84_b80febd6a6_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l84_b80febd6a6_38)
                    value_41 = value_40
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_5d4769e463(state, local_t2p_l85_d19e62c43f_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_5d4769e463"
    with state._heap.frame(state, (local_t2p_l85_d19e62c43f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l85_d19e62c43f_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l85_d19e62c43f_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l85_d19e62c43f_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                        value_15 = value_14
                        if math.isnan(value_15):
                            value_15 = 0
                        elif math.isinf(value_15):
                            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                        else:
                            value_15 = int(value_15)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = local_t2p_l85_d19e62c43f_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                        value_20 = value_19
                        if math.isnan(value_20):
                            value_20 = 0
                        elif math.isinf(value_20):
                            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                        else:
                            value_20 = int(value_20)
                        value_21 = int(value_20) & ((1 << 64) - 1)
                        value_22 = 32
                        value_22 &= 63
                        if value_22 >= 64:
                            value_23 = 0
                        else:
                            value_23 = value_21 << value_22
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = value_16 | value_24
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = _roots.keep(state._native.fs_take(value_26, False, 3))
                        if value_27 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_28 = _roots.keep(_Tuple([_Cell(value_27[0]), _Cell(_Tuple([_Cell(_Tuple([_Cell(value_27[1][0][0]), _Cell(value_27[1][0][1]), _Cell(value_27[1][0][2]), _Cell(value_27[1][0][3]), _Cell(value_27[1][0][4]), _Cell(value_27[1][0][5]), _Cell(value_27[1][0][6]), _Cell(value_27[1][0][7])])), _Cell(value_27[1][1])]))]))
                        local_t2p_l86_e42fdd540d_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_30 = local_t2p_l86_e42fdd540d_28
                        value_31 = value_30.cells[0].get()
                        value_32 = local_t2p_l86_e42fdd540d_28
                        value_33 = value_32.cells[1].get()
                        value_34 = value_33.cells[0].get()
                        value_35 = value_34.cells[0].get()
                        value_36 = local_t2p_l86_e42fdd540d_28
                        value_37 = value_36.cells[1].get()
                        value_38 = value_37.cells[0].get()
                        value_39 = value_38.cells[1].get()
                        value_40 = local_t2p_l86_e42fdd540d_28
                        value_41 = value_40.cells[1].get()
                        value_42 = value_41.cells[0].get()
                        value_43 = value_42.cells[2].get()
                        value_44 = float(value_43)
                        value_45 = local_t2p_l86_e42fdd540d_28
                        value_46 = value_45.cells[1].get()
                        value_47 = value_46.cells[0].get()
                        value_48 = value_47.cells[3].get()
                        value_49 = local_t2p_l86_e42fdd540d_28
                        value_50 = value_49.cells[1].get()
                        value_51 = value_50.cells[0].get()
                        value_52 = value_51.cells[4].get()
                        value_53 = local_t2p_l86_e42fdd540d_28
                        value_54 = value_53.cells[1].get()
                        value_55 = value_54.cells[0].get()
                        value_56 = value_55.cells[5].get()
                        value_57 = local_t2p_l86_e42fdd540d_28
                        value_58 = value_57.cells[1].get()
                        value_59 = value_58.cells[0].get()
                        value_60 = value_59.cells[6].get()
                        value_61 = local_t2p_l86_e42fdd540d_28
                        value_62 = value_61.cells[1].get()
                        value_63 = value_62.cells[0].get()
                        value_64 = value_63.cells[7].get()
                        value_65 = local_t2p_l86_e42fdd540d_28
                        value_66 = value_65.cells[1].get()
                        value_67 = value_66.cells[1].get()
                        value_68 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_7f9c90d52e(value_31, value_35, value_39, value_44, value_48, value_52, value_56, value_60, value_64, value_67)
                        local_t2p_l87_b8501ed3b0_68 = _roots.bind(_Cell(value_68))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = _roots.keep(local_t2p_l87_b8501ed3b0_68)
                    value_71 = value_70
                _roots.operands[0].append(value_71)
                return value_71
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_64c1025126(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_64c1025126"
    with state._heap.frame(state, (local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l90_7eadb0def4_2.get()
                value_5 = value_4 < 0.0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l90_7eadb0def4_2.get()
                    value_8 = value_7 > 511.0
                    value_6 = value_8
                value_9 = value_6
                if not value_6:
                    value_10 = local_t2p_l90_7eadb0def4_2.get()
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
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: invalid native filesystem request")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l89_8ab40717a2_1.get()
                value_14 = value_13 == "r"
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l88_53a4f681e3_0.get()
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = fn_t2p_rt_host_filesystem_ts_hostFilesystem_b28814317a(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l89_8ab40717a2_1.get()
                value_19 = value_18 == "w"
                if value_19:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l88_53a4f681e3_0.get()
                                value_21 = local_t2p_l90_7eadb0def4_2.get()
                                value_22 = value_21
                                if math.isnan(value_22):
                                    value_22 = 0
                                elif math.isinf(value_22):
                                    value_22 = ((1 << 32) - 1) if value_22 > 0 else 0
                                else:
                                    value_22 = int(value_22)
                                value_23 = int(value_22) & ((1 << 32) - 1)
                                value_24 = _roots.keep(state._native.file_start('file_open', value_20, b'', value_23, "CreateOrTruncate", 0))
                                if not value_24:
                                    raise PortableFault(1, "t2p: invalid native filesystem request")
                                local_t2p_l91_73f9084c56_24 = value_24
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_26 = local_t2p_l91_73f9084c56_24
                                value_27 = value_26 & 4294967295
                                value_28 = int(value_27) & ((1 << 64) - 1)
                                value_29 = float(value_28)
                                value_30 = local_t2p_l91_73f9084c56_24
                                value_31 = 32
                                value_31 &= 63
                                if value_31 >= 64:
                                    value_32 = 0
                                else:
                                    value_32 = value_30 >> value_31
                                value_33 = int(value_32) & ((1 << 64) - 1)
                                value_34 = float(value_33)
                                value_35 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_29, value_34)
                                local_t2p_l92_887e886a3b_35 = _roots.bind(_Cell(value_35))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_37 = _roots.keep(local_t2p_l92_887e886a3b_35)
                            value_38 = value_37
                        _roots.operands[0].append(value_38)
                        return value_38
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l89_8ab40717a2_1.get()
                value_40 = value_39 == "wx"
                value_41 = value_40
                if not value_40:
                    value_42 = local_t2p_l89_8ab40717a2_1.get()
                    value_43 = value_42 == "xw"
                    value_41 = value_43
                if value_41:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l88_53a4f681e3_0.get()
                                value_45 = local_t2p_l90_7eadb0def4_2.get()
                                value_46 = value_45
                                if math.isnan(value_46):
                                    value_46 = 0
                                elif math.isinf(value_46):
                                    value_46 = ((1 << 32) - 1) if value_46 > 0 else 0
                                else:
                                    value_46 = int(value_46)
                                value_47 = int(value_46) & ((1 << 32) - 1)
                                value_48 = _roots.keep(state._native.file_start('file_open', value_44, b'', value_47, "CreateNew", 0))
                                if not value_48:
                                    raise PortableFault(1, "t2p: invalid native filesystem request")
                                local_t2p_l93_bae8f70828_48 = value_48
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_50 = local_t2p_l93_bae8f70828_48
                                value_51 = value_50 & 4294967295
                                value_52 = int(value_51) & ((1 << 64) - 1)
                                value_53 = float(value_52)
                                value_54 = local_t2p_l93_bae8f70828_48
                                value_55 = 32
                                value_55 &= 63
                                if value_55 >= 64:
                                    value_56 = 0
                                else:
                                    value_56 = value_54 >> value_55
                                value_57 = int(value_56) & ((1 << 64) - 1)
                                value_58 = float(value_57)
                                value_59 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_53, value_58)
                                local_t2p_l94_457d2acd90_59 = _roots.bind(_Cell(value_59))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_61 = _roots.keep(local_t2p_l94_457d2acd90_59)
                            value_62 = value_61
                        _roots.operands[0].append(value_62)
                        return value_62
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l89_8ab40717a2_1.get()
                value_64 = value_63 == "a"
                if value_64:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_65 = local_t2p_l88_53a4f681e3_0.get()
                                value_66 = local_t2p_l90_7eadb0def4_2.get()
                                value_67 = value_66
                                if math.isnan(value_67):
                                    value_67 = 0
                                elif math.isinf(value_67):
                                    value_67 = ((1 << 32) - 1) if value_67 > 0 else 0
                                else:
                                    value_67 = int(value_67)
                                value_68 = int(value_67) & ((1 << 32) - 1)
                                value_69 = _roots.keep(state._native.file_start('file_open', value_65, b'', value_68, "CreateOrAppend", 0))
                                if not value_69:
                                    raise PortableFault(1, "t2p: invalid native filesystem request")
                                local_t2p_l95_83189293b8_69 = value_69
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_71 = local_t2p_l95_83189293b8_69
                                value_72 = value_71 & 4294967295
                                value_73 = int(value_72) & ((1 << 64) - 1)
                                value_74 = float(value_73)
                                value_75 = local_t2p_l95_83189293b8_69
                                value_76 = 32
                                value_76 &= 63
                                if value_76 >= 64:
                                    value_77 = 0
                                else:
                                    value_77 = value_75 >> value_76
                                value_78 = int(value_77) & ((1 << 64) - 1)
                                value_79 = float(value_78)
                                value_80 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_74, value_79)
                                local_t2p_l96_15cb31a92e_80 = _roots.bind(_Cell(value_80))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_82 = _roots.keep(local_t2p_l96_15cb31a92e_80)
                            value_83 = value_82
                        _roots.operands[0].append(value_83)
                        return value_83
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = local_t2p_l89_8ab40717a2_1.get()
                value_85 = value_84 == "r+"
                if value_85:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_86 = local_t2p_l88_53a4f681e3_0.get()
                                value_87 = local_t2p_l90_7eadb0def4_2.get()
                                value_88 = value_87
                                if math.isnan(value_88):
                                    value_88 = 0
                                elif math.isinf(value_88):
                                    value_88 = ((1 << 32) - 1) if value_88 > 0 else 0
                                else:
                                    value_88 = int(value_88)
                                value_89 = int(value_88) & ((1 << 32) - 1)
                                value_90 = _roots.keep(state._native.file_start('file_open', value_86, b'', value_89, "ExistingReadWrite", 0))
                                if not value_90:
                                    raise PortableFault(1, "t2p: invalid native filesystem request")
                                local_t2p_l97_710aa6b62f_90 = value_90
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_92 = local_t2p_l97_710aa6b62f_90
                                value_93 = value_92 & 4294967295
                                value_94 = int(value_93) & ((1 << 64) - 1)
                                value_95 = float(value_94)
                                value_96 = local_t2p_l97_710aa6b62f_90
                                value_97 = 32
                                value_97 &= 63
                                if value_97 >= 64:
                                    value_98 = 0
                                else:
                                    value_98 = value_96 >> value_97
                                value_99 = int(value_98) & ((1 << 64) - 1)
                                value_100 = float(value_99)
                                value_101 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_95, value_100)
                                local_t2p_l98_fb80d8a83a_101 = _roots.bind(_Cell(value_101))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_103 = _roots.keep(local_t2p_l98_fb80d8a83a_101)
                            value_104 = value_103
                        _roots.operands[0].append(value_104)
                        return value_104
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: invalid native filesystem request")
                return None
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_00e059c98f(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_00e059c98f"
    with state._heap.frame(state, (local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l99_92f082e013_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l100_b145b592de_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l100_b145b592de_1.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_host_filesystem_ts_hostFilesystem_7de37fed98(state, value_4, value_6, value_7, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_7de37fed98(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_7de37fed98"
    with state._heap.frame(state, (local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l101_11840e347f_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l101_11840e347f_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l103_c6600a5705_2.get()
                value_16 = value_15 < 0.0
                value_17 = value_16
                if not value_16:
                    value_18 = local_t2p_l104_7e36effbcb_3.get()
                    value_19 = value_18 < 0.0
                    value_17 = value_19
                value_20 = value_17
                if not value_17:
                    value_21 = local_t2p_l103_c6600a5705_2.get()
                    if 1.0 == 0.0:
                        value_22 = float('nan')
                    else:
                        try:
                            value_22 = math.fmod(value_21, 1.0)
                        except ValueError:
                            value_22 = float('nan')
                    value_23 = value_22 != 0.0
                    value_20 = value_23
                value_24 = value_20
                if not value_20:
                    value_25 = local_t2p_l104_7e36effbcb_3.get()
                    if 1.0 == 0.0:
                        value_26 = float('nan')
                    else:
                        try:
                            value_26 = math.fmod(value_25, 1.0)
                        except ValueError:
                            value_26 = float('nan')
                    value_27 = value_26 != 0.0
                    value_24 = value_27
                value_28 = value_24
                if not value_24:
                    value_29 = local_t2p_l103_c6600a5705_2.get()
                    value_30 = local_t2p_l102_cfdbf1cea5_1.get()
                    _stmt_stack[-1].append(value_30)
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = len(value_31.cells)
                    value_33 = int(value_32) & ((1 << 64) - 1)
                    value_34 = float(value_33)
                    value_35 = value_29 > value_34
                    value_28 = value_35
                value_36 = value_28
                if not value_28:
                    value_37 = local_t2p_l104_7e36effbcb_3.get()
                    value_38 = local_t2p_l102_cfdbf1cea5_1.get()
                    _stmt_stack[-1].append(value_38)
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = len(value_39.cells)
                    value_41 = int(value_40) & ((1 << 64) - 1)
                    value_42 = float(value_41)
                    value_43 = local_t2p_l103_c6600a5705_2.get()
                    value_44 = value_42 - value_43
                    value_45 = value_37 > value_44
                    value_36 = value_45
                if value_36:
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: invalid native filesystem request")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_46 = local_t2p_l102_cfdbf1cea5_1.get()
                        local_t2p_l105_94afa48e74_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l105_94afa48e74_46)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l101_11840e347f_0.get()
                        _stmt_stack[-1].append(value_48)
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                        value_51 = value_50
                        if math.isnan(value_51):
                            value_51 = 0
                        elif math.isinf(value_51):
                            value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                        else:
                            value_51 = int(value_51)
                        value_52 = int(value_51) & ((1 << 64) - 1)
                        value_53 = local_t2p_l101_11840e347f_0.get()
                        _stmt_stack[-1].append(value_53)
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                        value_56 = value_55
                        if math.isnan(value_56):
                            value_56 = 0
                        elif math.isinf(value_56):
                            value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                        else:
                            value_56 = int(value_56)
                        value_57 = int(value_56) & ((1 << 64) - 1)
                        value_58 = 32
                        value_58 &= 63
                        if value_58 >= 64:
                            value_59 = 0
                        else:
                            value_59 = value_57 << value_58
                        value_60 = int(value_59) & ((1 << 64) - 1)
                        value_61 = value_52 | value_60
                        value_62 = int(value_61) & ((1 << 64) - 1)
                        value_63 = local_t2p_l105_94afa48e74_46
                        if value_63 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_64 = value_63.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l103_c6600a5705_2.get()
                        value_66 = value_65
                        if math.isnan(value_66):
                            value_66 = 0
                        elif math.isinf(value_66):
                            value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                        else:
                            value_66 = int(value_66)
                        value_67 = int(value_66) & ((1 << 64) - 1)
                        value_68 = local_t2p_l104_7e36effbcb_3.get()
                        value_69 = value_68
                        if math.isnan(value_69):
                            value_69 = 0
                        elif math.isinf(value_69):
                            value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                        else:
                            value_69 = int(value_69)
                        value_70 = int(value_69) & ((1 << 64) - 1)
                        if value_67 < 0 or value_70 < 0 or value_67 > len(value_64.cells) or value_70 > len(value_64.cells) - value_67:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_71 = _roots.keep([])
                        for value_72 in range(value_67, value_67 + value_70):
                            value_73 = _roots.keep(value_64.cells[value_72].get())
                            if not (0 <= value_73 <= 255) or value_73 % 1 != 0:
                                raise PortableFault(1, "t2p: invalid native filesystem request")
                            value_71.append(_Cell(int(value_73)))
                        value_74 = _roots.keep(_Vector(value_71, len(value_71)))
                        value_75 = _roots.keep(bytes(cell.get() for cell in value_74.cells))
                        value_76 = _roots.keep(state._native.file_start('file_write_some', '', value_75, 0, '', value_62))
                        if not value_76:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l106_ce297db04e_76 = value_76
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_78 = local_t2p_l106_ce297db04e_76
                        value_79 = value_78 & 4294967295
                        value_80 = int(value_79) & ((1 << 64) - 1)
                        value_81 = float(value_80)
                        value_82 = local_t2p_l106_ce297db04e_76
                        value_83 = 32
                        value_83 &= 63
                        if value_83 >= 64:
                            value_84 = 0
                        else:
                            value_84 = value_82 >> value_83
                        value_85 = int(value_84) & ((1 << 64) - 1)
                        value_86 = float(value_85)
                        value_87 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_81, value_86)
                        local_t2p_l107_4e12ac27c8_87 = _roots.bind(_Cell(value_87))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = _roots.keep(local_t2p_l107_4e12ac27c8_87)
                    value_90 = value_89
                _roots.operands[0].append(value_90)
                return value_90
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_154c5f6afc(state, local_t2p_l108_d9cd7b3475_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_154c5f6afc"
    with state._heap.frame(state, (local_t2p_l108_d9cd7b3475_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l108_d9cd7b3475_0.get()
                        value_3 = _roots.keep(state._native.filesystem(value_2, b'', 0, 'RemoveTree', False))
                        value_4 = _roots.keep(_Tuple([_Cell(value_3[0]), _Cell(value_3[1]), _Cell(value_3[2]), _Cell(value_3[3]), _Cell(value_3[4]), _Cell(value_3[5]), _Cell(value_3[6]), _Cell(value_3[7])]))
                        local_t2p_l109_9cb708f1bd_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_4)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_6 = local_t2p_l109_9cb708f1bd_4
                        value_7 = value_6.cells[0].get()
                        value_8 = local_t2p_l109_9cb708f1bd_4
                        value_9 = value_8.cells[1].get()
                        value_10 = local_t2p_l109_9cb708f1bd_4
                        value_11 = value_10.cells[2].get()
                        value_12 = float(value_11)
                        value_13 = local_t2p_l109_9cb708f1bd_4
                        value_14 = value_13.cells[3].get()
                        value_15 = local_t2p_l109_9cb708f1bd_4
                        value_16 = value_15.cells[4].get()
                        value_17 = local_t2p_l109_9cb708f1bd_4
                        value_18 = value_17.cells[5].get()
                        value_19 = local_t2p_l109_9cb708f1bd_4
                        value_20 = value_19.cells[6].get()
                        value_21 = local_t2p_l109_9cb708f1bd_4
                        value_22 = value_21.cells[7].get()
                        value_23 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_7, value_9, value_12, value_14, value_16, value_18, value_20, value_22)
                        local_t2p_l110_ea352cdc7a_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l110_ea352cdc7a_23)
                    value_26 = value_25
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_13fe7fa469(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_13fe7fa469"
    with state._heap.frame(state, (local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l112_d2555c70f0_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l112_d2555c70f0_1.get()
                    value_7 = value_6 > 511.0
                    value_5 = value_7
                value_8 = value_5
                if not value_5:
                    value_9 = local_t2p_l112_d2555c70f0_1.get()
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
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: invalid native filesystem request")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l111_90fcc95819_0.get()
                        value_13 = local_t2p_l112_d2555c70f0_1.get()
                        value_14 = value_13
                        if math.isnan(value_14):
                            value_14 = 0
                        elif math.isinf(value_14):
                            value_14 = ((1 << 32) - 1) if value_14 > 0 else 0
                        else:
                            value_14 = int(value_14)
                        value_15 = int(value_14) & ((1 << 32) - 1)
                        try:
                            value_16 = _roots.keep(state._native.file_open(value_12, value_15, "CreateNew"))
                        except (MemoryError, RuntimeError):
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_17 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_16[0][0]), _Cell(value_16[0][1]), _Cell(value_16[0][2]), _Cell(value_16[0][3]), _Cell(value_16[0][4]), _Cell(value_16[0][5]), _Cell(value_16[0][6]), _Cell(value_16[0][7])])), _Cell(value_16[1])]))
                        local_t2p_l113_2af19f2002_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l113_2af19f2002_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_19 = local_t2p_l113_2af19f2002_17
                        value_20 = value_19.cells[0].get()
                        value_21 = value_20.cells[0].get()
                        value_22 = local_t2p_l113_2af19f2002_17
                        value_23 = value_22.cells[0].get()
                        value_24 = value_23.cells[1].get()
                        value_25 = local_t2p_l113_2af19f2002_17
                        value_26 = value_25.cells[0].get()
                        value_27 = value_26.cells[2].get()
                        value_28 = float(value_27)
                        value_29 = local_t2p_l113_2af19f2002_17
                        value_30 = value_29.cells[0].get()
                        value_31 = value_30.cells[3].get()
                        value_32 = local_t2p_l113_2af19f2002_17
                        value_33 = value_32.cells[0].get()
                        value_34 = value_33.cells[4].get()
                        value_35 = local_t2p_l113_2af19f2002_17
                        value_36 = value_35.cells[0].get()
                        value_37 = value_36.cells[5].get()
                        value_38 = local_t2p_l113_2af19f2002_17
                        value_39 = value_38.cells[0].get()
                        value_40 = value_39.cells[6].get()
                        value_41 = local_t2p_l113_2af19f2002_17
                        value_42 = value_41.cells[0].get()
                        value_43 = value_42.cells[7].get()
                        value_44 = local_t2p_l113_2af19f2002_17
                        value_45 = value_44.cells[1].get()
                        value_46 = value_45 & 4294967295
                        value_47 = int(value_46) & ((1 << 64) - 1)
                        value_48 = float(value_47)
                        value_49 = local_t2p_l113_2af19f2002_17
                        value_50 = value_49.cells[1].get()
                        value_51 = 32
                        value_51 &= 63
                        if value_51 >= 64:
                            value_52 = 0
                        else:
                            value_52 = value_50 >> value_51
                        value_53 = int(value_52) & ((1 << 64) - 1)
                        value_54 = float(value_53)
                        value_55 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(True, value_21, value_24, value_28, value_31, value_34, value_37, value_40, value_43, value_48, value_54)
                        local_t2p_l114_c1b047f1d0_55 = _roots.bind(_Cell(value_55))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l114_c1b047f1d0_55)
                    value_58 = value_57
                _roots.operands[0].append(value_58)
                return value_58
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, local_t2p_l115_7d3eede67d_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc"
    with state._heap.frame(state, (local_t2p_l115_7d3eede67d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l115_7d3eede67d_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l115_7d3eede67d_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l115_7d3eede67d_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                        value_15 = value_14
                        if math.isnan(value_15):
                            value_15 = 0
                        elif math.isinf(value_15):
                            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                        else:
                            value_15 = int(value_15)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = local_t2p_l115_7d3eede67d_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                        value_20 = value_19
                        if math.isnan(value_20):
                            value_20 = 0
                        elif math.isinf(value_20):
                            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                        else:
                            value_20 = int(value_20)
                        value_21 = int(value_20) & ((1 << 64) - 1)
                        value_22 = 32
                        value_22 &= 63
                        if value_22 >= 64:
                            value_23 = 0
                        else:
                            value_23 = value_21 << value_22
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = value_16 | value_24
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = _roots.keep(state._native.file_capture(value_26, True))
                        if value_27 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_28 = _roots.keep(state._native.file_close(value_27))
                        value_29 = _roots.keep(_Tuple([_Cell(value_28[0]), _Cell(value_28[1]), _Cell(value_28[2]), _Cell(value_28[3]), _Cell(value_28[4]), _Cell(value_28[5]), _Cell(value_28[6]), _Cell(value_28[7])]))
                        local_t2p_l116_1b5eaeac14_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_31 = local_t2p_l116_1b5eaeac14_29
                        value_32 = value_31.cells[0].get()
                        value_33 = local_t2p_l116_1b5eaeac14_29
                        value_34 = value_33.cells[1].get()
                        value_35 = local_t2p_l116_1b5eaeac14_29
                        value_36 = value_35.cells[2].get()
                        value_37 = float(value_36)
                        value_38 = local_t2p_l116_1b5eaeac14_29
                        value_39 = value_38.cells[3].get()
                        value_40 = local_t2p_l116_1b5eaeac14_29
                        value_41 = value_40.cells[4].get()
                        value_42 = local_t2p_l116_1b5eaeac14_29
                        value_43 = value_42.cells[5].get()
                        value_44 = local_t2p_l116_1b5eaeac14_29
                        value_45 = value_44.cells[6].get()
                        value_46 = local_t2p_l116_1b5eaeac14_29
                        value_47 = value_46.cells[7].get()
                        value_48 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_32, value_34, value_37, value_39, value_41, value_43, value_45, value_47)
                        local_t2p_l117_eddef7ff3e_48 = _roots.bind(_Cell(value_48))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = _roots.keep(local_t2p_l117_eddef7ff3e_48)
                    value_51 = value_50
                _roots.operands[0].append(value_51)
                return value_51
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_ae203837cb(state, local_t2p_l118_0f6ac37989_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_ae203837cb"
    with state._heap.frame(state, (local_t2p_l118_0f6ac37989_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l118_0f6ac37989_0.get()
                        value_3 = _roots.keep(state._native.filesystem(value_2, b'', 0, "InspectLink", False))
                        value_4 = _roots.keep(_Tuple([_Cell(value_3[0]), _Cell(value_3[1]), _Cell(value_3[2]), _Cell(value_3[3]), _Cell(value_3[4]), _Cell(value_3[5]), _Cell(value_3[6]), _Cell(value_3[7])]))
                        local_t2p_l119_ee62bc8e3f_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_4)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_6 = local_t2p_l119_ee62bc8e3f_4
                        value_7 = value_6.cells[0].get()
                        value_8 = local_t2p_l119_ee62bc8e3f_4
                        value_9 = value_8.cells[1].get()
                        value_10 = local_t2p_l119_ee62bc8e3f_4
                        value_11 = value_10.cells[2].get()
                        value_12 = float(value_11)
                        value_13 = local_t2p_l119_ee62bc8e3f_4
                        value_14 = value_13.cells[3].get()
                        value_15 = local_t2p_l119_ee62bc8e3f_4
                        value_16 = value_15.cells[4].get()
                        value_17 = local_t2p_l119_ee62bc8e3f_4
                        value_18 = value_17.cells[5].get()
                        value_19 = local_t2p_l119_ee62bc8e3f_4
                        value_20 = value_19.cells[6].get()
                        value_21 = local_t2p_l119_ee62bc8e3f_4
                        value_22 = value_21.cells[7].get()
                        value_23 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_7, value_9, value_12, value_14, value_16, value_18, value_20, value_22)
                        local_t2p_l120_83e9545801_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l120_83e9545801_23)
                    value_26 = value_25
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_4af1157aac(state, local_t2p_l121_e79894b9e9_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_4af1157aac"
    with state._heap.frame(state, (local_t2p_l121_e79894b9e9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l121_e79894b9e9_0.get()
                        value_3 = _roots.keep(state._native.filesystem(value_2, b'', 0, "Unlink", False))
                        value_4 = _roots.keep(_Tuple([_Cell(value_3[0]), _Cell(value_3[1]), _Cell(value_3[2]), _Cell(value_3[3]), _Cell(value_3[4]), _Cell(value_3[5]), _Cell(value_3[6]), _Cell(value_3[7])]))
                        local_t2p_l122_6062ad4e09_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_4)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_6 = local_t2p_l122_6062ad4e09_4
                        value_7 = value_6.cells[0].get()
                        value_8 = local_t2p_l122_6062ad4e09_4
                        value_9 = value_8.cells[1].get()
                        value_10 = local_t2p_l122_6062ad4e09_4
                        value_11 = value_10.cells[2].get()
                        value_12 = float(value_11)
                        value_13 = local_t2p_l122_6062ad4e09_4
                        value_14 = value_13.cells[3].get()
                        value_15 = local_t2p_l122_6062ad4e09_4
                        value_16 = value_15.cells[4].get()
                        value_17 = local_t2p_l122_6062ad4e09_4
                        value_18 = value_17.cells[5].get()
                        value_19 = local_t2p_l122_6062ad4e09_4
                        value_20 = value_19.cells[6].get()
                        value_21 = local_t2p_l122_6062ad4e09_4
                        value_22 = value_21.cells[7].get()
                        value_23 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_7, value_9, value_12, value_14, value_16, value_18, value_20, value_22)
                        local_t2p_l123_b768544202_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l123_b768544202_23)
                    value_26 = value_25
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_41241340de(state, local_t2p_l124_90f030d837_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_41241340de"
    with state._heap.frame(state, (local_t2p_l124_90f030d837_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l124_90f030d837_0.get()
                        value_3 = _roots.keep(state._native.filesystem(value_2, b'', 0, "RemoveDirectory", False))
                        value_4 = _roots.keep(_Tuple([_Cell(value_3[0]), _Cell(value_3[1]), _Cell(value_3[2]), _Cell(value_3[3]), _Cell(value_3[4]), _Cell(value_3[5]), _Cell(value_3[6]), _Cell(value_3[7])]))
                        local_t2p_l125_dfc203f750_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l125_dfc203f750_4)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_6 = local_t2p_l125_dfc203f750_4
                        value_7 = value_6.cells[0].get()
                        value_8 = local_t2p_l125_dfc203f750_4
                        value_9 = value_8.cells[1].get()
                        value_10 = local_t2p_l125_dfc203f750_4
                        value_11 = value_10.cells[2].get()
                        value_12 = float(value_11)
                        value_13 = local_t2p_l125_dfc203f750_4
                        value_14 = value_13.cells[3].get()
                        value_15 = local_t2p_l125_dfc203f750_4
                        value_16 = value_15.cells[4].get()
                        value_17 = local_t2p_l125_dfc203f750_4
                        value_18 = value_17.cells[5].get()
                        value_19 = local_t2p_l125_dfc203f750_4
                        value_20 = value_19.cells[6].get()
                        value_21 = local_t2p_l125_dfc203f750_4
                        value_22 = value_21.cells[7].get()
                        value_23 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_7, value_9, value_12, value_14, value_16, value_18, value_20, value_22)
                        local_t2p_l126_a538c967b7_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l126_a538c967b7_23)
                    value_26 = value_25
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765"
    with state._heap.frame(state, (local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l128_3a025aedb1_1.get()
                value_5 = value_4 < 0.0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l128_3a025aedb1_1.get()
                    value_8 = value_7 > 511.0
                    value_6 = value_8
                value_9 = value_6
                if not value_6:
                    value_10 = local_t2p_l128_3a025aedb1_1.get()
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
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: invalid native filesystem request")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l129_56603719a4_2.get()
                value_14 = value_13 == "a"
                if value_14:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l127_ca7e0756c7_0.get()
                                value_16 = local_t2p_l128_3a025aedb1_1.get()
                                value_17 = value_16
                                if math.isnan(value_17):
                                    value_17 = 0
                                elif math.isinf(value_17):
                                    value_17 = ((1 << 32) - 1) if value_17 > 0 else 0
                                else:
                                    value_17 = int(value_17)
                                value_18 = int(value_17) & ((1 << 32) - 1)
                                try:
                                    value_19 = _roots.keep(state._native.file_open(value_15, value_18, "CreateOrAppend"))
                                except (MemoryError, RuntimeError):
                                    raise PortableFault(1, "t2p: invalid native filesystem request")
                                value_20 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_19[0][0]), _Cell(value_19[0][1]), _Cell(value_19[0][2]), _Cell(value_19[0][3]), _Cell(value_19[0][4]), _Cell(value_19[0][5]), _Cell(value_19[0][6]), _Cell(value_19[0][7])])), _Cell(value_19[1])]))
                                local_t2p_l130_57da4bd172_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l130_57da4bd172_20)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_22 = local_t2p_l130_57da4bd172_20
                                value_23 = value_22.cells[0].get()
                                value_24 = value_23.cells[0].get()
                                value_25 = local_t2p_l130_57da4bd172_20
                                value_26 = value_25.cells[0].get()
                                value_27 = value_26.cells[1].get()
                                value_28 = local_t2p_l130_57da4bd172_20
                                value_29 = value_28.cells[0].get()
                                value_30 = value_29.cells[2].get()
                                value_31 = float(value_30)
                                value_32 = local_t2p_l130_57da4bd172_20
                                value_33 = value_32.cells[0].get()
                                value_34 = value_33.cells[3].get()
                                value_35 = local_t2p_l130_57da4bd172_20
                                value_36 = value_35.cells[0].get()
                                value_37 = value_36.cells[4].get()
                                value_38 = local_t2p_l130_57da4bd172_20
                                value_39 = value_38.cells[0].get()
                                value_40 = value_39.cells[5].get()
                                value_41 = local_t2p_l130_57da4bd172_20
                                value_42 = value_41.cells[0].get()
                                value_43 = value_42.cells[6].get()
                                value_44 = local_t2p_l130_57da4bd172_20
                                value_45 = value_44.cells[0].get()
                                value_46 = value_45.cells[7].get()
                                value_47 = local_t2p_l130_57da4bd172_20
                                value_48 = value_47.cells[1].get()
                                value_49 = value_48 & 4294967295
                                value_50 = int(value_49) & ((1 << 64) - 1)
                                value_51 = float(value_50)
                                value_52 = local_t2p_l130_57da4bd172_20
                                value_53 = value_52.cells[1].get()
                                value_54 = 32
                                value_54 &= 63
                                if value_54 >= 64:
                                    value_55 = 0
                                else:
                                    value_55 = value_53 >> value_54
                                value_56 = int(value_55) & ((1 << 64) - 1)
                                value_57 = float(value_56)
                                value_58 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(True, value_24, value_27, value_31, value_34, value_37, value_40, value_43, value_46, value_51, value_57)
                                local_t2p_l131_8161343142_58 = _roots.bind(_Cell(value_58))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_60 = _roots.keep(local_t2p_l131_8161343142_58)
                            value_61 = value_60
                        _roots.operands[0].append(value_61)
                        return value_61
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l129_56603719a4_2.get()
                value_63 = value_62 == "w"
                if value_63:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_64 = local_t2p_l127_ca7e0756c7_0.get()
                                value_65 = local_t2p_l128_3a025aedb1_1.get()
                                value_66 = value_65
                                if math.isnan(value_66):
                                    value_66 = 0
                                elif math.isinf(value_66):
                                    value_66 = ((1 << 32) - 1) if value_66 > 0 else 0
                                else:
                                    value_66 = int(value_66)
                                value_67 = int(value_66) & ((1 << 32) - 1)
                                try:
                                    value_68 = _roots.keep(state._native.file_open(value_64, value_67, "CreateOrTruncate"))
                                except (MemoryError, RuntimeError):
                                    raise PortableFault(1, "t2p: invalid native filesystem request")
                                value_69 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_68[0][0]), _Cell(value_68[0][1]), _Cell(value_68[0][2]), _Cell(value_68[0][3]), _Cell(value_68[0][4]), _Cell(value_68[0][5]), _Cell(value_68[0][6]), _Cell(value_68[0][7])])), _Cell(value_68[1])]))
                                local_t2p_l132_5f21fb8a24_69 = value_69
                                _roots.scopes[-1].append(local_t2p_l132_5f21fb8a24_69)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_71 = local_t2p_l132_5f21fb8a24_69
                                value_72 = value_71.cells[0].get()
                                value_73 = value_72.cells[0].get()
                                value_74 = local_t2p_l132_5f21fb8a24_69
                                value_75 = value_74.cells[0].get()
                                value_76 = value_75.cells[1].get()
                                value_77 = local_t2p_l132_5f21fb8a24_69
                                value_78 = value_77.cells[0].get()
                                value_79 = value_78.cells[2].get()
                                value_80 = float(value_79)
                                value_81 = local_t2p_l132_5f21fb8a24_69
                                value_82 = value_81.cells[0].get()
                                value_83 = value_82.cells[3].get()
                                value_84 = local_t2p_l132_5f21fb8a24_69
                                value_85 = value_84.cells[0].get()
                                value_86 = value_85.cells[4].get()
                                value_87 = local_t2p_l132_5f21fb8a24_69
                                value_88 = value_87.cells[0].get()
                                value_89 = value_88.cells[5].get()
                                value_90 = local_t2p_l132_5f21fb8a24_69
                                value_91 = value_90.cells[0].get()
                                value_92 = value_91.cells[6].get()
                                value_93 = local_t2p_l132_5f21fb8a24_69
                                value_94 = value_93.cells[0].get()
                                value_95 = value_94.cells[7].get()
                                value_96 = local_t2p_l132_5f21fb8a24_69
                                value_97 = value_96.cells[1].get()
                                value_98 = value_97 & 4294967295
                                value_99 = int(value_98) & ((1 << 64) - 1)
                                value_100 = float(value_99)
                                value_101 = local_t2p_l132_5f21fb8a24_69
                                value_102 = value_101.cells[1].get()
                                value_103 = 32
                                value_103 &= 63
                                if value_103 >= 64:
                                    value_104 = 0
                                else:
                                    value_104 = value_102 >> value_103
                                value_105 = int(value_104) & ((1 << 64) - 1)
                                value_106 = float(value_105)
                                value_107 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(True, value_73, value_76, value_80, value_83, value_86, value_89, value_92, value_95, value_100, value_106)
                                local_t2p_l133_93c8fd8dd5_107 = _roots.bind(_Cell(value_107))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_109 = _roots.keep(local_t2p_l133_93c8fd8dd5_107)
                            value_110 = value_109
                        _roots.operands[0].append(value_110)
                        return value_110
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_111 = local_t2p_l129_56603719a4_2.get()
                value_112 = value_111 == "wx"
                value_113 = value_112
                if not value_112:
                    value_114 = local_t2p_l129_56603719a4_2.get()
                    value_115 = value_114 == "xw"
                    value_113 = value_115
                if value_113:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_116 = local_t2p_l127_ca7e0756c7_0.get()
                                value_117 = local_t2p_l128_3a025aedb1_1.get()
                                value_118 = value_117
                                if math.isnan(value_118):
                                    value_118 = 0
                                elif math.isinf(value_118):
                                    value_118 = ((1 << 32) - 1) if value_118 > 0 else 0
                                else:
                                    value_118 = int(value_118)
                                value_119 = int(value_118) & ((1 << 32) - 1)
                                try:
                                    value_120 = _roots.keep(state._native.file_open(value_116, value_119, "CreateNew"))
                                except (MemoryError, RuntimeError):
                                    raise PortableFault(1, "t2p: invalid native filesystem request")
                                value_121 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_120[0][0]), _Cell(value_120[0][1]), _Cell(value_120[0][2]), _Cell(value_120[0][3]), _Cell(value_120[0][4]), _Cell(value_120[0][5]), _Cell(value_120[0][6]), _Cell(value_120[0][7])])), _Cell(value_120[1])]))
                                local_t2p_l134_a802cd0be7_121 = value_121
                                _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_121)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_123 = local_t2p_l134_a802cd0be7_121
                                value_124 = value_123.cells[0].get()
                                value_125 = value_124.cells[0].get()
                                value_126 = local_t2p_l134_a802cd0be7_121
                                value_127 = value_126.cells[0].get()
                                value_128 = value_127.cells[1].get()
                                value_129 = local_t2p_l134_a802cd0be7_121
                                value_130 = value_129.cells[0].get()
                                value_131 = value_130.cells[2].get()
                                value_132 = float(value_131)
                                value_133 = local_t2p_l134_a802cd0be7_121
                                value_134 = value_133.cells[0].get()
                                value_135 = value_134.cells[3].get()
                                value_136 = local_t2p_l134_a802cd0be7_121
                                value_137 = value_136.cells[0].get()
                                value_138 = value_137.cells[4].get()
                                value_139 = local_t2p_l134_a802cd0be7_121
                                value_140 = value_139.cells[0].get()
                                value_141 = value_140.cells[5].get()
                                value_142 = local_t2p_l134_a802cd0be7_121
                                value_143 = value_142.cells[0].get()
                                value_144 = value_143.cells[6].get()
                                value_145 = local_t2p_l134_a802cd0be7_121
                                value_146 = value_145.cells[0].get()
                                value_147 = value_146.cells[7].get()
                                value_148 = local_t2p_l134_a802cd0be7_121
                                value_149 = value_148.cells[1].get()
                                value_150 = value_149 & 4294967295
                                value_151 = int(value_150) & ((1 << 64) - 1)
                                value_152 = float(value_151)
                                value_153 = local_t2p_l134_a802cd0be7_121
                                value_154 = value_153.cells[1].get()
                                value_155 = 32
                                value_155 &= 63
                                if value_155 >= 64:
                                    value_156 = 0
                                else:
                                    value_156 = value_154 >> value_155
                                value_157 = int(value_156) & ((1 << 64) - 1)
                                value_158 = float(value_157)
                                value_159 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(True, value_125, value_128, value_132, value_135, value_138, value_141, value_144, value_147, value_152, value_158)
                                local_t2p_l135_096085a258_159 = _roots.bind(_Cell(value_159))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_161 = _roots.keep(local_t2p_l135_096085a258_159)
                            value_162 = value_161
                        _roots.operands[0].append(value_162)
                        return value_162
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_163 = local_t2p_l129_56603719a4_2.get()
                value_164 = value_163 == "r+"
                if value_164:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_165 = local_t2p_l127_ca7e0756c7_0.get()
                                value_166 = local_t2p_l128_3a025aedb1_1.get()
                                value_167 = value_166
                                if math.isnan(value_167):
                                    value_167 = 0
                                elif math.isinf(value_167):
                                    value_167 = ((1 << 32) - 1) if value_167 > 0 else 0
                                else:
                                    value_167 = int(value_167)
                                value_168 = int(value_167) & ((1 << 32) - 1)
                                try:
                                    value_169 = _roots.keep(state._native.file_open(value_165, value_168, "ExistingReadWrite"))
                                except (MemoryError, RuntimeError):
                                    raise PortableFault(1, "t2p: invalid native filesystem request")
                                value_170 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_169[0][0]), _Cell(value_169[0][1]), _Cell(value_169[0][2]), _Cell(value_169[0][3]), _Cell(value_169[0][4]), _Cell(value_169[0][5]), _Cell(value_169[0][6]), _Cell(value_169[0][7])])), _Cell(value_169[1])]))
                                local_t2p_l136_ae846fa7aa_170 = value_170
                                _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_170)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_172 = local_t2p_l136_ae846fa7aa_170
                                value_173 = value_172.cells[0].get()
                                value_174 = value_173.cells[0].get()
                                value_175 = local_t2p_l136_ae846fa7aa_170
                                value_176 = value_175.cells[0].get()
                                value_177 = value_176.cells[1].get()
                                value_178 = local_t2p_l136_ae846fa7aa_170
                                value_179 = value_178.cells[0].get()
                                value_180 = value_179.cells[2].get()
                                value_181 = float(value_180)
                                value_182 = local_t2p_l136_ae846fa7aa_170
                                value_183 = value_182.cells[0].get()
                                value_184 = value_183.cells[3].get()
                                value_185 = local_t2p_l136_ae846fa7aa_170
                                value_186 = value_185.cells[0].get()
                                value_187 = value_186.cells[4].get()
                                value_188 = local_t2p_l136_ae846fa7aa_170
                                value_189 = value_188.cells[0].get()
                                value_190 = value_189.cells[5].get()
                                value_191 = local_t2p_l136_ae846fa7aa_170
                                value_192 = value_191.cells[0].get()
                                value_193 = value_192.cells[6].get()
                                value_194 = local_t2p_l136_ae846fa7aa_170
                                value_195 = value_194.cells[0].get()
                                value_196 = value_195.cells[7].get()
                                value_197 = local_t2p_l136_ae846fa7aa_170
                                value_198 = value_197.cells[1].get()
                                value_199 = value_198 & 4294967295
                                value_200 = int(value_199) & ((1 << 64) - 1)
                                value_201 = float(value_200)
                                value_202 = local_t2p_l136_ae846fa7aa_170
                                value_203 = value_202.cells[1].get()
                                value_204 = 32
                                value_204 &= 63
                                if value_204 >= 64:
                                    value_205 = 0
                                else:
                                    value_205 = value_203 >> value_204
                                value_206 = int(value_205) & ((1 << 64) - 1)
                                value_207 = float(value_206)
                                value_208 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(True, value_174, value_177, value_181, value_184, value_187, value_190, value_193, value_196, value_201, value_207)
                                local_t2p_l137_81d478ef98_208 = _roots.bind(_Cell(value_208))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_210 = _roots.keep(local_t2p_l137_81d478ef98_208)
                            value_211 = value_210
                        _roots.operands[0].append(value_211)
                        return value_211
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_212 = local_t2p_l129_56603719a4_2.get()
                value_213 = value_212 == "r"
                if value_213:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_214 = local_t2p_l127_ca7e0756c7_0.get()
                                value_215 = local_t2p_l128_3a025aedb1_1.get()
                                value_216 = value_215
                                if math.isnan(value_216):
                                    value_216 = 0
                                elif math.isinf(value_216):
                                    value_216 = ((1 << 32) - 1) if value_216 > 0 else 0
                                else:
                                    value_216 = int(value_216)
                                value_217 = int(value_216) & ((1 << 32) - 1)
                                try:
                                    value_218 = _roots.keep(state._native.file_open(value_214, value_217, "ExistingReadOnly"))
                                except (MemoryError, RuntimeError):
                                    raise PortableFault(1, "t2p: invalid native filesystem request")
                                value_219 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_218[0][0]), _Cell(value_218[0][1]), _Cell(value_218[0][2]), _Cell(value_218[0][3]), _Cell(value_218[0][4]), _Cell(value_218[0][5]), _Cell(value_218[0][6]), _Cell(value_218[0][7])])), _Cell(value_218[1])]))
                                local_t2p_l138_ca7e7b6362_219 = value_219
                                _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_219)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_221 = local_t2p_l138_ca7e7b6362_219
                                value_222 = value_221.cells[0].get()
                                value_223 = value_222.cells[0].get()
                                value_224 = local_t2p_l138_ca7e7b6362_219
                                value_225 = value_224.cells[0].get()
                                value_226 = value_225.cells[1].get()
                                value_227 = local_t2p_l138_ca7e7b6362_219
                                value_228 = value_227.cells[0].get()
                                value_229 = value_228.cells[2].get()
                                value_230 = float(value_229)
                                value_231 = local_t2p_l138_ca7e7b6362_219
                                value_232 = value_231.cells[0].get()
                                value_233 = value_232.cells[3].get()
                                value_234 = local_t2p_l138_ca7e7b6362_219
                                value_235 = value_234.cells[0].get()
                                value_236 = value_235.cells[4].get()
                                value_237 = local_t2p_l138_ca7e7b6362_219
                                value_238 = value_237.cells[0].get()
                                value_239 = value_238.cells[5].get()
                                value_240 = local_t2p_l138_ca7e7b6362_219
                                value_241 = value_240.cells[0].get()
                                value_242 = value_241.cells[6].get()
                                value_243 = local_t2p_l138_ca7e7b6362_219
                                value_244 = value_243.cells[0].get()
                                value_245 = value_244.cells[7].get()
                                value_246 = local_t2p_l138_ca7e7b6362_219
                                value_247 = value_246.cells[1].get()
                                value_248 = value_247 & 4294967295
                                value_249 = int(value_248) & ((1 << 64) - 1)
                                value_250 = float(value_249)
                                value_251 = local_t2p_l138_ca7e7b6362_219
                                value_252 = value_251.cells[1].get()
                                value_253 = 32
                                value_253 &= 63
                                if value_253 >= 64:
                                    value_254 = 0
                                else:
                                    value_254 = value_252 >> value_253
                                value_255 = int(value_254) & ((1 << 64) - 1)
                                value_256 = float(value_255)
                                value_257 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(True, value_223, value_226, value_230, value_233, value_236, value_239, value_242, value_245, value_250, value_256)
                                local_t2p_l139_5521bc3a57_257 = _roots.bind(_Cell(value_257))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_259 = _roots.keep(local_t2p_l139_5521bc3a57_257)
                            value_260 = value_259
                        _roots.operands[0].append(value_260)
                        return value_260
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: invalid native filesystem request")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_261 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(False, "", "", 0.0, "", "", "", "", "", 0.0, 0.0)
                        local_t2p_l140_e536a2cffc_261 = _roots.bind(_Cell(value_261))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_263 = _roots.keep(local_t2p_l140_e536a2cffc_261)
                    value_264 = value_263
                _roots.operands[0].append(value_264)
                return value_264
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_398109413a(state, local_t2p_l141_870182163f_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_398109413a"
    with state._heap.frame(state, (local_t2p_l141_870182163f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l141_870182163f_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l141_870182163f_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l141_870182163f_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                        value_15 = value_14
                        if math.isnan(value_15):
                            value_15 = 0
                        elif math.isinf(value_15):
                            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                        else:
                            value_15 = int(value_15)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = local_t2p_l141_870182163f_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                        value_20 = value_19
                        if math.isnan(value_20):
                            value_20 = 0
                        elif math.isinf(value_20):
                            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                        else:
                            value_20 = int(value_20)
                        value_21 = int(value_20) & ((1 << 64) - 1)
                        value_22 = 32
                        value_22 &= 63
                        if value_22 >= 64:
                            value_23 = 0
                        else:
                            value_23 = value_21 << value_22
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = value_16 | value_24
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = _roots.keep(state._native.file_capture(value_26, False))
                        if value_27 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_28 = _roots.keep(state._native.file_sync(value_27))
                        value_29 = _roots.keep(_Tuple([_Cell(value_28[0]), _Cell(value_28[1]), _Cell(value_28[2]), _Cell(value_28[3]), _Cell(value_28[4]), _Cell(value_28[5]), _Cell(value_28[6]), _Cell(value_28[7])]))
                        local_t2p_l142_7614050236_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l142_7614050236_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_31 = local_t2p_l142_7614050236_29
                        value_32 = value_31.cells[0].get()
                        value_33 = local_t2p_l142_7614050236_29
                        value_34 = value_33.cells[1].get()
                        value_35 = local_t2p_l142_7614050236_29
                        value_36 = value_35.cells[2].get()
                        value_37 = float(value_36)
                        value_38 = local_t2p_l142_7614050236_29
                        value_39 = value_38.cells[3].get()
                        value_40 = local_t2p_l142_7614050236_29
                        value_41 = value_40.cells[4].get()
                        value_42 = local_t2p_l142_7614050236_29
                        value_43 = value_42.cells[5].get()
                        value_44 = local_t2p_l142_7614050236_29
                        value_45 = value_44.cells[6].get()
                        value_46 = local_t2p_l142_7614050236_29
                        value_47 = value_46.cells[7].get()
                        value_48 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_32, value_34, value_37, value_39, value_41, value_43, value_45, value_47)
                        local_t2p_l143_6d81c35155_48 = _roots.bind(_Cell(value_48))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = _roots.keep(local_t2p_l143_6d81c35155_48)
                    value_51 = value_50
                _roots.operands[0].append(value_51)
                return value_51
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_61929cc2ea(state, local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1, local_t2p_l146_e0c98ecf34_2, local_t2p_l147_f90dc91665_3):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_61929cc2ea"
    with state._heap.frame(state, (local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1, local_t2p_l146_e0c98ecf34_2, local_t2p_l147_f90dc91665_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l144_afba9a0f90_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l144_afba9a0f90_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l146_e0c98ecf34_2.get()
                value_16 = value_15 < 0.0
                value_17 = value_16
                if not value_16:
                    value_18 = local_t2p_l147_f90dc91665_3.get()
                    value_19 = value_18 < 0.0
                    value_17 = value_19
                value_20 = value_17
                if not value_17:
                    value_21 = local_t2p_l146_e0c98ecf34_2.get()
                    if 1.0 == 0.0:
                        value_22 = float('nan')
                    else:
                        try:
                            value_22 = math.fmod(value_21, 1.0)
                        except ValueError:
                            value_22 = float('nan')
                    value_23 = value_22 != 0.0
                    value_20 = value_23
                value_24 = value_20
                if not value_20:
                    value_25 = local_t2p_l147_f90dc91665_3.get()
                    if 1.0 == 0.0:
                        value_26 = float('nan')
                    else:
                        try:
                            value_26 = math.fmod(value_25, 1.0)
                        except ValueError:
                            value_26 = float('nan')
                    value_27 = value_26 != 0.0
                    value_24 = value_27
                value_28 = value_24
                if not value_24:
                    value_29 = local_t2p_l146_e0c98ecf34_2.get()
                    value_30 = local_t2p_l147_f90dc91665_3.get()
                    value_31 = value_29 + value_30
                    value_32 = local_t2p_l145_0cd52f4c23_1.get()
                    _stmt_stack[-1].append(value_32)
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = len(value_33.cells)
                    value_35 = int(value_34) & ((1 << 64) - 1)
                    value_36 = float(value_35)
                    value_37 = value_31 > value_36
                    value_28 = value_37
                if value_28:
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: invalid native filesystem request")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_38 = local_t2p_l145_0cd52f4c23_1.get()
                                local_t2p_l148_6d4368a803_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l148_6d4368a803_38)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = local_t2p_l144_afba9a0f90_0.get()
                            _stmt_stack[-1].append(value_40)
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                            value_43 = value_42
                            if math.isnan(value_43):
                                value_43 = 0
                            elif math.isinf(value_43):
                                value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                            else:
                                value_43 = int(value_43)
                            value_44 = int(value_43) & ((1 << 64) - 1)
                            value_45 = local_t2p_l144_afba9a0f90_0.get()
                            _stmt_stack[-1].append(value_45)
                            if value_45 is None:
                                raise PortableFault(1, None)
                            value_46 = value_45.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                            value_48 = value_47
                            if math.isnan(value_48):
                                value_48 = 0
                            elif math.isinf(value_48):
                                value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                            else:
                                value_48 = int(value_48)
                            value_49 = int(value_48) & ((1 << 64) - 1)
                            value_50 = 32
                            value_50 &= 63
                            if value_50 >= 64:
                                value_51 = 0
                            else:
                                value_51 = value_49 << value_50
                            value_52 = int(value_51) & ((1 << 64) - 1)
                            value_53 = value_44 | value_52
                            value_54 = int(value_53) & ((1 << 64) - 1)
                            value_55 = local_t2p_l148_6d4368a803_38
                            if value_55 is None:
                                raise PortableFault(1, "t2p: invalid native filesystem request")
                            value_56 = value_55.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l146_e0c98ecf34_2.get()
                            value_58 = value_57
                            if math.isnan(value_58):
                                value_58 = 0
                            elif math.isinf(value_58):
                                value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                            else:
                                value_58 = int(value_58)
                            value_59 = int(value_58) & ((1 << 64) - 1)
                            value_60 = local_t2p_l147_f90dc91665_3.get()
                            value_61 = value_60
                            if math.isnan(value_61):
                                value_61 = 0
                            elif math.isinf(value_61):
                                value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                            else:
                                value_61 = int(value_61)
                            value_62 = int(value_61) & ((1 << 64) - 1)
                            if value_59 < 0 or value_62 < 0 or value_59 > len(value_56.cells) or value_62 > len(value_56.cells) - value_59:
                                raise PortableFault(1, "t2p: invalid native filesystem request")
                            value_63 = _roots.keep([])
                            for value_64 in range(value_59, value_59 + value_62):
                                value_65 = _roots.keep(value_56.cells[value_64].get())
                                if not (0 <= value_65 <= 255) or value_65 % 1 != 0:
                                    raise PortableFault(1, "t2p: invalid native filesystem request")
                                value_63.append(_Cell(int(value_65)))
                            value_66 = _roots.keep(_Vector(value_63, len(value_63)))
                            value_67 = _roots.keep(bytes(cell.get() for cell in value_66.cells))
                            value_68 = _roots.keep(state._native.file_capture(value_54, False))
                            if value_68 is None:
                                raise PortableFault(1, "t2p: invalid native filesystem request")
                            value_69 = _roots.keep(state._native.file_write(value_68, value_67))
                            value_70 = _roots.keep(_Tuple([_Cell(value_69[0]), _Cell(value_69[1]), _Cell(value_69[2]), _Cell(value_69[3]), _Cell(value_69[4]), _Cell(value_69[5]), _Cell(value_69[6]), _Cell(value_69[7])]))
                            value_71 = value_70
                        local_t2p_l149_a3697c3e83_71 = value_71
                        _roots.scopes[-1].append(local_t2p_l149_a3697c3e83_71)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_73 = local_t2p_l149_a3697c3e83_71
                        value_74 = value_73.cells[0].get()
                        value_75 = local_t2p_l149_a3697c3e83_71
                        value_76 = value_75.cells[1].get()
                        value_77 = local_t2p_l149_a3697c3e83_71
                        value_78 = value_77.cells[2].get()
                        value_79 = float(value_78)
                        value_80 = local_t2p_l149_a3697c3e83_71
                        value_81 = value_80.cells[3].get()
                        value_82 = local_t2p_l149_a3697c3e83_71
                        value_83 = value_82.cells[4].get()
                        value_84 = local_t2p_l149_a3697c3e83_71
                        value_85 = value_84.cells[5].get()
                        value_86 = local_t2p_l149_a3697c3e83_71
                        value_87 = value_86.cells[6].get()
                        value_88 = local_t2p_l149_a3697c3e83_71
                        value_89 = value_88.cells[7].get()
                        value_90 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_74, value_76, value_79, value_81, value_83, value_85, value_87, value_89)
                        local_t2p_l150_e87f8ce08f_90 = _roots.bind(_Cell(value_90))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = _roots.keep(local_t2p_l150_e87f8ce08f_90)
                    value_93 = value_92
                _roots.operands[0].append(value_93)
                return value_93
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_c8f6008e8e(state, local_t2p_l151_9fc4f6207a_0, local_t2p_l152_3241db987f_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_c8f6008e8e"
    with state._heap.frame(state, (local_t2p_l151_9fc4f6207a_0, local_t2p_l152_3241db987f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l152_3241db987f_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l152_3241db987f_1.get()
                    value_7 = value_6 > 4294967295.0
                    value_5 = value_7
                value_8 = value_5
                if not value_5:
                    value_9 = local_t2p_l152_3241db987f_1.get()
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
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: invalid native filesystem request")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l151_9fc4f6207a_0.get()
                        value_13 = local_t2p_l152_3241db987f_1.get()
                        value_14 = value_13
                        if math.isnan(value_14):
                            value_14 = 0
                        elif math.isinf(value_14):
                            value_14 = ((1 << 32) - 1) if value_14 > 0 else 0
                        else:
                            value_14 = int(value_14)
                        value_15 = int(value_14) & ((1 << 32) - 1)
                        value_16 = _roots.keep(state._native.fs_start(value_12, b'', value_15, 'Mode', False))
                        if not value_16:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l153_32630c5be0_16 = value_16
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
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
                        local_t2p_l154_d6377fcd0c_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l154_d6377fcd0c_27)
                    value_30 = value_29
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_cf5c3e5219(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_cf5c3e5219"
    with state._heap.frame(state, (local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l156_cfe87aebb9_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l156_cfe87aebb9_1.get()
                    value_7 = value_6 > 511.0
                    value_5 = value_7
                value_8 = value_5
                if not value_5:
                    value_9 = local_t2p_l156_cfe87aebb9_1.get()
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
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: invalid native filesystem request")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l155_a896252f35_0.get()
                        value_13 = local_t2p_l156_cfe87aebb9_1.get()
                        value_14 = value_13
                        if math.isnan(value_14):
                            value_14 = 0
                        elif math.isinf(value_14):
                            value_14 = ((1 << 32) - 1) if value_14 > 0 else 0
                        else:
                            value_14 = int(value_14)
                        value_15 = int(value_14) & ((1 << 32) - 1)
                        value_16 = _roots.keep(state._native.fs_start(value_12, b'', value_15, '', True))
                        if not value_16:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l157_50fb04dc1b_16 = value_16
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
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
                        local_t2p_l158_d72a5b5a82_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l158_d72a5b5a82_27)
                    value_30 = value_29
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_8113a6d0bf(state, local_t2p_l159_6525af1b89_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_8113a6d0bf"
    with state._heap.frame(state, (local_t2p_l159_6525af1b89_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l159_6525af1b89_0.get()
                        value_3 = _roots.keep(state._native.fs_start(value_2, b'', 0, "InspectFollow", False))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l160_dba3228c45_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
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
                        local_t2p_l161_56399994a4_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l161_56399994a4_14)
                    value_17 = value_16
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_712a2562fd(state, local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_712a2562fd"
    with state._heap.frame(state, (local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l163_2b47db7f96_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l163_2b47db7f96_1.get()
                    value_7 = value_6 > 7.0
                    value_5 = value_7
                value_8 = value_5
                if not value_5:
                    value_9 = local_t2p_l163_2b47db7f96_1.get()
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
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: invalid native filesystem request")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l162_8080691cd2_0.get()
                        value_13 = local_t2p_l163_2b47db7f96_1.get()
                        value_14 = value_13
                        if math.isnan(value_14):
                            value_14 = 0
                        elif math.isinf(value_14):
                            value_14 = ((1 << 32) - 1) if value_14 > 0 else 0
                        else:
                            value_14 = int(value_14)
                        value_15 = int(value_14) & ((1 << 32) - 1)
                        value_16 = _roots.keep(state._native.filesystem(value_12, b'', value_15, 'Access', False))
                        value_17 = _roots.keep(_Tuple([_Cell(value_16[0]), _Cell(value_16[1]), _Cell(value_16[2]), _Cell(value_16[3]), _Cell(value_16[4]), _Cell(value_16[5]), _Cell(value_16[6]), _Cell(value_16[7])]))
                        local_t2p_l164_eedf7b2887_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l164_eedf7b2887_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_19 = local_t2p_l164_eedf7b2887_17
                        value_20 = value_19.cells[0].get()
                        value_21 = local_t2p_l164_eedf7b2887_17
                        value_22 = value_21.cells[1].get()
                        value_23 = local_t2p_l164_eedf7b2887_17
                        value_24 = value_23.cells[2].get()
                        value_25 = float(value_24)
                        value_26 = local_t2p_l164_eedf7b2887_17
                        value_27 = value_26.cells[3].get()
                        value_28 = local_t2p_l164_eedf7b2887_17
                        value_29 = value_28.cells[4].get()
                        value_30 = local_t2p_l164_eedf7b2887_17
                        value_31 = value_30.cells[5].get()
                        value_32 = local_t2p_l164_eedf7b2887_17
                        value_33 = value_32.cells[6].get()
                        value_34 = local_t2p_l164_eedf7b2887_17
                        value_35 = value_34.cells[7].get()
                        value_36 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_20, value_22, value_25, value_27, value_29, value_31, value_33, value_35)
                        local_t2p_l165_e9f40e69ab_36 = _roots.bind(_Cell(value_36))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l165_e9f40e69ab_36)
                    value_39 = value_38
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_64b6d449ae(state, local_t2p_l166_17780fbaaa_0, local_t2p_l167_539316a31d_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_64b6d449ae"
    with state._heap.frame(state, (local_t2p_l166_17780fbaaa_0, local_t2p_l167_539316a31d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l167_539316a31d_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l167_539316a31d_1.get()
                    value_7 = value_6 > 511.0
                    value_5 = value_7
                value_8 = value_5
                if not value_5:
                    value_9 = local_t2p_l167_539316a31d_1.get()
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
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: invalid native filesystem request")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l166_17780fbaaa_0.get()
                        value_13 = local_t2p_l167_539316a31d_1.get()
                        value_14 = value_13
                        if math.isnan(value_14):
                            value_14 = 0
                        elif math.isinf(value_14):
                            value_14 = ((1 << 32) - 1) if value_14 > 0 else 0
                        else:
                            value_14 = int(value_14)
                        value_15 = int(value_14) & ((1 << 32) - 1)
                        value_16 = _roots.keep(state._native.filesystem(value_12, b'', value_15, '', True))
                        value_17 = _roots.keep(_Tuple([_Cell(value_16[0]), _Cell(value_16[1]), _Cell(value_16[2]), _Cell(value_16[3]), _Cell(value_16[4]), _Cell(value_16[5]), _Cell(value_16[6]), _Cell(value_16[7])]))
                        local_t2p_l168_b0cb593167_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l168_b0cb593167_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_19 = local_t2p_l168_b0cb593167_17
                        value_20 = value_19.cells[0].get()
                        value_21 = local_t2p_l168_b0cb593167_17
                        value_22 = value_21.cells[1].get()
                        value_23 = local_t2p_l168_b0cb593167_17
                        value_24 = value_23.cells[2].get()
                        value_25 = float(value_24)
                        value_26 = local_t2p_l168_b0cb593167_17
                        value_27 = value_26.cells[3].get()
                        value_28 = local_t2p_l168_b0cb593167_17
                        value_29 = value_28.cells[4].get()
                        value_30 = local_t2p_l168_b0cb593167_17
                        value_31 = value_30.cells[5].get()
                        value_32 = local_t2p_l168_b0cb593167_17
                        value_33 = value_32.cells[6].get()
                        value_34 = local_t2p_l168_b0cb593167_17
                        value_35 = value_34.cells[7].get()
                        value_36 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_20, value_22, value_25, value_27, value_29, value_31, value_33, value_35)
                        local_t2p_l169_cfb1510321_36 = _roots.bind(_Cell(value_36))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l169_cfb1510321_36)
                    value_39 = value_38
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_9bac745cee(state, local_t2p_l170_ee05324780_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_9bac745cee"
    with state._heap.frame(state, (local_t2p_l170_ee05324780_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l170_ee05324780_0.get()
                        value_3 = _roots.keep(state._native.filesystem(value_2, b'', 0, "InspectFollow", False))
                        value_4 = _roots.keep(_Tuple([_Cell(value_3[0]), _Cell(value_3[1]), _Cell(value_3[2]), _Cell(value_3[3]), _Cell(value_3[4]), _Cell(value_3[5]), _Cell(value_3[6]), _Cell(value_3[7])]))
                        local_t2p_l171_a234491217_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l171_a234491217_4)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_6 = local_t2p_l171_a234491217_4
                        value_7 = value_6.cells[0].get()
                        value_8 = local_t2p_l171_a234491217_4
                        value_9 = value_8.cells[1].get()
                        value_10 = local_t2p_l171_a234491217_4
                        value_11 = value_10.cells[2].get()
                        value_12 = float(value_11)
                        value_13 = local_t2p_l171_a234491217_4
                        value_14 = value_13.cells[3].get()
                        value_15 = local_t2p_l171_a234491217_4
                        value_16 = value_15.cells[4].get()
                        value_17 = local_t2p_l171_a234491217_4
                        value_18 = value_17.cells[5].get()
                        value_19 = local_t2p_l171_a234491217_4
                        value_20 = value_19.cells[6].get()
                        value_21 = local_t2p_l171_a234491217_4
                        value_22 = value_21.cells[7].get()
                        value_23 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_7, value_9, value_12, value_14, value_16, value_18, value_20, value_22)
                        local_t2p_l172_329f1406cf_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l172_329f1406cf_23)
                    value_26 = value_25
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_f75aac13a1(state, local_t2p_l173_06567c6827_0, local_t2p_l174_40543aba3e_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_f75aac13a1"
    with state._heap.frame(state, (local_t2p_l173_06567c6827_0, local_t2p_l174_40543aba3e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l173_06567c6827_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l173_06567c6827_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l174_40543aba3e_1.get()
                value_14 = value_13 < 0.0
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l174_40543aba3e_1.get()
                    value_17 = value_16 > 1048576.0
                    value_15 = value_17
                value_18 = value_15
                if not value_15:
                    value_19 = local_t2p_l174_40543aba3e_1.get()
                    if 1.0 == 0.0:
                        value_20 = float('nan')
                    else:
                        try:
                            value_20 = math.fmod(value_19, 1.0)
                        except ValueError:
                            value_20 = float('nan')
                    value_21 = value_20 != 0.0
                    value_18 = value_21
                if value_18:
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: invalid native filesystem request")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l173_06567c6827_0.get()
                        _stmt_stack[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                        value_25 = value_24
                        if math.isnan(value_25):
                            value_25 = 0
                        elif math.isinf(value_25):
                            value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                        else:
                            value_25 = int(value_25)
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = local_t2p_l173_06567c6827_0.get()
                        _stmt_stack[-1].append(value_27)
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
                        value_30 = value_29
                        if math.isnan(value_30):
                            value_30 = 0
                        elif math.isinf(value_30):
                            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                        else:
                            value_30 = int(value_30)
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        value_32 = 32
                        value_32 &= 63
                        if value_32 >= 64:
                            value_33 = 0
                        else:
                            value_33 = value_31 << value_32
                        value_34 = int(value_33) & ((1 << 64) - 1)
                        value_35 = value_26 | value_34
                        value_36 = int(value_35) & ((1 << 64) - 1)
                        value_37 = local_t2p_l174_40543aba3e_1.get()
                        value_38 = value_37
                        if math.isnan(value_38):
                            value_38 = 0
                        elif math.isinf(value_38):
                            value_38 = ((1 << 32) - 1) if value_38 > 0 else 0
                        else:
                            value_38 = int(value_38)
                        value_39 = int(value_38) & ((1 << 32) - 1)
                        value_40 = _roots.keep(state._native.file_capture(value_36, False))
                        if value_40 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_41 = _roots.keep(state._native.file_read(value_40, value_39))
                        value_42 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_41[0][0]), _Cell(value_41[0][1]), _Cell(value_41[0][2]), _Cell(value_41[0][3]), _Cell(value_41[0][4]), _Cell(value_41[0][5]), _Cell(value_41[0][6]), _Cell(value_41[0][7])])), _Cell(_Vector([_Cell(item) for item in value_41[1]], len(value_41[1])))]))
                        local_t2p_l175_9a4619eb6b_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l175_9a4619eb6b_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_44 = local_t2p_l175_9a4619eb6b_42
                        value_45 = value_44.cells[1].get()
                        local_t2p_l176_e12fe5541c_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l176_e12fe5541c_45)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l176_e12fe5541c_45
                        value_48 = local_t2p_l176_e12fe5541c_45
                        value_49 = len(value_48.cells)
                        value_50 = int(value_49) & ((1 << 64) - 1)
                        if 0 < 0 or value_50 < 0 or 0 > len(value_47.cells) or value_50 > len(value_47.cells) - 0:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_51 = _roots.keep([])
                        for value_52 in range(0, 0 + value_50):
                            value_53 = _roots.keep(value_47.cells[value_52].get())
                            if not (0 <= value_53 <= 255) or value_53 % 1 != 0:
                                raise PortableFault(1, "t2p: invalid native filesystem request")
                            value_51.append(_Cell(float(value_53)))
                        value_54 = _roots.keep(_Vector(value_51, len(value_51)))
                        local_t2p_l177_6943ff4e80_54 = _roots.bind(_Cell(value_54))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_56 = local_t2p_l175_9a4619eb6b_42
                        value_57 = value_56.cells[0].get()
                        value_58 = value_57.cells[0].get()
                        value_59 = local_t2p_l175_9a4619eb6b_42
                        value_60 = value_59.cells[0].get()
                        value_61 = value_60.cells[1].get()
                        value_62 = local_t2p_l175_9a4619eb6b_42
                        value_63 = value_62.cells[0].get()
                        value_64 = value_63.cells[2].get()
                        value_65 = float(value_64)
                        value_66 = local_t2p_l175_9a4619eb6b_42
                        value_67 = value_66.cells[0].get()
                        value_68 = value_67.cells[3].get()
                        value_69 = local_t2p_l175_9a4619eb6b_42
                        value_70 = value_69.cells[0].get()
                        value_71 = value_70.cells[4].get()
                        value_72 = local_t2p_l175_9a4619eb6b_42
                        value_73 = value_72.cells[0].get()
                        value_74 = value_73.cells[5].get()
                        value_75 = local_t2p_l175_9a4619eb6b_42
                        value_76 = value_75.cells[0].get()
                        value_77 = value_76.cells[6].get()
                        value_78 = local_t2p_l175_9a4619eb6b_42
                        value_79 = value_78.cells[0].get()
                        value_80 = value_79.cells[7].get()
                        value_81 = local_t2p_l177_6943ff4e80_54
                        value_82 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(True, value_58, value_61, value_65, value_68, value_71, value_74, value_77, value_80, value_81)
                        local_t2p_l178_3fae759af4_82 = _roots.bind(_Cell(value_82))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = _roots.keep(local_t2p_l178_3fae759af4_82)
                    value_85 = value_84
                _roots.operands[0].append(value_85)
                return value_85
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_496f2016c4(state, local_t2p_l179_3f91bb9e57_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_496f2016c4"
    with state._heap.frame(state, (local_t2p_l179_3f91bb9e57_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l179_3f91bb9e57_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l179_3f91bb9e57_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l179_3f91bb9e57_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                        value_15 = value_14
                        if math.isnan(value_15):
                            value_15 = 0
                        elif math.isinf(value_15):
                            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                        else:
                            value_15 = int(value_15)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = local_t2p_l179_3f91bb9e57_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                        value_20 = value_19
                        if math.isnan(value_20):
                            value_20 = 0
                        elif math.isinf(value_20):
                            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                        else:
                            value_20 = int(value_20)
                        value_21 = int(value_20) & ((1 << 64) - 1)
                        value_22 = 32
                        value_22 &= 63
                        if value_22 >= 64:
                            value_23 = 0
                        else:
                            value_23 = value_21 << value_22
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = value_16 | value_24
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = _roots.keep(state._native.file_capture(value_26, False))
                        if value_27 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_28 = _roots.keep(state._native.file_inspect(value_27))
                        value_29 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_28[0][0]), _Cell(value_28[0][1]), _Cell(value_28[0][2]), _Cell(value_28[0][3]), _Cell(value_28[0][4]), _Cell(value_28[0][5]), _Cell(value_28[0][6]), _Cell(value_28[0][7])])), _Cell(value_28[1])]))
                        local_t2p_l180_1b5db7117d_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l180_1b5db7117d_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_31 = local_t2p_l180_1b5db7117d_29
                        value_32 = value_31.cells[0].get()
                        value_33 = value_32.cells[0].get()
                        value_34 = local_t2p_l180_1b5db7117d_29
                        value_35 = value_34.cells[0].get()
                        value_36 = value_35.cells[1].get()
                        value_37 = local_t2p_l180_1b5db7117d_29
                        value_38 = value_37.cells[0].get()
                        value_39 = value_38.cells[2].get()
                        value_40 = float(value_39)
                        value_41 = local_t2p_l180_1b5db7117d_29
                        value_42 = value_41.cells[0].get()
                        value_43 = value_42.cells[3].get()
                        value_44 = local_t2p_l180_1b5db7117d_29
                        value_45 = value_44.cells[0].get()
                        value_46 = value_45.cells[4].get()
                        value_47 = local_t2p_l180_1b5db7117d_29
                        value_48 = value_47.cells[0].get()
                        value_49 = value_48.cells[5].get()
                        value_50 = local_t2p_l180_1b5db7117d_29
                        value_51 = value_50.cells[0].get()
                        value_52 = value_51.cells[6].get()
                        value_53 = local_t2p_l180_1b5db7117d_29
                        value_54 = value_53.cells[0].get()
                        value_55 = value_54.cells[7].get()
                        value_56 = local_t2p_l180_1b5db7117d_29
                        value_57 = value_56.cells[1].get()
                        value_58 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_7f9c90d52e(True, value_33, value_36, value_40, value_43, value_46, value_49, value_52, value_55, value_57)
                        local_t2p_l181_d33c509333_58 = _roots.bind(_Cell(value_58))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = _roots.keep(local_t2p_l181_d33c509333_58)
                    value_61 = value_60
                _roots.operands[0].append(value_61)
                return value_61
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_17a4b5f659(state, local_t2p_l182_cadb927072_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_17a4b5f659"
    with state._heap.frame(state, (local_t2p_l182_cadb927072_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l182_cadb927072_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l182_cadb927072_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l182_cadb927072_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                        value_15 = value_14
                        if math.isnan(value_15):
                            value_15 = 0
                        elif math.isinf(value_15):
                            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                        else:
                            value_15 = int(value_15)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = local_t2p_l182_cadb927072_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                        value_20 = value_19
                        if math.isnan(value_20):
                            value_20 = 0
                        elif math.isinf(value_20):
                            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                        else:
                            value_20 = int(value_20)
                        value_21 = int(value_20) & ((1 << 64) - 1)
                        value_22 = 32
                        value_22 &= 63
                        if value_22 >= 64:
                            value_23 = 0
                        else:
                            value_23 = value_21 << value_22
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = value_16 | value_24
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = _roots.keep(state._native.file_start('file_control', '', b'', 0, 'Status', value_26))
                        if not value_27:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l183_c8ce4b4dfb_27 = value_27
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_29 = local_t2p_l183_c8ce4b4dfb_27
                        value_30 = value_29 & 4294967295
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        value_32 = float(value_31)
                        value_33 = local_t2p_l183_c8ce4b4dfb_27
                        value_34 = 32
                        value_34 &= 63
                        if value_34 >= 64:
                            value_35 = 0
                        else:
                            value_35 = value_33 >> value_34
                        value_36 = int(value_35) & ((1 << 64) - 1)
                        value_37 = float(value_36)
                        value_38 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_32, value_37)
                        local_t2p_l184_b59a86a168_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l184_b59a86a168_38)
                    value_41 = value_40
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_d01a7301a0(state, local_t2p_l185_cf50a3ed13_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_d01a7301a0"
    with state._heap.frame(state, (local_t2p_l185_cf50a3ed13_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l185_cf50a3ed13_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l185_cf50a3ed13_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l185_cf50a3ed13_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                        value_15 = value_14
                        if math.isnan(value_15):
                            value_15 = 0
                        elif math.isinf(value_15):
                            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                        else:
                            value_15 = int(value_15)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = local_t2p_l185_cf50a3ed13_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                        value_20 = value_19
                        if math.isnan(value_20):
                            value_20 = 0
                        elif math.isinf(value_20):
                            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                        else:
                            value_20 = int(value_20)
                        value_21 = int(value_20) & ((1 << 64) - 1)
                        value_22 = 32
                        value_22 &= 63
                        if value_22 >= 64:
                            value_23 = 0
                        else:
                            value_23 = value_21 << value_22
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = value_16 | value_24
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = _roots.keep(state._native.file_start('file_control', '', b'', 0, 'Lock', value_26))
                        if not value_27:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l186_9ff616a9ae_27 = value_27
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_29 = local_t2p_l186_9ff616a9ae_27
                        value_30 = value_29 & 4294967295
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        value_32 = float(value_31)
                        value_33 = local_t2p_l186_9ff616a9ae_27
                        value_34 = 32
                        value_34 &= 63
                        if value_34 >= 64:
                            value_35 = 0
                        else:
                            value_35 = value_33 >> value_34
                        value_36 = int(value_35) & ((1 << 64) - 1)
                        value_37 = float(value_36)
                        value_38 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_32, value_37)
                        local_t2p_l187_a8ac76b31e_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l187_a8ac76b31e_38)
                    value_41 = value_40
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_b17a1bb210(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_b17a1bb210"
    with state._heap.frame(state, (local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l188_42f5e9db0d_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l188_42f5e9db0d_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l189_8a5c294126_1.get()
                value_14 = value_13 < 0.0
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l189_8a5c294126_1.get()
                    value_17 = value_16 > 9007199254740991.0
                    value_15 = value_17
                value_18 = value_15
                if not value_15:
                    value_19 = local_t2p_l189_8a5c294126_1.get()
                    if 1.0 == 0.0:
                        value_20 = float('nan')
                    else:
                        try:
                            value_20 = math.fmod(value_19, 1.0)
                        except ValueError:
                            value_20 = float('nan')
                    value_21 = value_20 != 0.0
                    value_18 = value_21
                if value_18:
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: invalid native filesystem request")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l188_42f5e9db0d_0.get()
                        _stmt_stack[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                        value_25 = value_24
                        if math.isnan(value_25):
                            value_25 = 0
                        elif math.isinf(value_25):
                            value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                        else:
                            value_25 = int(value_25)
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = local_t2p_l188_42f5e9db0d_0.get()
                        _stmt_stack[-1].append(value_27)
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
                        value_30 = value_29
                        if math.isnan(value_30):
                            value_30 = 0
                        elif math.isinf(value_30):
                            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                        else:
                            value_30 = int(value_30)
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        value_32 = 32
                        value_32 &= 63
                        if value_32 >= 64:
                            value_33 = 0
                        else:
                            value_33 = value_31 << value_32
                        value_34 = int(value_33) & ((1 << 64) - 1)
                        value_35 = value_26 | value_34
                        value_36 = int(value_35) & ((1 << 64) - 1)
                        value_37 = local_t2p_l189_8a5c294126_1.get()
                        value_38 = value_37
                        if math.isnan(value_38):
                            value_38 = 0
                        elif math.isinf(value_38):
                            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                        else:
                            value_38 = int(value_38)
                        value_39 = int(value_38) & ((1 << 64) - 1)
                        value_40 = _roots.keep(state._native.file_start('file_control', '', b'', value_39, 'Truncate', value_36))
                        if not value_40:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l190_f685e4f0ec_40 = value_40
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_42 = local_t2p_l190_f685e4f0ec_40
                        value_43 = value_42 & 4294967295
                        value_44 = int(value_43) & ((1 << 64) - 1)
                        value_45 = float(value_44)
                        value_46 = local_t2p_l190_f685e4f0ec_40
                        value_47 = 32
                        value_47 &= 63
                        if value_47 >= 64:
                            value_48 = 0
                        else:
                            value_48 = value_46 >> value_47
                        value_49 = int(value_48) & ((1 << 64) - 1)
                        value_50 = float(value_49)
                        value_51 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_45, value_50)
                        local_t2p_l191_cb775d94fb_51 = _roots.bind(_Cell(value_51))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = _roots.keep(local_t2p_l191_cb775d94fb_51)
                    value_54 = value_53
                _roots.operands[0].append(value_54)
                return value_54
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_39ea0a973e(state, local_t2p_l192_b4c235048b_0, local_t2p_l193_447a231ebb_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_39ea0a973e"
    with state._heap.frame(state, (local_t2p_l192_b4c235048b_0, local_t2p_l193_447a231ebb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l193_447a231ebb_1.get()
                if value_3:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_4 = local_t2p_l192_b4c235048b_0.get()
                                value_5 = _roots.keep(state._native.identity(value_4, True))
                                value_6 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_5[0][0]), _Cell(value_5[0][1]), _Cell(value_5[0][2]), _Cell(value_5[0][3]), _Cell(value_5[0][4]), _Cell(value_5[0][5]), _Cell(value_5[0][6]), _Cell(value_5[0][7])])), _Cell(value_5[1]), _Cell(value_5[2]), _Cell(value_5[3]), _Cell(_Vector([_Cell(float(item)) for item in value_5[4]], len(value_5[4])))]))
                                local_t2p_l194_cfeac37c04_6 = value_6
                                _roots.scopes[-1].append(local_t2p_l194_cfeac37c04_6)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_8 = local_t2p_l194_cfeac37c04_6
                                value_9 = value_8.cells[4].get()
                                local_t2p_l195_c327a541d6_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_11 = local_t2p_l194_cfeac37c04_6
                                value_12 = value_11.cells[0].get()
                                value_13 = value_12.cells[0].get()
                                value_14 = local_t2p_l194_cfeac37c04_6
                                value_15 = value_14.cells[0].get()
                                value_16 = value_15.cells[1].get()
                                value_17 = local_t2p_l194_cfeac37c04_6
                                value_18 = value_17.cells[0].get()
                                value_19 = value_18.cells[2].get()
                                value_20 = float(value_19)
                                value_21 = local_t2p_l194_cfeac37c04_6
                                value_22 = value_21.cells[0].get()
                                value_23 = value_22.cells[3].get()
                                value_24 = local_t2p_l194_cfeac37c04_6
                                value_25 = value_24.cells[0].get()
                                value_26 = value_25.cells[4].get()
                                value_27 = local_t2p_l194_cfeac37c04_6
                                value_28 = value_27.cells[0].get()
                                value_29 = value_28.cells[5].get()
                                value_30 = local_t2p_l194_cfeac37c04_6
                                value_31 = value_30.cells[0].get()
                                value_32 = value_31.cells[6].get()
                                value_33 = local_t2p_l194_cfeac37c04_6
                                value_34 = value_33.cells[0].get()
                                value_35 = value_34.cells[7].get()
                                value_36 = local_t2p_l194_cfeac37c04_6
                                value_37 = value_36.cells[1].get()
                                value_38 = float(value_37)
                                value_39 = local_t2p_l194_cfeac37c04_6
                                value_40 = value_39.cells[2].get()
                                value_41 = value_40 & 4294967295
                                value_42 = int(value_41) & ((1 << 64) - 1)
                                value_43 = float(value_42)
                                value_44 = local_t2p_l194_cfeac37c04_6
                                value_45 = value_44.cells[2].get()
                                value_46 = 32
                                value_46 &= 63
                                if value_46 >= 64:
                                    value_47 = 0
                                else:
                                    value_47 = value_45 >> value_46
                                value_48 = int(value_47) & ((1 << 64) - 1)
                                value_49 = float(value_48)
                                value_50 = local_t2p_l194_cfeac37c04_6
                                value_51 = value_50.cells[3].get()
                                value_52 = value_51 & 4294967295
                                value_53 = int(value_52) & ((1 << 64) - 1)
                                value_54 = float(value_53)
                                value_55 = local_t2p_l194_cfeac37c04_6
                                value_56 = value_55.cells[3].get()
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
                                local_t2p_l196_c7afb23433_62 = _roots.bind(_Cell(value_62))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_64 = _roots.keep(local_t2p_l196_c7afb23433_62)
                            value_65 = value_64
                        _roots.operands[0].append(value_65)
                        return value_65
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l192_b4c235048b_0.get()
                        value_67 = _roots.keep(state._native.identity(value_66, False))
                        value_68 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_67[0][0]), _Cell(value_67[0][1]), _Cell(value_67[0][2]), _Cell(value_67[0][3]), _Cell(value_67[0][4]), _Cell(value_67[0][5]), _Cell(value_67[0][6]), _Cell(value_67[0][7])])), _Cell(value_67[1]), _Cell(value_67[2]), _Cell(value_67[3]), _Cell(_Vector([_Cell(float(item)) for item in value_67[4]], len(value_67[4])))]))
                        local_t2p_l197_205f8a75d2_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l197_205f8a75d2_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_70 = local_t2p_l197_205f8a75d2_68
                        value_71 = value_70.cells[4].get()
                        local_t2p_l198_da5bf2b888_71 = _roots.bind(_Cell(value_71))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_73 = local_t2p_l197_205f8a75d2_68
                        value_74 = value_73.cells[0].get()
                        value_75 = value_74.cells[0].get()
                        value_76 = local_t2p_l197_205f8a75d2_68
                        value_77 = value_76.cells[0].get()
                        value_78 = value_77.cells[1].get()
                        value_79 = local_t2p_l197_205f8a75d2_68
                        value_80 = value_79.cells[0].get()
                        value_81 = value_80.cells[2].get()
                        value_82 = float(value_81)
                        value_83 = local_t2p_l197_205f8a75d2_68
                        value_84 = value_83.cells[0].get()
                        value_85 = value_84.cells[3].get()
                        value_86 = local_t2p_l197_205f8a75d2_68
                        value_87 = value_86.cells[0].get()
                        value_88 = value_87.cells[4].get()
                        value_89 = local_t2p_l197_205f8a75d2_68
                        value_90 = value_89.cells[0].get()
                        value_91 = value_90.cells[5].get()
                        value_92 = local_t2p_l197_205f8a75d2_68
                        value_93 = value_92.cells[0].get()
                        value_94 = value_93.cells[6].get()
                        value_95 = local_t2p_l197_205f8a75d2_68
                        value_96 = value_95.cells[0].get()
                        value_97 = value_96.cells[7].get()
                        value_98 = local_t2p_l197_205f8a75d2_68
                        value_99 = value_98.cells[1].get()
                        value_100 = float(value_99)
                        value_101 = local_t2p_l197_205f8a75d2_68
                        value_102 = value_101.cells[2].get()
                        value_103 = value_102 & 4294967295
                        value_104 = int(value_103) & ((1 << 64) - 1)
                        value_105 = float(value_104)
                        value_106 = local_t2p_l197_205f8a75d2_68
                        value_107 = value_106.cells[2].get()
                        value_108 = 32
                        value_108 &= 63
                        if value_108 >= 64:
                            value_109 = 0
                        else:
                            value_109 = value_107 >> value_108
                        value_110 = int(value_109) & ((1 << 64) - 1)
                        value_111 = float(value_110)
                        value_112 = local_t2p_l197_205f8a75d2_68
                        value_113 = value_112.cells[3].get()
                        value_114 = value_113 & 4294967295
                        value_115 = int(value_114) & ((1 << 64) - 1)
                        value_116 = float(value_115)
                        value_117 = local_t2p_l197_205f8a75d2_68
                        value_118 = value_117.cells[3].get()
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
                        local_t2p_l199_7c77063e68_124 = _roots.bind(_Cell(value_124))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_126 = _roots.keep(local_t2p_l199_7c77063e68_124)
                    value_127 = value_126
                _roots.operands[0].append(value_127)
                return value_127
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_919020cc94(state, local_t2p_l200_41909c15b8_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_919020cc94"
    with state._heap.frame(state, (local_t2p_l200_41909c15b8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l200_41909c15b8_0.get()
                        value_3 = _roots.keep(state._native.readlink(value_2))
                        value_4 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_3[0][0]), _Cell(value_3[0][1]), _Cell(value_3[0][2]), _Cell(value_3[0][3]), _Cell(value_3[0][4]), _Cell(value_3[0][5]), _Cell(value_3[0][6]), _Cell(value_3[0][7])])), _Cell(_Vector([_Cell(item) for item in value_3[1]], len(value_3[1])))]))
                        local_t2p_l201_6cec617665_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l201_6cec617665_4)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_6 = local_t2p_l201_6cec617665_4
                        value_7 = value_6.cells[1].get()
                        local_t2p_l202_29620d5fd4_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l202_29620d5fd4_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l202_29620d5fd4_7
                        value_10 = local_t2p_l202_29620d5fd4_7
                        value_11 = len(value_10.cells)
                        value_12 = int(value_11) & ((1 << 64) - 1)
                        if 0 < 0 or value_12 < 0 or 0 > len(value_9.cells) or value_12 > len(value_9.cells) - 0:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_13 = _roots.keep([])
                        for value_14 in range(0, 0 + value_12):
                            value_15 = _roots.keep(value_9.cells[value_14].get())
                            if not (0 <= value_15 <= 255) or value_15 % 1 != 0:
                                raise PortableFault(1, "t2p: invalid native filesystem request")
                            value_13.append(_Cell(float(value_15)))
                        value_16 = _roots.keep(_Vector(value_13, len(value_13)))
                        local_t2p_l203_4e0e49947a_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_18 = local_t2p_l201_6cec617665_4
                        value_19 = value_18.cells[0].get()
                        value_20 = value_19.cells[0].get()
                        value_21 = local_t2p_l201_6cec617665_4
                        value_22 = value_21.cells[0].get()
                        value_23 = value_22.cells[1].get()
                        value_24 = local_t2p_l201_6cec617665_4
                        value_25 = value_24.cells[0].get()
                        value_26 = value_25.cells[2].get()
                        value_27 = float(value_26)
                        value_28 = local_t2p_l201_6cec617665_4
                        value_29 = value_28.cells[0].get()
                        value_30 = value_29.cells[3].get()
                        value_31 = local_t2p_l201_6cec617665_4
                        value_32 = value_31.cells[0].get()
                        value_33 = value_32.cells[4].get()
                        value_34 = local_t2p_l201_6cec617665_4
                        value_35 = value_34.cells[0].get()
                        value_36 = value_35.cells[5].get()
                        value_37 = local_t2p_l201_6cec617665_4
                        value_38 = value_37.cells[0].get()
                        value_39 = value_38.cells[6].get()
                        value_40 = local_t2p_l201_6cec617665_4
                        value_41 = value_40.cells[0].get()
                        value_42 = value_41.cells[7].get()
                        value_43 = local_t2p_l203_4e0e49947a_16
                        value_44 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(True, value_20, value_23, value_27, value_30, value_33, value_36, value_39, value_42, value_43)
                        local_t2p_l204_5d2babe075_44 = _roots.bind(_Cell(value_44))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = _roots.keep(local_t2p_l204_5d2babe075_44)
                    value_47 = value_46
                _roots.operands[0].append(value_47)
                return value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_cee233c00d(state, local_t2p_l205_1523613f66_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_cee233c00d"
    with state._heap.frame(state, (local_t2p_l205_1523613f66_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l205_1523613f66_0.get()
                        value_3 = _roots.keep(state._native.fs_list_start(value_2))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l206_5d7f623191_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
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
                        local_t2p_l207_f203ca8f52_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l207_f203ca8f52_14)
                    value_17 = value_16
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_497f68fb05(state, local_t2p_l208_22c452a454_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_497f68fb05"
    with state._heap.frame(state, (local_t2p_l208_22c452a454_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l208_22c452a454_0.get()
                        value_3 = _roots.keep(state._native.listdir(value_2))
                        value_4 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_3[0][0]), _Cell(value_3[0][1]), _Cell(value_3[0][2]), _Cell(value_3[0][3]), _Cell(value_3[0][4]), _Cell(value_3[0][5]), _Cell(value_3[0][6]), _Cell(value_3[0][7])])), _Cell(_Vector([_Cell(item) for item in value_3[1]], len(value_3[1])))]))
                        local_t2p_l209_724b6680cc_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l209_724b6680cc_4)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_6 = local_t2p_l209_724b6680cc_4
                        value_7 = value_6.cells[1].get()
                        local_t2p_l210_0f00f135c2_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l210_0f00f135c2_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l210_0f00f135c2_7
                        value_10 = local_t2p_l210_0f00f135c2_7
                        value_11 = len(value_10.cells)
                        value_12 = int(value_11) & ((1 << 64) - 1)
                        if 0 < 0 or value_12 < 0 or 0 > len(value_9.cells) or value_12 > len(value_9.cells) - 0:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_13 = _roots.keep([])
                        for value_14 in range(0, 0 + value_12):
                            value_15 = _roots.keep(value_9.cells[value_14].get())
                            if not (0 <= value_15 <= 255) or value_15 % 1 != 0:
                                raise PortableFault(1, "t2p: invalid native filesystem request")
                            value_13.append(_Cell(float(value_15)))
                        value_16 = _roots.keep(_Vector(value_13, len(value_13)))
                        local_t2p_l211_804722c2e7_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_18 = local_t2p_l209_724b6680cc_4
                        value_19 = value_18.cells[0].get()
                        value_20 = value_19.cells[0].get()
                        value_21 = local_t2p_l209_724b6680cc_4
                        value_22 = value_21.cells[0].get()
                        value_23 = value_22.cells[1].get()
                        value_24 = local_t2p_l209_724b6680cc_4
                        value_25 = value_24.cells[0].get()
                        value_26 = value_25.cells[2].get()
                        value_27 = float(value_26)
                        value_28 = local_t2p_l209_724b6680cc_4
                        value_29 = value_28.cells[0].get()
                        value_30 = value_29.cells[3].get()
                        value_31 = local_t2p_l209_724b6680cc_4
                        value_32 = value_31.cells[0].get()
                        value_33 = value_32.cells[4].get()
                        value_34 = local_t2p_l209_724b6680cc_4
                        value_35 = value_34.cells[0].get()
                        value_36 = value_35.cells[5].get()
                        value_37 = local_t2p_l209_724b6680cc_4
                        value_38 = value_37.cells[0].get()
                        value_39 = value_38.cells[6].get()
                        value_40 = local_t2p_l209_724b6680cc_4
                        value_41 = value_40.cells[0].get()
                        value_42 = value_41.cells[7].get()
                        value_43 = local_t2p_l211_804722c2e7_16
                        value_44 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(True, value_20, value_23, value_27, value_30, value_33, value_36, value_39, value_42, value_43)
                        local_t2p_l212_c44a312e45_44 = _roots.bind(_Cell(value_44))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = _roots.keep(local_t2p_l212_c44a312e45_44)
                    value_47 = value_46
                _roots.operands[0].append(value_47)
                return value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_1525d05487(state, local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_1525d05487"
    with state._heap.frame(state, (local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l214_0cab2ba1c0_1.get()
                if value_3:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_4 = local_t2p_l213_82c75efeee_0.get()
                                value_5 = _roots.keep(state._native.fs_identity_start(value_4, True))
                                if not value_5:
                                    raise PortableFault(1, "t2p: invalid native filesystem request")
                                local_t2p_l215_d22d0faa12_5 = value_5
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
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
                                local_t2p_l216_8c17a7d239_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l216_8c17a7d239_16)
                            value_19 = value_18
                        _roots.operands[0].append(value_19)
                        return value_19
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l213_82c75efeee_0.get()
                        value_21 = _roots.keep(state._native.fs_identity_start(value_20, False))
                        if not value_21:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l217_b4ca42f6f8_21 = value_21
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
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
                        local_t2p_l218_d0778f7314_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l218_d0778f7314_32)
                    value_35 = value_34
                _roots.operands[0].append(value_35)
                return value_35
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_42d89632ec(state, local_t2p_l219_02df5149c4_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_42d89632ec"
    with state._heap.frame(state, (local_t2p_l219_02df5149c4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l219_02df5149c4_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l219_02df5149c4_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l219_02df5149c4_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                        value_15 = value_14
                        if math.isnan(value_15):
                            value_15 = 0
                        elif math.isinf(value_15):
                            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                        else:
                            value_15 = int(value_15)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = local_t2p_l219_02df5149c4_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                        value_20 = value_19
                        if math.isnan(value_20):
                            value_20 = 0
                        elif math.isinf(value_20):
                            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                        else:
                            value_20 = int(value_20)
                        value_21 = int(value_20) & ((1 << 64) - 1)
                        value_22 = 32
                        value_22 &= 63
                        if value_22 >= 64:
                            value_23 = 0
                        else:
                            value_23 = value_21 << value_22
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = value_16 | value_24
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = _roots.keep(state._native.fs_take(value_26, False, 4))
                        if value_27 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_28 = _roots.keep(_Tuple([_Cell(value_27[0]), _Cell(_Tuple([_Cell(_Tuple([_Cell(value_27[1][0][0]), _Cell(value_27[1][0][1]), _Cell(value_27[1][0][2]), _Cell(value_27[1][0][3]), _Cell(value_27[1][0][4]), _Cell(value_27[1][0][5]), _Cell(value_27[1][0][6]), _Cell(value_27[1][0][7])])), _Cell(value_27[1][1]), _Cell(value_27[1][2]), _Cell(value_27[1][3]), _Cell(_Vector([_Cell(float(item)) for item in value_27[1][4]], len(value_27[1][4])))]))]))
                        local_t2p_l220_e44eb8cb0e_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l220_e44eb8cb0e_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_30 = local_t2p_l220_e44eb8cb0e_28
                        value_31 = value_30.cells[1].get()
                        value_32 = value_31.cells[4].get()
                        local_t2p_l221_d6c300ab65_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_34 = local_t2p_l220_e44eb8cb0e_28
                        value_35 = value_34.cells[0].get()
                        value_36 = local_t2p_l220_e44eb8cb0e_28
                        value_37 = value_36.cells[1].get()
                        value_38 = value_37.cells[0].get()
                        value_39 = value_38.cells[0].get()
                        value_40 = local_t2p_l220_e44eb8cb0e_28
                        value_41 = value_40.cells[1].get()
                        value_42 = value_41.cells[0].get()
                        value_43 = value_42.cells[1].get()
                        value_44 = local_t2p_l220_e44eb8cb0e_28
                        value_45 = value_44.cells[1].get()
                        value_46 = value_45.cells[0].get()
                        value_47 = value_46.cells[2].get()
                        value_48 = float(value_47)
                        value_49 = local_t2p_l220_e44eb8cb0e_28
                        value_50 = value_49.cells[1].get()
                        value_51 = value_50.cells[0].get()
                        value_52 = value_51.cells[3].get()
                        value_53 = local_t2p_l220_e44eb8cb0e_28
                        value_54 = value_53.cells[1].get()
                        value_55 = value_54.cells[0].get()
                        value_56 = value_55.cells[4].get()
                        value_57 = local_t2p_l220_e44eb8cb0e_28
                        value_58 = value_57.cells[1].get()
                        value_59 = value_58.cells[0].get()
                        value_60 = value_59.cells[5].get()
                        value_61 = local_t2p_l220_e44eb8cb0e_28
                        value_62 = value_61.cells[1].get()
                        value_63 = value_62.cells[0].get()
                        value_64 = value_63.cells[6].get()
                        value_65 = local_t2p_l220_e44eb8cb0e_28
                        value_66 = value_65.cells[1].get()
                        value_67 = value_66.cells[0].get()
                        value_68 = value_67.cells[7].get()
                        value_69 = local_t2p_l220_e44eb8cb0e_28
                        value_70 = value_69.cells[1].get()
                        value_71 = value_70.cells[1].get()
                        value_72 = float(value_71)
                        value_73 = local_t2p_l220_e44eb8cb0e_28
                        value_74 = value_73.cells[1].get()
                        value_75 = value_74.cells[2].get()
                        value_76 = value_75 & 4294967295
                        value_77 = int(value_76) & ((1 << 64) - 1)
                        value_78 = float(value_77)
                        value_79 = local_t2p_l220_e44eb8cb0e_28
                        value_80 = value_79.cells[1].get()
                        value_81 = value_80.cells[2].get()
                        value_82 = 32
                        value_82 &= 63
                        if value_82 >= 64:
                            value_83 = 0
                        else:
                            value_83 = value_81 >> value_82
                        value_84 = int(value_83) & ((1 << 64) - 1)
                        value_85 = float(value_84)
                        value_86 = local_t2p_l220_e44eb8cb0e_28
                        value_87 = value_86.cells[1].get()
                        value_88 = value_87.cells[3].get()
                        value_89 = value_88 & 4294967295
                        value_90 = int(value_89) & ((1 << 64) - 1)
                        value_91 = float(value_90)
                        value_92 = local_t2p_l220_e44eb8cb0e_28
                        value_93 = value_92.cells[1].get()
                        value_94 = value_93.cells[3].get()
                        value_95 = 32
                        value_95 &= 63
                        if value_95 >= 64:
                            value_96 = 0
                        else:
                            value_96 = value_94 >> value_95
                        value_97 = int(value_96) & ((1 << 64) - 1)
                        value_98 = float(value_97)
                        value_99 = local_t2p_l221_d6c300ab65_32
                        value_100 = Type_t2p_rt_host_filesystem_ts_HostPathIdenti_df21cb45c5(value_35, value_39, value_43, value_48, value_52, value_56, value_60, value_64, value_68, value_72, value_78, value_85, value_91, value_98, value_99)
                        local_t2p_l222_6f0d581dde_100 = _roots.bind(_Cell(value_100))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = _roots.keep(local_t2p_l222_6f0d581dde_100)
                    value_103 = value_102
                _roots.operands[0].append(value_103)
                return value_103
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_filesystem_ts_t2p_inert_stat_17be1a79c5(state) -> None:
    "Generated function: fn_t2p_rt_host_filesystem_ts_t2p_inert_stat_17be1a79c5"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
