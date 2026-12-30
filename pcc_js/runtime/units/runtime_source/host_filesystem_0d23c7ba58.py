# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663638366637333734356636363639366336353733373937333734363536643566373437335f733438366637333734343636393663363537333739373337343635366435323635373137353635373337343566333133303334"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663638366637333734356636363639366336353733373937333734363536643566373437335f7334383666373337343436363936633635373337393733373436353664353236353730366337393566333133383339"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663638366637333734356636363639366336353733373937333734363536643566373437335f733438366637333734343636393663363537333739373337343635366434663730363536653532363537303663373935663333333933363339"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663638366637333734356636363639366336353733373937333734363536643566373437335f733438366637333734343636393663363537333739373337343635366435323635363136343532363537303663373935663334333333303332"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663638366637333734356636363639366336353733373937333734363536643566373437335f733438366637333734343636393663363537333739373337343635366434393665373337303635363337343532363537303663373935663337333233343335"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663638366637333734356636363639366336353733373937333734363536643566373437335f73343836663733373435303631373436383439363436353665373436393734373935323635373036633739356633313335333833323334"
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_6118474bb2(state, local_t2p_l15959_47ad991664_0, local_t2p_l15960_dfd27b3c15_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_6118474bb2"
    with state._heap.frame(state, (local_t2p_l15959_47ad991664_0, local_t2p_l15960_dfd27b3c15_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l15959_47ad991664_0.get()
                        value_4 = local_t2p_l15960_dfd27b3c15_1.get()
                        value_5 = _roots.keep(state._native.filesystem(value_3, value_4.encode('utf-8'), 0, 'Rename', False))
                        value_6 = _roots.keep(_Tuple([_Cell(value_5[0]), _Cell(value_5[1]), _Cell(value_5[2]), _Cell(value_5[3]), _Cell(value_5[4]), _Cell(value_5[5]), _Cell(value_5[6]), _Cell(value_5[7])]))
                        local_t2p_l15961_c7ca44adff_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l15961_c7ca44adff_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l15961_c7ca44adff_6
                        value_9 = value_8.cells[0].get()
                        value_10 = local_t2p_l15961_c7ca44adff_6
                        value_11 = value_10.cells[1].get()
                        value_12 = local_t2p_l15961_c7ca44adff_6
                        value_13 = value_12.cells[2].get()
                        value_14 = float(value_13)
                        value_15 = local_t2p_l15961_c7ca44adff_6
                        value_16 = value_15.cells[3].get()
                        value_17 = local_t2p_l15961_c7ca44adff_6
                        value_18 = value_17.cells[4].get()
                        value_19 = local_t2p_l15961_c7ca44adff_6
                        value_20 = value_19.cells[5].get()
                        value_21 = local_t2p_l15961_c7ca44adff_6
                        value_22 = value_21.cells[6].get()
                        value_23 = local_t2p_l15961_c7ca44adff_6
                        value_24 = value_23.cells[7].get()
                        value_25 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_9, value_11, value_14, value_16, value_18, value_20, value_22, value_24)
                        local_t2p_l15962_6f07d82987_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l15962_6f07d82987_25)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_8da2f414e7(state, local_t2p_l15963_ee15110f06_0, local_t2p_l15964_d16a5be3d2_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_8da2f414e7"
    with state._heap.frame(state, (local_t2p_l15963_ee15110f06_0, local_t2p_l15964_d16a5be3d2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l15963_ee15110f06_0.get()
                        value_4 = local_t2p_l15964_d16a5be3d2_1.get()
                        value_5 = _roots.keep(state._native.filesystem(value_3, value_4.encode('utf-8'), 0, 'Symlink', False))
                        value_6 = _roots.keep(_Tuple([_Cell(value_5[0]), _Cell(value_5[1]), _Cell(value_5[2]), _Cell(value_5[3]), _Cell(value_5[4]), _Cell(value_5[5]), _Cell(value_5[6]), _Cell(value_5[7])]))
                        local_t2p_l15965_8ecfe52ee5_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l15965_8ecfe52ee5_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l15965_8ecfe52ee5_6
                        value_9 = value_8.cells[0].get()
                        value_10 = local_t2p_l15965_8ecfe52ee5_6
                        value_11 = value_10.cells[1].get()
                        value_12 = local_t2p_l15965_8ecfe52ee5_6
                        value_13 = value_12.cells[2].get()
                        value_14 = float(value_13)
                        value_15 = local_t2p_l15965_8ecfe52ee5_6
                        value_16 = value_15.cells[3].get()
                        value_17 = local_t2p_l15965_8ecfe52ee5_6
                        value_18 = value_17.cells[4].get()
                        value_19 = local_t2p_l15965_8ecfe52ee5_6
                        value_20 = value_19.cells[5].get()
                        value_21 = local_t2p_l15965_8ecfe52ee5_6
                        value_22 = value_21.cells[6].get()
                        value_23 = local_t2p_l15965_8ecfe52ee5_6
                        value_24 = value_23.cells[7].get()
                        value_25 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_9, value_11, value_14, value_16, value_18, value_20, value_22, value_24)
                        local_t2p_l15966_df3e7c07b6_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l15966_df3e7c07b6_25)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_e92c8c22b0(state, local_t2p_l15967_c34d12595b_0, local_t2p_l15968_1fe8a0fa15_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_e92c8c22b0"
    with state._heap.frame(state, (local_t2p_l15967_c34d12595b_0, local_t2p_l15968_1fe8a0fa15_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l15967_c34d12595b_0.get()
                        value_4 = local_t2p_l15968_1fe8a0fa15_1.get()
                        value_5 = _roots.keep(value_4.encode('utf-8'))
                        value_6 = _roots.keep(state._native.fs_start(value_3, value_5, 0, 'Rename', False))
                        if not value_6:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l15969_a22ef9adbf_6 = value_6
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l15969_a22ef9adbf_6
                        value_9 = value_8 & 4294967295
                        value_10 = int(value_9) & ((1 << 64) - 1)
                        value_11 = float(value_10)
                        value_12 = local_t2p_l15969_a22ef9adbf_6
                        value_13 = 32
                        value_13 &= 63
                        if value_13 >= 64:
                            value_14 = 0
                        else:
                            value_14 = value_12 >> value_13
                        value_15 = int(value_14) & ((1 << 64) - 1)
                        value_16 = float(value_15)
                        value_17 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_11, value_16)
                        local_t2p_l15970_d5b5665a66_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l15970_d5b5665a66_17)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_f1b71006ef(state, local_t2p_l15971_c39e567db8_0, local_t2p_l15972_74a45a9e92_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_f1b71006ef"
    with state._heap.frame(state, (local_t2p_l15971_c39e567db8_0, local_t2p_l15972_74a45a9e92_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l15971_c39e567db8_0.get()
                        value_4 = local_t2p_l15972_74a45a9e92_1.get()
                        value_5 = _roots.keep(value_4.encode('utf-8'))
                        value_6 = _roots.keep(state._native.fs_start(value_3, value_5, 0, 'Symlink', False))
                        if not value_6:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l15973_111968e5f6_6 = value_6
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l15973_111968e5f6_6
                        value_9 = value_8 & 4294967295
                        value_10 = int(value_9) & ((1 << 64) - 1)
                        value_11 = float(value_10)
                        value_12 = local_t2p_l15973_111968e5f6_6
                        value_13 = 32
                        value_13 &= 63
                        if value_13 >= 64:
                            value_14 = 0
                        else:
                            value_14 = value_12 >> value_13
                        value_15 = int(value_14) & ((1 << 64) - 1)
                        value_16 = float(value_15)
                        value_17 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_11, value_16)
                        local_t2p_l15974_87c74e2f22_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l15974_87c74e2f22_17)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_4c3fa81ef1(state, local_t2p_l15975_db2a3d5b7a_0, local_t2p_l15976_a7171d1763_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_4c3fa81ef1"
    with state._heap.frame(state, (local_t2p_l15975_db2a3d5b7a_0, local_t2p_l15976_a7171d1763_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l15975_db2a3d5b7a_0.get()
                        value_4 = local_t2p_l15976_a7171d1763_1.get()
                        value_5 = _roots.keep(value_4.encode('utf-8'))
                        value_6 = _roots.keep(state._native.fs_start(value_3, value_5, 0, 'Link', False))
                        if not value_6:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l15977_7b599c87b9_6 = value_6
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l15977_7b599c87b9_6
                        value_9 = value_8 & 4294967295
                        value_10 = int(value_9) & ((1 << 64) - 1)
                        value_11 = float(value_10)
                        value_12 = local_t2p_l15977_7b599c87b9_6
                        value_13 = 32
                        value_13 &= 63
                        if value_13 >= 64:
                            value_14 = 0
                        else:
                            value_14 = value_12 >> value_13
                        value_15 = int(value_14) & ((1 << 64) - 1)
                        value_16 = float(value_15)
                        value_17 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_11, value_16)
                        local_t2p_l15978_3dfb162aab_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l15978_3dfb162aab_17)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_31f787e69a(state, local_t2p_l15979_7a022c86fc_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_31f787e69a"
    with state._heap.frame(state, (local_t2p_l15979_7a022c86fc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l15979_7a022c86fc_0.get()
                        value_3 = _roots.keep(state._native.fs_start(value_2, b'', 0, "InspectLink", False))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l15980_a6a4780501_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_5 = local_t2p_l15980_a6a4780501_3
                        value_6 = value_5 & 4294967295
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = float(value_7)
                        value_9 = local_t2p_l15980_a6a4780501_3
                        value_10 = 32
                        value_10 &= 63
                        if value_10 >= 64:
                            value_11 = 0
                        else:
                            value_11 = value_9 >> value_10
                        value_12 = int(value_11) & ((1 << 64) - 1)
                        value_13 = float(value_12)
                        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
                        local_t2p_l15981_9828eecb36_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l15981_9828eecb36_14)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_0eeb99e270(state, local_t2p_l15982_755167da93_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_0eeb99e270"
    with state._heap.frame(state, (local_t2p_l15982_755167da93_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l15982_755167da93_0.get()
                        value_3 = _roots.keep(state._native.fs_start(value_2, b'', 0, "Unlink", False))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l15983_a79c2fa4c9_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_5 = local_t2p_l15983_a79c2fa4c9_3
                        value_6 = value_5 & 4294967295
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = float(value_7)
                        value_9 = local_t2p_l15983_a79c2fa4c9_3
                        value_10 = 32
                        value_10 &= 63
                        if value_10 >= 64:
                            value_11 = 0
                        else:
                            value_11 = value_9 >> value_10
                        value_12 = int(value_11) & ((1 << 64) - 1)
                        value_13 = float(value_12)
                        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
                        local_t2p_l15984_ac93449ebd_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l15984_ac93449ebd_14)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_cb79f56157(state, local_t2p_l15985_b2c3f40dd5_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_cb79f56157"
    with state._heap.frame(state, (local_t2p_l15985_b2c3f40dd5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l15985_b2c3f40dd5_0.get()
                        value_3 = _roots.keep(state._native.fs_start(value_2, b'', 0, "RemoveDirectory", False))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l15986_924f03557a_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_5 = local_t2p_l15986_924f03557a_3
                        value_6 = value_5 & 4294967295
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = float(value_7)
                        value_9 = local_t2p_l15986_924f03557a_3
                        value_10 = 32
                        value_10 &= 63
                        if value_10 >= 64:
                            value_11 = 0
                        else:
                            value_11 = value_9 >> value_10
                        value_12 = int(value_11) & ((1 << 64) - 1)
                        value_13 = float(value_12)
                        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
                        local_t2p_l15987_647d61b1b4_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l15987_647d61b1b4_14)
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

def fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c(state, local_t2p_l15988_d33d73a16a_0) -> None:
    "Generated function: fn_t2p_rt_host_filesystem_ts_word_2866____b94627f73c"
    with state._heap.frame(state, (local_t2p_l15988_d33d73a16a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l15988_d33d73a16a_0.get()
                value_3 = value_2 < 0.0
                value_4 = value_3
                if not value_3:
                    value_5 = local_t2p_l15988_d33d73a16a_0.get()
                    value_6 = value_5 > 4294967295.0
                    value_4 = value_6
                value_7 = value_4
                if not value_4:
                    value_8 = local_t2p_l15988_d33d73a16a_0.get()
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_3ae42bb936(state, local_t2p_l15989_a7a1faf3e8_0, local_t2p_l15990_0b35b5fc9d_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_3ae42bb936"
    with state._heap.frame(state, (local_t2p_l15989_a7a1faf3e8_0, local_t2p_l15990_0b35b5fc9d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l15990_0b35b5fc9d_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l15990_0b35b5fc9d_1.get()
                    value_7 = value_6 > 7.0
                    value_5 = value_7
                value_8 = value_5
                if not value_5:
                    value_9 = local_t2p_l15990_0b35b5fc9d_1.get()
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
                        value_12 = local_t2p_l15989_a7a1faf3e8_0.get()
                        value_13 = local_t2p_l15990_0b35b5fc9d_1.get()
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
                        local_t2p_l15991_78c92788e8_16 = value_16
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l15991_78c92788e8_16
                        value_19 = value_18 & 4294967295
                        value_20 = int(value_19) & ((1 << 64) - 1)
                        value_21 = float(value_20)
                        value_22 = local_t2p_l15991_78c92788e8_16
                        value_23 = 32
                        value_23 &= 63
                        if value_23 >= 64:
                            value_24 = 0
                        else:
                            value_24 = value_22 >> value_23
                        value_25 = int(value_24) & ((1 << 64) - 1)
                        value_26 = float(value_25)
                        value_27 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_21, value_26)
                        local_t2p_l15992_bceae4efed_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l15992_bceae4efed_27)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_2bb19c3ef0(state, local_t2p_l15993_eee09ccee1_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_2bb19c3ef0"
    with state._heap.frame(state, (local_t2p_l15993_eee09ccee1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l15993_eee09ccee1_0.get()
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
                value_7 = local_t2p_l15993_eee09ccee1_0.get()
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
                        value_12 = local_t2p_l15993_eee09ccee1_0.get()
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
                        value_17 = local_t2p_l15993_eee09ccee1_0.get()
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
                        local_t2p_l15994_0697162ed3_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l15994_0697162ed3_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = local_t2p_l15994_0697162ed3_28
                        value_31 = value_30.cells[0].get()
                        value_32 = local_t2p_l15994_0697162ed3_28
                        value_33 = value_32.cells[1].get()
                        value_34 = value_33.cells[0].get()
                        value_35 = local_t2p_l15994_0697162ed3_28
                        value_36 = value_35.cells[1].get()
                        value_37 = value_36.cells[1].get()
                        value_38 = local_t2p_l15994_0697162ed3_28
                        value_39 = value_38.cells[1].get()
                        value_40 = value_39.cells[2].get()
                        value_41 = float(value_40)
                        value_42 = local_t2p_l15994_0697162ed3_28
                        value_43 = value_42.cells[1].get()
                        value_44 = value_43.cells[3].get()
                        value_45 = local_t2p_l15994_0697162ed3_28
                        value_46 = value_45.cells[1].get()
                        value_47 = value_46.cells[4].get()
                        value_48 = local_t2p_l15994_0697162ed3_28
                        value_49 = value_48.cells[1].get()
                        value_50 = value_49.cells[5].get()
                        value_51 = local_t2p_l15994_0697162ed3_28
                        value_52 = value_51.cells[1].get()
                        value_53 = value_52.cells[6].get()
                        value_54 = local_t2p_l15994_0697162ed3_28
                        value_55 = value_54.cells[1].get()
                        value_56 = value_55.cells[7].get()
                        value_57 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(value_31, value_34, value_37, value_41, value_44, value_47, value_50, value_53, value_56)
                        local_t2p_l15995_b158920ec2_57 = _roots.bind(_Cell(value_57))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = _roots.keep(local_t2p_l15995_b158920ec2_57)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_14749b846c(state, local_t2p_l15996_5358bcdb32_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_14749b846c"
    with state._heap.frame(state, (local_t2p_l15996_5358bcdb32_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l15997_07ae3995e6_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l15997_07ae3995e6_2)
                    value_5 = value_4
                local_t2p_l15998_7c69a647b4_5 = value_5
                _roots.scopes[-1].append(local_t2p_l15998_7c69a647b4_5)
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l15999_6dd10ce585_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l15999_6dd10ce585_7)
                    value_10 = value_9
                local_t2p_l16000_e5436559b3_10 = value_10
                _roots.scopes[-1].append(local_t2p_l16000_e5436559b3_10)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l16001_e69f4946be_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l16001_e69f4946be_11
                            value_14 = local_t2p_l15996_5358bcdb32_0.get()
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
                                value_21 = local_t2p_l15996_5358bcdb32_0.get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l16001_e69f4946be_11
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
                                value_31 = local_t2p_l15996_5358bcdb32_0.get()
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l16001_e69f4946be_11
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
                                value_41 = local_t2p_l15998_7c69a647b4_5
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l15996_5358bcdb32_0.get()
                                _stmt_stack[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = local_t2p_l16001_e69f4946be_11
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
                                value_53 = local_t2p_l16000_e5436559b3_10
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l15996_5358bcdb32_0.get()
                                _stmt_stack[-1].append(value_55)
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l16001_e69f4946be_11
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
                                value_65 = local_t2p_l16001_e69f4946be_11
                                value_66 = value_65 + 1.0
                                local_t2p_l16001_e69f4946be_11 = value_66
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
                value_67 = local_t2p_l15996_5358bcdb32_0.get()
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
                                local_t2p_l16002_bdf323df01_73 = _roots.bind(_Cell(value_73))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_75 = _roots.keep(local_t2p_l16002_bdf323df01_73)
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
                        value_77 = local_t2p_l15998_7c69a647b4_5
                        local_t2p_l16003_a131e2789a_77 = value_77
                        _roots.scopes[-1].append(local_t2p_l16003_a131e2789a_77)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_79 = local_t2p_l16000_e5436559b3_10
                        local_t2p_l16004_fca24a2834_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l16004_fca24a2834_79)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_81 = local_t2p_l16003_a131e2789a_77
                        if value_81 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_82 = value_81.get()
                        value_83 = len(value_82.cells)
                        value_84 = int(value_83) & ((1 << 64) - 1)
                        local_t2p_l16005_81f54435fd_84 = value_84
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_86 = local_t2p_l16005_81f54435fd_84
                        value_87 = local_t2p_l16004_fca24a2834_79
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
                        local_t2p_l16006_fde24f921a_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l16006_fde24f921a_92)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l16007_da77b24665_93 = 0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_95 = local_t2p_l16007_da77b24665_93
                                value_96 = local_t2p_l16005_81f54435fd_84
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
                                    value_99 = local_t2p_l16006_fde24f921a_92
                                    value_100 = local_t2p_l16003_a131e2789a_77
                                    if value_100 is None:
                                        raise PortableFault(1, "t2p: invalid native filesystem request")
                                    value_101 = value_100.get()
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = local_t2p_l16007_da77b24665_93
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
                                    value_106 = local_t2p_l16004_fca24a2834_79
                                    if value_106 is None:
                                        raise PortableFault(1, "t2p: invalid native filesystem request")
                                    value_107 = value_106.get()
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = local_t2p_l16007_da77b24665_93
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
                                    value_119 = local_t2p_l16007_da77b24665_93
                                    value_120 = value_119 + 1
                                    value_121 = int(value_120) & ((1 << 64) - 1)
                                    local_t2p_l16007_da77b24665_93 = value_121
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
                        value_122 = local_t2p_l16006_fde24f921a_92
                        value_123 = _roots.keep([cell.get() for cell in value_122.cells])
                        value_124 = _roots.keep(state._native.fs_next(value_123, False))
                        if value_124 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l16008_59d3b5d824_124 = value_124
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_126 = local_t2p_l16008_59d3b5d824_124
                        value_127 = value_126 & 4294967295
                        value_128 = int(value_127) & ((1 << 64) - 1)
                        value_129 = float(value_128)
                        value_130 = local_t2p_l16008_59d3b5d824_124
                        value_131 = 32
                        value_131 &= 63
                        if value_131 >= 64:
                            value_132 = 0
                        else:
                            value_132 = value_130 >> value_131
                        value_133 = int(value_132) & ((1 << 64) - 1)
                        value_134 = float(value_133)
                        value_135 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_129, value_134)
                        local_t2p_l16009_cb4107a7d4_135 = _roots.bind(_Cell(value_135))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_137 = _roots.keep(local_t2p_l16009_cb4107a7d4_135)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_25b8c16db2(state, local_t2p_l16010_0ebe1fc053_0) -> None:
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_25b8c16db2"
    with state._heap.frame(state, (local_t2p_l16010_0ebe1fc053_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l16010_0ebe1fc053_0.get()
                value_3 = value_2 < 1.0
                value_4 = value_3
                if not value_3:
                    value_5 = local_t2p_l16010_0ebe1fc053_0.get()
                    value_6 = value_5 > 1024.0
                    value_4 = value_6
                value_7 = value_4
                if not value_4:
                    value_8 = local_t2p_l16010_0ebe1fc053_0.get()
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
                value_11 = local_t2p_l16010_0ebe1fc053_0.get()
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_b28814317a(state, local_t2p_l16011_6618d48b1f_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_b28814317a"
    with state._heap.frame(state, (local_t2p_l16011_6618d48b1f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l16011_6618d48b1f_0.get()
                        value_3 = _roots.keep(state._native.file_start('file_open', value_2, b'', 0, "ExistingReadOnly", 0))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l16012_065e0a7b2c_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_5 = local_t2p_l16012_065e0a7b2c_3
                        value_6 = value_5 & 4294967295
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = float(value_7)
                        value_9 = local_t2p_l16012_065e0a7b2c_3
                        value_10 = 32
                        value_10 &= 63
                        if value_10 >= 64:
                            value_11 = 0
                        else:
                            value_11 = value_9 >> value_10
                        value_12 = int(value_11) & ((1 << 64) - 1)
                        value_13 = float(value_12)
                        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
                        local_t2p_l16013_70effb9c3a_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l16013_70effb9c3a_14)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_f0a2a68c8c(state, local_t2p_l16014_41f226689d_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_f0a2a68c8c"
    with state._heap.frame(state, (local_t2p_l16014_41f226689d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l16014_41f226689d_0.get()
                        value_3 = _roots.keep(state._native.file_start('file_open', value_2, b'', 0, "ExistingDirectory", 0))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l16015_444cc7dde0_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_5 = local_t2p_l16015_444cc7dde0_3
                        value_6 = value_5 & 4294967295
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = float(value_7)
                        value_9 = local_t2p_l16015_444cc7dde0_3
                        value_10 = 32
                        value_10 &= 63
                        if value_10 >= 64:
                            value_11 = 0
                        else:
                            value_11 = value_9 >> value_10
                        value_12 = int(value_11) & ((1 << 64) - 1)
                        value_13 = float(value_12)
                        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
                        local_t2p_l16016_4c2aefe4d4_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l16016_4c2aefe4d4_14)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_ab3ff85b3c(state, local_t2p_l16017_2ea8f6bcbe_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_ab3ff85b3c"
    with state._heap.frame(state, (local_t2p_l16017_2ea8f6bcbe_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l16017_2ea8f6bcbe_0.get()
                        value_3 = _roots.keep(state._native.fs_realpath_start(value_2))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l16018_0cc9bddea9_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_5 = local_t2p_l16018_0cc9bddea9_3
                        value_6 = value_5 & 4294967295
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = float(value_7)
                        value_9 = local_t2p_l16018_0cc9bddea9_3
                        value_10 = 32
                        value_10 &= 63
                        if value_10 >= 64:
                            value_11 = 0
                        else:
                            value_11 = value_9 >> value_10
                        value_12 = int(value_11) & ((1 << 64) - 1)
                        value_13 = float(value_12)
                        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
                        local_t2p_l16019_637c2540c7_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l16019_637c2540c7_14)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_a83f1380bd(state, local_t2p_l16020_d484f20fa9_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_a83f1380bd"
    with state._heap.frame(state, (local_t2p_l16020_d484f20fa9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l16020_d484f20fa9_0.get()
                        value_3 = _roots.keep(state._native.fs_readlink_start(value_2))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l16021_e1f18550c8_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_5 = local_t2p_l16021_e1f18550c8_3
                        value_6 = value_5 & 4294967295
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = float(value_7)
                        value_9 = local_t2p_l16021_e1f18550c8_3
                        value_10 = 32
                        value_10 &= 63
                        if value_10 >= 64:
                            value_11 = 0
                        else:
                            value_11 = value_9 >> value_10
                        value_12 = int(value_11) & ((1 << 64) - 1)
                        value_13 = float(value_12)
                        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
                        local_t2p_l16022_2efa2f7e0c_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l16022_2efa2f7e0c_14)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_a16b047316(state, local_t2p_l16023_97642187a5_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_a16b047316"
    with state._heap.frame(state, (local_t2p_l16023_97642187a5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l16023_97642187a5_0.get()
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
                value_7 = local_t2p_l16023_97642187a5_0.get()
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
                        value_12 = local_t2p_l16023_97642187a5_0.get()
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
                        value_17 = local_t2p_l16023_97642187a5_0.get()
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
                        local_t2p_l16024_d8eab5d8ec_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l16024_d8eab5d8ec_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = local_t2p_l16024_d8eab5d8ec_28
                        value_31 = value_30.cells[0].get()
                        value_32 = local_t2p_l16024_d8eab5d8ec_28
                        value_33 = value_32.cells[1].get()
                        value_34 = value_33.cells[0].get()
                        value_35 = value_34.cells[0].get()
                        value_36 = local_t2p_l16024_d8eab5d8ec_28
                        value_37 = value_36.cells[1].get()
                        value_38 = value_37.cells[0].get()
                        value_39 = value_38.cells[1].get()
                        value_40 = local_t2p_l16024_d8eab5d8ec_28
                        value_41 = value_40.cells[1].get()
                        value_42 = value_41.cells[0].get()
                        value_43 = value_42.cells[2].get()
                        value_44 = float(value_43)
                        value_45 = local_t2p_l16024_d8eab5d8ec_28
                        value_46 = value_45.cells[1].get()
                        value_47 = value_46.cells[0].get()
                        value_48 = value_47.cells[3].get()
                        value_49 = local_t2p_l16024_d8eab5d8ec_28
                        value_50 = value_49.cells[1].get()
                        value_51 = value_50.cells[0].get()
                        value_52 = value_51.cells[4].get()
                        value_53 = local_t2p_l16024_d8eab5d8ec_28
                        value_54 = value_53.cells[1].get()
                        value_55 = value_54.cells[0].get()
                        value_56 = value_55.cells[5].get()
                        value_57 = local_t2p_l16024_d8eab5d8ec_28
                        value_58 = value_57.cells[1].get()
                        value_59 = value_58.cells[0].get()
                        value_60 = value_59.cells[6].get()
                        value_61 = local_t2p_l16024_d8eab5d8ec_28
                        value_62 = value_61.cells[1].get()
                        value_63 = value_62.cells[0].get()
                        value_64 = value_63.cells[7].get()
                        value_65 = local_t2p_l16024_d8eab5d8ec_28
                        value_66 = value_65.cells[1].get()
                        value_67 = value_66.cells[1].get()
                        value_68 = value_67 & 4294967295
                        value_69 = int(value_68) & ((1 << 64) - 1)
                        value_70 = float(value_69)
                        value_71 = local_t2p_l16024_d8eab5d8ec_28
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
                        local_t2p_l16025_b4cc534ada_78 = _roots.bind(_Cell(value_78))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_80 = _roots.keep(local_t2p_l16025_b4cc534ada_78)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_c71a33e92f(state, local_t2p_l16026_29004c32f4_0, local_t2p_l16027_b8da85232c_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_c71a33e92f"
    with state._heap.frame(state, (local_t2p_l16026_29004c32f4_0, local_t2p_l16027_b8da85232c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l16026_29004c32f4_0.get()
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
                value_8 = local_t2p_l16026_29004c32f4_0.get()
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
                value_13 = local_t2p_l16027_b8da85232c_1.get()
                value_14 = value_13 < 0.0
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l16027_b8da85232c_1.get()
                    value_17 = value_16 > 1048576.0
                    value_15 = value_17
                value_18 = value_15
                if not value_15:
                    value_19 = local_t2p_l16027_b8da85232c_1.get()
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
                        value_22 = local_t2p_l16026_29004c32f4_0.get()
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
                        value_27 = local_t2p_l16026_29004c32f4_0.get()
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
                        value_37 = local_t2p_l16027_b8da85232c_1.get()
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
                        local_t2p_l16028_a72e0b196b_40 = value_40
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_42 = local_t2p_l16028_a72e0b196b_40
                        value_43 = value_42 & 4294967295
                        value_44 = int(value_43) & ((1 << 64) - 1)
                        value_45 = float(value_44)
                        value_46 = local_t2p_l16028_a72e0b196b_40
                        value_47 = 32
                        value_47 &= 63
                        if value_47 >= 64:
                            value_48 = 0
                        else:
                            value_48 = value_46 >> value_47
                        value_49 = int(value_48) & ((1 << 64) - 1)
                        value_50 = float(value_49)
                        value_51 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_45, value_50)
                        local_t2p_l16029_c62295a504_51 = _roots.bind(_Cell(value_51))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = _roots.keep(local_t2p_l16029_c62295a504_51)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_2e9eefc695(state, local_t2p_l16030_bd8e4288e3_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_2e9eefc695"
    with state._heap.frame(state, (local_t2p_l16030_bd8e4288e3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l16030_bd8e4288e3_0.get()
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
                value_7 = local_t2p_l16030_bd8e4288e3_0.get()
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
                        value_12 = local_t2p_l16030_bd8e4288e3_0.get()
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
                        value_17 = local_t2p_l16030_bd8e4288e3_0.get()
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
                        local_t2p_l16031_59c606febb_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l16031_59c606febb_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = local_t2p_l16031_59c606febb_28
                        value_31 = value_30.cells[1].get()
                        value_32 = value_31.cells[1].get()
                        local_t2p_l16032_89d9684470_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l16032_89d9684470_32)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l16032_89d9684470_32
                        value_35 = local_t2p_l16032_89d9684470_32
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
                        local_t2p_l16033_99836a2d70_41 = _roots.bind(_Cell(value_41))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_43 = local_t2p_l16031_59c606febb_28
                        value_44 = value_43.cells[0].get()
                        value_45 = local_t2p_l16031_59c606febb_28
                        value_46 = value_45.cells[1].get()
                        value_47 = value_46.cells[0].get()
                        value_48 = value_47.cells[0].get()
                        value_49 = local_t2p_l16031_59c606febb_28
                        value_50 = value_49.cells[1].get()
                        value_51 = value_50.cells[0].get()
                        value_52 = value_51.cells[1].get()
                        value_53 = local_t2p_l16031_59c606febb_28
                        value_54 = value_53.cells[1].get()
                        value_55 = value_54.cells[0].get()
                        value_56 = value_55.cells[2].get()
                        value_57 = float(value_56)
                        value_58 = local_t2p_l16031_59c606febb_28
                        value_59 = value_58.cells[1].get()
                        value_60 = value_59.cells[0].get()
                        value_61 = value_60.cells[3].get()
                        value_62 = local_t2p_l16031_59c606febb_28
                        value_63 = value_62.cells[1].get()
                        value_64 = value_63.cells[0].get()
                        value_65 = value_64.cells[4].get()
                        value_66 = local_t2p_l16031_59c606febb_28
                        value_67 = value_66.cells[1].get()
                        value_68 = value_67.cells[0].get()
                        value_69 = value_68.cells[5].get()
                        value_70 = local_t2p_l16031_59c606febb_28
                        value_71 = value_70.cells[1].get()
                        value_72 = value_71.cells[0].get()
                        value_73 = value_72.cells[6].get()
                        value_74 = local_t2p_l16031_59c606febb_28
                        value_75 = value_74.cells[1].get()
                        value_76 = value_75.cells[0].get()
                        value_77 = value_76.cells[7].get()
                        value_78 = local_t2p_l16033_99836a2d70_41
                        value_79 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(value_44, value_48, value_52, value_57, value_61, value_65, value_69, value_73, value_77, value_78)
                        local_t2p_l16034_eae4613f21_79 = _roots.bind(_Cell(value_79))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_81 = _roots.keep(local_t2p_l16034_eae4613f21_79)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_6f7272924d(state, local_t2p_l16035_4fd9c084e4_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_6f7272924d"
    with state._heap.frame(state, (local_t2p_l16035_4fd9c084e4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l16035_4fd9c084e4_0.get()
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
                value_7 = local_t2p_l16035_4fd9c084e4_0.get()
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
                        value_12 = local_t2p_l16035_4fd9c084e4_0.get()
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
                        value_17 = local_t2p_l16035_4fd9c084e4_0.get()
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
                        local_t2p_l16036_4efb2b3828_27 = value_27
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l16036_4efb2b3828_27
                        value_30 = value_29 & 4294967295
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        value_32 = float(value_31)
                        value_33 = local_t2p_l16036_4efb2b3828_27
                        value_34 = 32
                        value_34 &= 63
                        if value_34 >= 64:
                            value_35 = 0
                        else:
                            value_35 = value_33 >> value_34
                        value_36 = int(value_35) & ((1 << 64) - 1)
                        value_37 = float(value_36)
                        value_38 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_32, value_37)
                        local_t2p_l16037_67dc513aa4_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l16037_67dc513aa4_38)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_bd600a32dc(state, local_t2p_l16038_e0d0d15ee5_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_bd600a32dc"
    with state._heap.frame(state, (local_t2p_l16038_e0d0d15ee5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l16038_e0d0d15ee5_0.get()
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
                value_7 = local_t2p_l16038_e0d0d15ee5_0.get()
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
                        value_12 = local_t2p_l16038_e0d0d15ee5_0.get()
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
                        value_17 = local_t2p_l16038_e0d0d15ee5_0.get()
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
                        local_t2p_l16039_afc6879f70_27 = value_27
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l16039_afc6879f70_27
                        value_30 = value_29 & 4294967295
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        value_32 = float(value_31)
                        value_33 = local_t2p_l16039_afc6879f70_27
                        value_34 = 32
                        value_34 &= 63
                        if value_34 >= 64:
                            value_35 = 0
                        else:
                            value_35 = value_33 >> value_34
                        value_36 = int(value_35) & ((1 << 64) - 1)
                        value_37 = float(value_36)
                        value_38 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_32, value_37)
                        local_t2p_l16040_2139e0a83d_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l16040_2139e0a83d_38)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_0f77c01a83(state, local_t2p_l16041_1a2af8fd66_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_0f77c01a83"
    with state._heap.frame(state, (local_t2p_l16041_1a2af8fd66_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l16041_1a2af8fd66_0.get()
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
                value_7 = local_t2p_l16041_1a2af8fd66_0.get()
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
                        value_12 = local_t2p_l16041_1a2af8fd66_0.get()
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
                        value_17 = local_t2p_l16041_1a2af8fd66_0.get()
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
                        local_t2p_l16042_0f3e7b924d_27 = value_27
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l16042_0f3e7b924d_27
                        value_30 = value_29 & 4294967295
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        value_32 = float(value_31)
                        value_33 = local_t2p_l16042_0f3e7b924d_27
                        value_34 = 32
                        value_34 &= 63
                        if value_34 >= 64:
                            value_35 = 0
                        else:
                            value_35 = value_33 >> value_34
                        value_36 = int(value_35) & ((1 << 64) - 1)
                        value_37 = float(value_36)
                        value_38 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_32, value_37)
                        local_t2p_l16043_915c38fe71_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l16043_915c38fe71_38)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_5d4769e463(state, local_t2p_l16044_ce8396fb02_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_5d4769e463"
    with state._heap.frame(state, (local_t2p_l16044_ce8396fb02_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l16044_ce8396fb02_0.get()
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
                value_7 = local_t2p_l16044_ce8396fb02_0.get()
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
                        value_12 = local_t2p_l16044_ce8396fb02_0.get()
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
                        value_17 = local_t2p_l16044_ce8396fb02_0.get()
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
                        local_t2p_l16045_8e49c0f666_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l16045_8e49c0f666_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = local_t2p_l16045_8e49c0f666_28
                        value_31 = value_30.cells[0].get()
                        value_32 = local_t2p_l16045_8e49c0f666_28
                        value_33 = value_32.cells[1].get()
                        value_34 = value_33.cells[0].get()
                        value_35 = value_34.cells[0].get()
                        value_36 = local_t2p_l16045_8e49c0f666_28
                        value_37 = value_36.cells[1].get()
                        value_38 = value_37.cells[0].get()
                        value_39 = value_38.cells[1].get()
                        value_40 = local_t2p_l16045_8e49c0f666_28
                        value_41 = value_40.cells[1].get()
                        value_42 = value_41.cells[0].get()
                        value_43 = value_42.cells[2].get()
                        value_44 = float(value_43)
                        value_45 = local_t2p_l16045_8e49c0f666_28
                        value_46 = value_45.cells[1].get()
                        value_47 = value_46.cells[0].get()
                        value_48 = value_47.cells[3].get()
                        value_49 = local_t2p_l16045_8e49c0f666_28
                        value_50 = value_49.cells[1].get()
                        value_51 = value_50.cells[0].get()
                        value_52 = value_51.cells[4].get()
                        value_53 = local_t2p_l16045_8e49c0f666_28
                        value_54 = value_53.cells[1].get()
                        value_55 = value_54.cells[0].get()
                        value_56 = value_55.cells[5].get()
                        value_57 = local_t2p_l16045_8e49c0f666_28
                        value_58 = value_57.cells[1].get()
                        value_59 = value_58.cells[0].get()
                        value_60 = value_59.cells[6].get()
                        value_61 = local_t2p_l16045_8e49c0f666_28
                        value_62 = value_61.cells[1].get()
                        value_63 = value_62.cells[0].get()
                        value_64 = value_63.cells[7].get()
                        value_65 = local_t2p_l16045_8e49c0f666_28
                        value_66 = value_65.cells[1].get()
                        value_67 = value_66.cells[1].get()
                        value_68 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_7f9c90d52e(value_31, value_35, value_39, value_44, value_48, value_52, value_56, value_60, value_64, value_67)
                        local_t2p_l16046_f30c8043f4_68 = _roots.bind(_Cell(value_68))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = _roots.keep(local_t2p_l16046_f30c8043f4_68)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_64c1025126(state, local_t2p_l16047_2445370708_0, local_t2p_l16048_43d2b0dd2e_1, local_t2p_l16049_e89f753d97_2):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_64c1025126"
    with state._heap.frame(state, (local_t2p_l16047_2445370708_0, local_t2p_l16048_43d2b0dd2e_1, local_t2p_l16049_e89f753d97_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l16049_e89f753d97_2.get()
                value_5 = value_4 < 0.0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l16049_e89f753d97_2.get()
                    value_8 = value_7 > 511.0
                    value_6 = value_8
                value_9 = value_6
                if not value_6:
                    value_10 = local_t2p_l16049_e89f753d97_2.get()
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
                value_13 = local_t2p_l16048_43d2b0dd2e_1.get()
                value_14 = value_13 == "r"
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l16047_2445370708_0.get()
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
                value_18 = local_t2p_l16048_43d2b0dd2e_1.get()
                value_19 = value_18 == "w"
                if value_19:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l16047_2445370708_0.get()
                                value_21 = local_t2p_l16049_e89f753d97_2.get()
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
                                local_t2p_l16050_6969112bc2_24 = value_24
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_26 = local_t2p_l16050_6969112bc2_24
                                value_27 = value_26 & 4294967295
                                value_28 = int(value_27) & ((1 << 64) - 1)
                                value_29 = float(value_28)
                                value_30 = local_t2p_l16050_6969112bc2_24
                                value_31 = 32
                                value_31 &= 63
                                if value_31 >= 64:
                                    value_32 = 0
                                else:
                                    value_32 = value_30 >> value_31
                                value_33 = int(value_32) & ((1 << 64) - 1)
                                value_34 = float(value_33)
                                value_35 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_29, value_34)
                                local_t2p_l16051_5a00dc905f_35 = _roots.bind(_Cell(value_35))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_37 = _roots.keep(local_t2p_l16051_5a00dc905f_35)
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
                value_39 = local_t2p_l16048_43d2b0dd2e_1.get()
                value_40 = value_39 == "wx"
                value_41 = value_40
                if not value_40:
                    value_42 = local_t2p_l16048_43d2b0dd2e_1.get()
                    value_43 = value_42 == "xw"
                    value_41 = value_43
                if value_41:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l16047_2445370708_0.get()
                                value_45 = local_t2p_l16049_e89f753d97_2.get()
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
                                local_t2p_l16052_70ac30a6c1_48 = value_48
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_50 = local_t2p_l16052_70ac30a6c1_48
                                value_51 = value_50 & 4294967295
                                value_52 = int(value_51) & ((1 << 64) - 1)
                                value_53 = float(value_52)
                                value_54 = local_t2p_l16052_70ac30a6c1_48
                                value_55 = 32
                                value_55 &= 63
                                if value_55 >= 64:
                                    value_56 = 0
                                else:
                                    value_56 = value_54 >> value_55
                                value_57 = int(value_56) & ((1 << 64) - 1)
                                value_58 = float(value_57)
                                value_59 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_53, value_58)
                                local_t2p_l16053_a22056dea3_59 = _roots.bind(_Cell(value_59))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_61 = _roots.keep(local_t2p_l16053_a22056dea3_59)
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
                value_63 = local_t2p_l16048_43d2b0dd2e_1.get()
                value_64 = value_63 == "a"
                if value_64:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_65 = local_t2p_l16047_2445370708_0.get()
                                value_66 = local_t2p_l16049_e89f753d97_2.get()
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
                                local_t2p_l16054_69906fe957_69 = value_69
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_71 = local_t2p_l16054_69906fe957_69
                                value_72 = value_71 & 4294967295
                                value_73 = int(value_72) & ((1 << 64) - 1)
                                value_74 = float(value_73)
                                value_75 = local_t2p_l16054_69906fe957_69
                                value_76 = 32
                                value_76 &= 63
                                if value_76 >= 64:
                                    value_77 = 0
                                else:
                                    value_77 = value_75 >> value_76
                                value_78 = int(value_77) & ((1 << 64) - 1)
                                value_79 = float(value_78)
                                value_80 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_74, value_79)
                                local_t2p_l16055_2087e9f31a_80 = _roots.bind(_Cell(value_80))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_82 = _roots.keep(local_t2p_l16055_2087e9f31a_80)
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
                value_84 = local_t2p_l16048_43d2b0dd2e_1.get()
                value_85 = value_84 == "r+"
                if value_85:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_86 = local_t2p_l16047_2445370708_0.get()
                                value_87 = local_t2p_l16049_e89f753d97_2.get()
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
                                local_t2p_l16056_50db3e6a74_90 = value_90
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_92 = local_t2p_l16056_50db3e6a74_90
                                value_93 = value_92 & 4294967295
                                value_94 = int(value_93) & ((1 << 64) - 1)
                                value_95 = float(value_94)
                                value_96 = local_t2p_l16056_50db3e6a74_90
                                value_97 = 32
                                value_97 &= 63
                                if value_97 >= 64:
                                    value_98 = 0
                                else:
                                    value_98 = value_96 >> value_97
                                value_99 = int(value_98) & ((1 << 64) - 1)
                                value_100 = float(value_99)
                                value_101 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_95, value_100)
                                local_t2p_l16057_5441f7290c_101 = _roots.bind(_Cell(value_101))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_103 = _roots.keep(local_t2p_l16057_5441f7290c_101)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_00e059c98f(state, local_t2p_l16058_3d9528a894_0, local_t2p_l16059_b46ddb5bdf_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_00e059c98f"
    with state._heap.frame(state, (local_t2p_l16058_3d9528a894_0, local_t2p_l16059_b46ddb5bdf_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l16058_3d9528a894_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l16059_b46ddb5bdf_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l16059_b46ddb5bdf_1.get()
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_7de37fed98(state, local_t2p_l16060_67972bcf45_0, local_t2p_l16061_7538993e14_1, local_t2p_l16062_6967d8dd30_2, local_t2p_l16063_e4fa724e65_3):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_7de37fed98"
    with state._heap.frame(state, (local_t2p_l16060_67972bcf45_0, local_t2p_l16061_7538993e14_1, local_t2p_l16062_6967d8dd30_2, local_t2p_l16063_e4fa724e65_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l16060_67972bcf45_0.get()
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
                value_10 = local_t2p_l16060_67972bcf45_0.get()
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
                value_15 = local_t2p_l16062_6967d8dd30_2.get()
                value_16 = value_15 < 0.0
                value_17 = value_16
                if not value_16:
                    value_18 = local_t2p_l16063_e4fa724e65_3.get()
                    value_19 = value_18 < 0.0
                    value_17 = value_19
                value_20 = value_17
                if not value_17:
                    value_21 = local_t2p_l16062_6967d8dd30_2.get()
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
                    value_25 = local_t2p_l16063_e4fa724e65_3.get()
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
                    value_29 = local_t2p_l16062_6967d8dd30_2.get()
                    value_30 = local_t2p_l16061_7538993e14_1.get()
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
                    value_37 = local_t2p_l16063_e4fa724e65_3.get()
                    value_38 = local_t2p_l16061_7538993e14_1.get()
                    _stmt_stack[-1].append(value_38)
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = len(value_39.cells)
                    value_41 = int(value_40) & ((1 << 64) - 1)
                    value_42 = float(value_41)
                    value_43 = local_t2p_l16062_6967d8dd30_2.get()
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
                        value_46 = local_t2p_l16061_7538993e14_1.get()
                        local_t2p_l16064_646f97d91d_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l16064_646f97d91d_46)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l16060_67972bcf45_0.get()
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
                        value_53 = local_t2p_l16060_67972bcf45_0.get()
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
                        value_63 = local_t2p_l16064_646f97d91d_46
                        if value_63 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_64 = value_63.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l16062_6967d8dd30_2.get()
                        value_66 = value_65
                        if math.isnan(value_66):
                            value_66 = 0
                        elif math.isinf(value_66):
                            value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                        else:
                            value_66 = int(value_66)
                        value_67 = int(value_66) & ((1 << 64) - 1)
                        value_68 = local_t2p_l16063_e4fa724e65_3.get()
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
                        local_t2p_l16065_f224a4d098_76 = value_76
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_78 = local_t2p_l16065_f224a4d098_76
                        value_79 = value_78 & 4294967295
                        value_80 = int(value_79) & ((1 << 64) - 1)
                        value_81 = float(value_80)
                        value_82 = local_t2p_l16065_f224a4d098_76
                        value_83 = 32
                        value_83 &= 63
                        if value_83 >= 64:
                            value_84 = 0
                        else:
                            value_84 = value_82 >> value_83
                        value_85 = int(value_84) & ((1 << 64) - 1)
                        value_86 = float(value_85)
                        value_87 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_81, value_86)
                        local_t2p_l16066_da589e85bc_87 = _roots.bind(_Cell(value_87))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = _roots.keep(local_t2p_l16066_da589e85bc_87)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_154c5f6afc(state, local_t2p_l16067_bb739e33c9_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_154c5f6afc"
    with state._heap.frame(state, (local_t2p_l16067_bb739e33c9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l16067_bb739e33c9_0.get()
                        value_3 = _roots.keep(state._native.filesystem(value_2, b'', 0, 'RemoveTree', False))
                        value_4 = _roots.keep(_Tuple([_Cell(value_3[0]), _Cell(value_3[1]), _Cell(value_3[2]), _Cell(value_3[3]), _Cell(value_3[4]), _Cell(value_3[5]), _Cell(value_3[6]), _Cell(value_3[7])]))
                        local_t2p_l16068_cfa9b87cef_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l16068_cfa9b87cef_4)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_6 = local_t2p_l16068_cfa9b87cef_4
                        value_7 = value_6.cells[0].get()
                        value_8 = local_t2p_l16068_cfa9b87cef_4
                        value_9 = value_8.cells[1].get()
                        value_10 = local_t2p_l16068_cfa9b87cef_4
                        value_11 = value_10.cells[2].get()
                        value_12 = float(value_11)
                        value_13 = local_t2p_l16068_cfa9b87cef_4
                        value_14 = value_13.cells[3].get()
                        value_15 = local_t2p_l16068_cfa9b87cef_4
                        value_16 = value_15.cells[4].get()
                        value_17 = local_t2p_l16068_cfa9b87cef_4
                        value_18 = value_17.cells[5].get()
                        value_19 = local_t2p_l16068_cfa9b87cef_4
                        value_20 = value_19.cells[6].get()
                        value_21 = local_t2p_l16068_cfa9b87cef_4
                        value_22 = value_21.cells[7].get()
                        value_23 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_7, value_9, value_12, value_14, value_16, value_18, value_20, value_22)
                        local_t2p_l16069_8f07c92769_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l16069_8f07c92769_23)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_13fe7fa469(state, local_t2p_l16070_0f31348153_0, local_t2p_l16071_3f2bd6f1a4_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_13fe7fa469"
    with state._heap.frame(state, (local_t2p_l16070_0f31348153_0, local_t2p_l16071_3f2bd6f1a4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l16071_3f2bd6f1a4_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l16071_3f2bd6f1a4_1.get()
                    value_7 = value_6 > 511.0
                    value_5 = value_7
                value_8 = value_5
                if not value_5:
                    value_9 = local_t2p_l16071_3f2bd6f1a4_1.get()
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
                        value_12 = local_t2p_l16070_0f31348153_0.get()
                        value_13 = local_t2p_l16071_3f2bd6f1a4_1.get()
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
                        local_t2p_l16072_b211c03ebf_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l16072_b211c03ebf_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l16072_b211c03ebf_17
                        value_20 = value_19.cells[0].get()
                        value_21 = value_20.cells[0].get()
                        value_22 = local_t2p_l16072_b211c03ebf_17
                        value_23 = value_22.cells[0].get()
                        value_24 = value_23.cells[1].get()
                        value_25 = local_t2p_l16072_b211c03ebf_17
                        value_26 = value_25.cells[0].get()
                        value_27 = value_26.cells[2].get()
                        value_28 = float(value_27)
                        value_29 = local_t2p_l16072_b211c03ebf_17
                        value_30 = value_29.cells[0].get()
                        value_31 = value_30.cells[3].get()
                        value_32 = local_t2p_l16072_b211c03ebf_17
                        value_33 = value_32.cells[0].get()
                        value_34 = value_33.cells[4].get()
                        value_35 = local_t2p_l16072_b211c03ebf_17
                        value_36 = value_35.cells[0].get()
                        value_37 = value_36.cells[5].get()
                        value_38 = local_t2p_l16072_b211c03ebf_17
                        value_39 = value_38.cells[0].get()
                        value_40 = value_39.cells[6].get()
                        value_41 = local_t2p_l16072_b211c03ebf_17
                        value_42 = value_41.cells[0].get()
                        value_43 = value_42.cells[7].get()
                        value_44 = local_t2p_l16072_b211c03ebf_17
                        value_45 = value_44.cells[1].get()
                        value_46 = value_45 & 4294967295
                        value_47 = int(value_46) & ((1 << 64) - 1)
                        value_48 = float(value_47)
                        value_49 = local_t2p_l16072_b211c03ebf_17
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
                        local_t2p_l16073_590311416c_55 = _roots.bind(_Cell(value_55))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l16073_590311416c_55)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, local_t2p_l16074_4932d63fa2_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc"
    with state._heap.frame(state, (local_t2p_l16074_4932d63fa2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l16074_4932d63fa2_0.get()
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
                value_7 = local_t2p_l16074_4932d63fa2_0.get()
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
                        value_12 = local_t2p_l16074_4932d63fa2_0.get()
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
                        value_17 = local_t2p_l16074_4932d63fa2_0.get()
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
                        local_t2p_l16075_006d7ca338_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l16075_006d7ca338_29)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_31 = local_t2p_l16075_006d7ca338_29
                        value_32 = value_31.cells[0].get()
                        value_33 = local_t2p_l16075_006d7ca338_29
                        value_34 = value_33.cells[1].get()
                        value_35 = local_t2p_l16075_006d7ca338_29
                        value_36 = value_35.cells[2].get()
                        value_37 = float(value_36)
                        value_38 = local_t2p_l16075_006d7ca338_29
                        value_39 = value_38.cells[3].get()
                        value_40 = local_t2p_l16075_006d7ca338_29
                        value_41 = value_40.cells[4].get()
                        value_42 = local_t2p_l16075_006d7ca338_29
                        value_43 = value_42.cells[5].get()
                        value_44 = local_t2p_l16075_006d7ca338_29
                        value_45 = value_44.cells[6].get()
                        value_46 = local_t2p_l16075_006d7ca338_29
                        value_47 = value_46.cells[7].get()
                        value_48 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_32, value_34, value_37, value_39, value_41, value_43, value_45, value_47)
                        local_t2p_l16076_8e8953b8a9_48 = _roots.bind(_Cell(value_48))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = _roots.keep(local_t2p_l16076_8e8953b8a9_48)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_ae203837cb(state, local_t2p_l16077_27812238f9_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_ae203837cb"
    with state._heap.frame(state, (local_t2p_l16077_27812238f9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l16077_27812238f9_0.get()
                        value_3 = _roots.keep(state._native.filesystem(value_2, b'', 0, "InspectLink", False))
                        value_4 = _roots.keep(_Tuple([_Cell(value_3[0]), _Cell(value_3[1]), _Cell(value_3[2]), _Cell(value_3[3]), _Cell(value_3[4]), _Cell(value_3[5]), _Cell(value_3[6]), _Cell(value_3[7])]))
                        local_t2p_l16078_9b304cf5ea_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l16078_9b304cf5ea_4)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_6 = local_t2p_l16078_9b304cf5ea_4
                        value_7 = value_6.cells[0].get()
                        value_8 = local_t2p_l16078_9b304cf5ea_4
                        value_9 = value_8.cells[1].get()
                        value_10 = local_t2p_l16078_9b304cf5ea_4
                        value_11 = value_10.cells[2].get()
                        value_12 = float(value_11)
                        value_13 = local_t2p_l16078_9b304cf5ea_4
                        value_14 = value_13.cells[3].get()
                        value_15 = local_t2p_l16078_9b304cf5ea_4
                        value_16 = value_15.cells[4].get()
                        value_17 = local_t2p_l16078_9b304cf5ea_4
                        value_18 = value_17.cells[5].get()
                        value_19 = local_t2p_l16078_9b304cf5ea_4
                        value_20 = value_19.cells[6].get()
                        value_21 = local_t2p_l16078_9b304cf5ea_4
                        value_22 = value_21.cells[7].get()
                        value_23 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_7, value_9, value_12, value_14, value_16, value_18, value_20, value_22)
                        local_t2p_l16079_34cb378b3b_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l16079_34cb378b3b_23)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_4af1157aac(state, local_t2p_l16080_6e99dfa860_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_4af1157aac"
    with state._heap.frame(state, (local_t2p_l16080_6e99dfa860_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l16080_6e99dfa860_0.get()
                        value_3 = _roots.keep(state._native.filesystem(value_2, b'', 0, "Unlink", False))
                        value_4 = _roots.keep(_Tuple([_Cell(value_3[0]), _Cell(value_3[1]), _Cell(value_3[2]), _Cell(value_3[3]), _Cell(value_3[4]), _Cell(value_3[5]), _Cell(value_3[6]), _Cell(value_3[7])]))
                        local_t2p_l16081_42489c227c_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l16081_42489c227c_4)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_6 = local_t2p_l16081_42489c227c_4
                        value_7 = value_6.cells[0].get()
                        value_8 = local_t2p_l16081_42489c227c_4
                        value_9 = value_8.cells[1].get()
                        value_10 = local_t2p_l16081_42489c227c_4
                        value_11 = value_10.cells[2].get()
                        value_12 = float(value_11)
                        value_13 = local_t2p_l16081_42489c227c_4
                        value_14 = value_13.cells[3].get()
                        value_15 = local_t2p_l16081_42489c227c_4
                        value_16 = value_15.cells[4].get()
                        value_17 = local_t2p_l16081_42489c227c_4
                        value_18 = value_17.cells[5].get()
                        value_19 = local_t2p_l16081_42489c227c_4
                        value_20 = value_19.cells[6].get()
                        value_21 = local_t2p_l16081_42489c227c_4
                        value_22 = value_21.cells[7].get()
                        value_23 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_7, value_9, value_12, value_14, value_16, value_18, value_20, value_22)
                        local_t2p_l16082_6cbcd03c56_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l16082_6cbcd03c56_23)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_41241340de(state, local_t2p_l16083_843fd1c5d1_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_41241340de"
    with state._heap.frame(state, (local_t2p_l16083_843fd1c5d1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l16083_843fd1c5d1_0.get()
                        value_3 = _roots.keep(state._native.filesystem(value_2, b'', 0, "RemoveDirectory", False))
                        value_4 = _roots.keep(_Tuple([_Cell(value_3[0]), _Cell(value_3[1]), _Cell(value_3[2]), _Cell(value_3[3]), _Cell(value_3[4]), _Cell(value_3[5]), _Cell(value_3[6]), _Cell(value_3[7])]))
                        local_t2p_l16084_a25c0a2fe3_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l16084_a25c0a2fe3_4)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_6 = local_t2p_l16084_a25c0a2fe3_4
                        value_7 = value_6.cells[0].get()
                        value_8 = local_t2p_l16084_a25c0a2fe3_4
                        value_9 = value_8.cells[1].get()
                        value_10 = local_t2p_l16084_a25c0a2fe3_4
                        value_11 = value_10.cells[2].get()
                        value_12 = float(value_11)
                        value_13 = local_t2p_l16084_a25c0a2fe3_4
                        value_14 = value_13.cells[3].get()
                        value_15 = local_t2p_l16084_a25c0a2fe3_4
                        value_16 = value_15.cells[4].get()
                        value_17 = local_t2p_l16084_a25c0a2fe3_4
                        value_18 = value_17.cells[5].get()
                        value_19 = local_t2p_l16084_a25c0a2fe3_4
                        value_20 = value_19.cells[6].get()
                        value_21 = local_t2p_l16084_a25c0a2fe3_4
                        value_22 = value_21.cells[7].get()
                        value_23 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_7, value_9, value_12, value_14, value_16, value_18, value_20, value_22)
                        local_t2p_l16085_d4cb00ccce_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l16085_d4cb00ccce_23)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, local_t2p_l16086_203137cfbb_0, local_t2p_l16087_8a22b0a5bd_1, local_t2p_l16088_0e682b9dfe_2):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765"
    with state._heap.frame(state, (local_t2p_l16086_203137cfbb_0, local_t2p_l16087_8a22b0a5bd_1, local_t2p_l16088_0e682b9dfe_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l16087_8a22b0a5bd_1.get()
                value_5 = value_4 < 0.0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l16087_8a22b0a5bd_1.get()
                    value_8 = value_7 > 511.0
                    value_6 = value_8
                value_9 = value_6
                if not value_6:
                    value_10 = local_t2p_l16087_8a22b0a5bd_1.get()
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
                value_13 = local_t2p_l16088_0e682b9dfe_2.get()
                value_14 = value_13 == "a"
                if value_14:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l16086_203137cfbb_0.get()
                                value_16 = local_t2p_l16087_8a22b0a5bd_1.get()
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
                                local_t2p_l16089_5fd9e89a94_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l16089_5fd9e89a94_20)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_22 = local_t2p_l16089_5fd9e89a94_20
                                value_23 = value_22.cells[0].get()
                                value_24 = value_23.cells[0].get()
                                value_25 = local_t2p_l16089_5fd9e89a94_20
                                value_26 = value_25.cells[0].get()
                                value_27 = value_26.cells[1].get()
                                value_28 = local_t2p_l16089_5fd9e89a94_20
                                value_29 = value_28.cells[0].get()
                                value_30 = value_29.cells[2].get()
                                value_31 = float(value_30)
                                value_32 = local_t2p_l16089_5fd9e89a94_20
                                value_33 = value_32.cells[0].get()
                                value_34 = value_33.cells[3].get()
                                value_35 = local_t2p_l16089_5fd9e89a94_20
                                value_36 = value_35.cells[0].get()
                                value_37 = value_36.cells[4].get()
                                value_38 = local_t2p_l16089_5fd9e89a94_20
                                value_39 = value_38.cells[0].get()
                                value_40 = value_39.cells[5].get()
                                value_41 = local_t2p_l16089_5fd9e89a94_20
                                value_42 = value_41.cells[0].get()
                                value_43 = value_42.cells[6].get()
                                value_44 = local_t2p_l16089_5fd9e89a94_20
                                value_45 = value_44.cells[0].get()
                                value_46 = value_45.cells[7].get()
                                value_47 = local_t2p_l16089_5fd9e89a94_20
                                value_48 = value_47.cells[1].get()
                                value_49 = value_48 & 4294967295
                                value_50 = int(value_49) & ((1 << 64) - 1)
                                value_51 = float(value_50)
                                value_52 = local_t2p_l16089_5fd9e89a94_20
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
                                local_t2p_l16090_3dae139ba0_58 = _roots.bind(_Cell(value_58))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_60 = _roots.keep(local_t2p_l16090_3dae139ba0_58)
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
                value_62 = local_t2p_l16088_0e682b9dfe_2.get()
                value_63 = value_62 == "w"
                if value_63:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_64 = local_t2p_l16086_203137cfbb_0.get()
                                value_65 = local_t2p_l16087_8a22b0a5bd_1.get()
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
                                local_t2p_l16091_692a448b4e_69 = value_69
                                _roots.scopes[-1].append(local_t2p_l16091_692a448b4e_69)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_71 = local_t2p_l16091_692a448b4e_69
                                value_72 = value_71.cells[0].get()
                                value_73 = value_72.cells[0].get()
                                value_74 = local_t2p_l16091_692a448b4e_69
                                value_75 = value_74.cells[0].get()
                                value_76 = value_75.cells[1].get()
                                value_77 = local_t2p_l16091_692a448b4e_69
                                value_78 = value_77.cells[0].get()
                                value_79 = value_78.cells[2].get()
                                value_80 = float(value_79)
                                value_81 = local_t2p_l16091_692a448b4e_69
                                value_82 = value_81.cells[0].get()
                                value_83 = value_82.cells[3].get()
                                value_84 = local_t2p_l16091_692a448b4e_69
                                value_85 = value_84.cells[0].get()
                                value_86 = value_85.cells[4].get()
                                value_87 = local_t2p_l16091_692a448b4e_69
                                value_88 = value_87.cells[0].get()
                                value_89 = value_88.cells[5].get()
                                value_90 = local_t2p_l16091_692a448b4e_69
                                value_91 = value_90.cells[0].get()
                                value_92 = value_91.cells[6].get()
                                value_93 = local_t2p_l16091_692a448b4e_69
                                value_94 = value_93.cells[0].get()
                                value_95 = value_94.cells[7].get()
                                value_96 = local_t2p_l16091_692a448b4e_69
                                value_97 = value_96.cells[1].get()
                                value_98 = value_97 & 4294967295
                                value_99 = int(value_98) & ((1 << 64) - 1)
                                value_100 = float(value_99)
                                value_101 = local_t2p_l16091_692a448b4e_69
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
                                local_t2p_l16092_df4bedbb89_107 = _roots.bind(_Cell(value_107))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_109 = _roots.keep(local_t2p_l16092_df4bedbb89_107)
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
                value_111 = local_t2p_l16088_0e682b9dfe_2.get()
                value_112 = value_111 == "wx"
                value_113 = value_112
                if not value_112:
                    value_114 = local_t2p_l16088_0e682b9dfe_2.get()
                    value_115 = value_114 == "xw"
                    value_113 = value_115
                if value_113:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_116 = local_t2p_l16086_203137cfbb_0.get()
                                value_117 = local_t2p_l16087_8a22b0a5bd_1.get()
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
                                local_t2p_l16093_4041075ffe_121 = value_121
                                _roots.scopes[-1].append(local_t2p_l16093_4041075ffe_121)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_123 = local_t2p_l16093_4041075ffe_121
                                value_124 = value_123.cells[0].get()
                                value_125 = value_124.cells[0].get()
                                value_126 = local_t2p_l16093_4041075ffe_121
                                value_127 = value_126.cells[0].get()
                                value_128 = value_127.cells[1].get()
                                value_129 = local_t2p_l16093_4041075ffe_121
                                value_130 = value_129.cells[0].get()
                                value_131 = value_130.cells[2].get()
                                value_132 = float(value_131)
                                value_133 = local_t2p_l16093_4041075ffe_121
                                value_134 = value_133.cells[0].get()
                                value_135 = value_134.cells[3].get()
                                value_136 = local_t2p_l16093_4041075ffe_121
                                value_137 = value_136.cells[0].get()
                                value_138 = value_137.cells[4].get()
                                value_139 = local_t2p_l16093_4041075ffe_121
                                value_140 = value_139.cells[0].get()
                                value_141 = value_140.cells[5].get()
                                value_142 = local_t2p_l16093_4041075ffe_121
                                value_143 = value_142.cells[0].get()
                                value_144 = value_143.cells[6].get()
                                value_145 = local_t2p_l16093_4041075ffe_121
                                value_146 = value_145.cells[0].get()
                                value_147 = value_146.cells[7].get()
                                value_148 = local_t2p_l16093_4041075ffe_121
                                value_149 = value_148.cells[1].get()
                                value_150 = value_149 & 4294967295
                                value_151 = int(value_150) & ((1 << 64) - 1)
                                value_152 = float(value_151)
                                value_153 = local_t2p_l16093_4041075ffe_121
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
                                local_t2p_l16094_4fa3c9a009_159 = _roots.bind(_Cell(value_159))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_161 = _roots.keep(local_t2p_l16094_4fa3c9a009_159)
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
                value_163 = local_t2p_l16088_0e682b9dfe_2.get()
                value_164 = value_163 == "r+"
                if value_164:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_165 = local_t2p_l16086_203137cfbb_0.get()
                                value_166 = local_t2p_l16087_8a22b0a5bd_1.get()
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
                                local_t2p_l16095_02d26754a8_170 = value_170
                                _roots.scopes[-1].append(local_t2p_l16095_02d26754a8_170)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_172 = local_t2p_l16095_02d26754a8_170
                                value_173 = value_172.cells[0].get()
                                value_174 = value_173.cells[0].get()
                                value_175 = local_t2p_l16095_02d26754a8_170
                                value_176 = value_175.cells[0].get()
                                value_177 = value_176.cells[1].get()
                                value_178 = local_t2p_l16095_02d26754a8_170
                                value_179 = value_178.cells[0].get()
                                value_180 = value_179.cells[2].get()
                                value_181 = float(value_180)
                                value_182 = local_t2p_l16095_02d26754a8_170
                                value_183 = value_182.cells[0].get()
                                value_184 = value_183.cells[3].get()
                                value_185 = local_t2p_l16095_02d26754a8_170
                                value_186 = value_185.cells[0].get()
                                value_187 = value_186.cells[4].get()
                                value_188 = local_t2p_l16095_02d26754a8_170
                                value_189 = value_188.cells[0].get()
                                value_190 = value_189.cells[5].get()
                                value_191 = local_t2p_l16095_02d26754a8_170
                                value_192 = value_191.cells[0].get()
                                value_193 = value_192.cells[6].get()
                                value_194 = local_t2p_l16095_02d26754a8_170
                                value_195 = value_194.cells[0].get()
                                value_196 = value_195.cells[7].get()
                                value_197 = local_t2p_l16095_02d26754a8_170
                                value_198 = value_197.cells[1].get()
                                value_199 = value_198 & 4294967295
                                value_200 = int(value_199) & ((1 << 64) - 1)
                                value_201 = float(value_200)
                                value_202 = local_t2p_l16095_02d26754a8_170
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
                                local_t2p_l16096_423e781180_208 = _roots.bind(_Cell(value_208))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_210 = _roots.keep(local_t2p_l16096_423e781180_208)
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
                value_212 = local_t2p_l16088_0e682b9dfe_2.get()
                value_213 = value_212 == "r"
                if value_213:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_214 = local_t2p_l16086_203137cfbb_0.get()
                                value_215 = local_t2p_l16087_8a22b0a5bd_1.get()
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
                                local_t2p_l16097_976cd1903b_219 = value_219
                                _roots.scopes[-1].append(local_t2p_l16097_976cd1903b_219)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_221 = local_t2p_l16097_976cd1903b_219
                                value_222 = value_221.cells[0].get()
                                value_223 = value_222.cells[0].get()
                                value_224 = local_t2p_l16097_976cd1903b_219
                                value_225 = value_224.cells[0].get()
                                value_226 = value_225.cells[1].get()
                                value_227 = local_t2p_l16097_976cd1903b_219
                                value_228 = value_227.cells[0].get()
                                value_229 = value_228.cells[2].get()
                                value_230 = float(value_229)
                                value_231 = local_t2p_l16097_976cd1903b_219
                                value_232 = value_231.cells[0].get()
                                value_233 = value_232.cells[3].get()
                                value_234 = local_t2p_l16097_976cd1903b_219
                                value_235 = value_234.cells[0].get()
                                value_236 = value_235.cells[4].get()
                                value_237 = local_t2p_l16097_976cd1903b_219
                                value_238 = value_237.cells[0].get()
                                value_239 = value_238.cells[5].get()
                                value_240 = local_t2p_l16097_976cd1903b_219
                                value_241 = value_240.cells[0].get()
                                value_242 = value_241.cells[6].get()
                                value_243 = local_t2p_l16097_976cd1903b_219
                                value_244 = value_243.cells[0].get()
                                value_245 = value_244.cells[7].get()
                                value_246 = local_t2p_l16097_976cd1903b_219
                                value_247 = value_246.cells[1].get()
                                value_248 = value_247 & 4294967295
                                value_249 = int(value_248) & ((1 << 64) - 1)
                                value_250 = float(value_249)
                                value_251 = local_t2p_l16097_976cd1903b_219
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
                                local_t2p_l16098_54561d067c_257 = _roots.bind(_Cell(value_257))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_259 = _roots.keep(local_t2p_l16098_54561d067c_257)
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
                        local_t2p_l16099_d592f9f110_261 = _roots.bind(_Cell(value_261))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_263 = _roots.keep(local_t2p_l16099_d592f9f110_261)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_398109413a(state, local_t2p_l16100_1569020c91_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_398109413a"
    with state._heap.frame(state, (local_t2p_l16100_1569020c91_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l16100_1569020c91_0.get()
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
                value_7 = local_t2p_l16100_1569020c91_0.get()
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
                        value_12 = local_t2p_l16100_1569020c91_0.get()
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
                        value_17 = local_t2p_l16100_1569020c91_0.get()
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
                        local_t2p_l16101_dc0b5692b8_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l16101_dc0b5692b8_29)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_31 = local_t2p_l16101_dc0b5692b8_29
                        value_32 = value_31.cells[0].get()
                        value_33 = local_t2p_l16101_dc0b5692b8_29
                        value_34 = value_33.cells[1].get()
                        value_35 = local_t2p_l16101_dc0b5692b8_29
                        value_36 = value_35.cells[2].get()
                        value_37 = float(value_36)
                        value_38 = local_t2p_l16101_dc0b5692b8_29
                        value_39 = value_38.cells[3].get()
                        value_40 = local_t2p_l16101_dc0b5692b8_29
                        value_41 = value_40.cells[4].get()
                        value_42 = local_t2p_l16101_dc0b5692b8_29
                        value_43 = value_42.cells[5].get()
                        value_44 = local_t2p_l16101_dc0b5692b8_29
                        value_45 = value_44.cells[6].get()
                        value_46 = local_t2p_l16101_dc0b5692b8_29
                        value_47 = value_46.cells[7].get()
                        value_48 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_32, value_34, value_37, value_39, value_41, value_43, value_45, value_47)
                        local_t2p_l16102_7898f2c75c_48 = _roots.bind(_Cell(value_48))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = _roots.keep(local_t2p_l16102_7898f2c75c_48)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_61929cc2ea(state, local_t2p_l16103_c554bb8285_0, local_t2p_l16104_6eaf8868ba_1, local_t2p_l16105_f55b1f5c7e_2, local_t2p_l16106_927f9182ee_3):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_61929cc2ea"
    with state._heap.frame(state, (local_t2p_l16103_c554bb8285_0, local_t2p_l16104_6eaf8868ba_1, local_t2p_l16105_f55b1f5c7e_2, local_t2p_l16106_927f9182ee_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l16103_c554bb8285_0.get()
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
                value_10 = local_t2p_l16103_c554bb8285_0.get()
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
                value_15 = local_t2p_l16105_f55b1f5c7e_2.get()
                value_16 = value_15 < 0.0
                value_17 = value_16
                if not value_16:
                    value_18 = local_t2p_l16106_927f9182ee_3.get()
                    value_19 = value_18 < 0.0
                    value_17 = value_19
                value_20 = value_17
                if not value_17:
                    value_21 = local_t2p_l16105_f55b1f5c7e_2.get()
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
                    value_25 = local_t2p_l16106_927f9182ee_3.get()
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
                    value_29 = local_t2p_l16105_f55b1f5c7e_2.get()
                    value_30 = local_t2p_l16106_927f9182ee_3.get()
                    value_31 = value_29 + value_30
                    value_32 = local_t2p_l16104_6eaf8868ba_1.get()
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
                                value_38 = local_t2p_l16104_6eaf8868ba_1.get()
                                local_t2p_l16107_42d2dcf215_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l16107_42d2dcf215_38)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = local_t2p_l16103_c554bb8285_0.get()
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
                            value_45 = local_t2p_l16103_c554bb8285_0.get()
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
                            value_55 = local_t2p_l16107_42d2dcf215_38
                            if value_55 is None:
                                raise PortableFault(1, "t2p: invalid native filesystem request")
                            value_56 = value_55.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l16105_f55b1f5c7e_2.get()
                            value_58 = value_57
                            if math.isnan(value_58):
                                value_58 = 0
                            elif math.isinf(value_58):
                                value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                            else:
                                value_58 = int(value_58)
                            value_59 = int(value_58) & ((1 << 64) - 1)
                            value_60 = local_t2p_l16106_927f9182ee_3.get()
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
                        local_t2p_l16108_87b611cc66_71 = value_71
                        _roots.scopes[-1].append(local_t2p_l16108_87b611cc66_71)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_73 = local_t2p_l16108_87b611cc66_71
                        value_74 = value_73.cells[0].get()
                        value_75 = local_t2p_l16108_87b611cc66_71
                        value_76 = value_75.cells[1].get()
                        value_77 = local_t2p_l16108_87b611cc66_71
                        value_78 = value_77.cells[2].get()
                        value_79 = float(value_78)
                        value_80 = local_t2p_l16108_87b611cc66_71
                        value_81 = value_80.cells[3].get()
                        value_82 = local_t2p_l16108_87b611cc66_71
                        value_83 = value_82.cells[4].get()
                        value_84 = local_t2p_l16108_87b611cc66_71
                        value_85 = value_84.cells[5].get()
                        value_86 = local_t2p_l16108_87b611cc66_71
                        value_87 = value_86.cells[6].get()
                        value_88 = local_t2p_l16108_87b611cc66_71
                        value_89 = value_88.cells[7].get()
                        value_90 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_74, value_76, value_79, value_81, value_83, value_85, value_87, value_89)
                        local_t2p_l16109_cc03ca7c98_90 = _roots.bind(_Cell(value_90))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = _roots.keep(local_t2p_l16109_cc03ca7c98_90)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_c8f6008e8e(state, local_t2p_l16110_022aed9430_0, local_t2p_l16111_1712f11d7f_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_c8f6008e8e"
    with state._heap.frame(state, (local_t2p_l16110_022aed9430_0, local_t2p_l16111_1712f11d7f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l16111_1712f11d7f_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l16111_1712f11d7f_1.get()
                    value_7 = value_6 > 4294967295.0
                    value_5 = value_7
                value_8 = value_5
                if not value_5:
                    value_9 = local_t2p_l16111_1712f11d7f_1.get()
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
                        value_12 = local_t2p_l16110_022aed9430_0.get()
                        value_13 = local_t2p_l16111_1712f11d7f_1.get()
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
                        local_t2p_l16112_ebdc8779e7_16 = value_16
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l16112_ebdc8779e7_16
                        value_19 = value_18 & 4294967295
                        value_20 = int(value_19) & ((1 << 64) - 1)
                        value_21 = float(value_20)
                        value_22 = local_t2p_l16112_ebdc8779e7_16
                        value_23 = 32
                        value_23 &= 63
                        if value_23 >= 64:
                            value_24 = 0
                        else:
                            value_24 = value_22 >> value_23
                        value_25 = int(value_24) & ((1 << 64) - 1)
                        value_26 = float(value_25)
                        value_27 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_21, value_26)
                        local_t2p_l16113_339cbda830_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l16113_339cbda830_27)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_cf5c3e5219(state, local_t2p_l16114_81cf5f3a76_0, local_t2p_l16115_c97ffa2c37_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_cf5c3e5219"
    with state._heap.frame(state, (local_t2p_l16114_81cf5f3a76_0, local_t2p_l16115_c97ffa2c37_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l16115_c97ffa2c37_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l16115_c97ffa2c37_1.get()
                    value_7 = value_6 > 511.0
                    value_5 = value_7
                value_8 = value_5
                if not value_5:
                    value_9 = local_t2p_l16115_c97ffa2c37_1.get()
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
                        value_12 = local_t2p_l16114_81cf5f3a76_0.get()
                        value_13 = local_t2p_l16115_c97ffa2c37_1.get()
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
                        local_t2p_l16116_db4c50d8af_16 = value_16
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l16116_db4c50d8af_16
                        value_19 = value_18 & 4294967295
                        value_20 = int(value_19) & ((1 << 64) - 1)
                        value_21 = float(value_20)
                        value_22 = local_t2p_l16116_db4c50d8af_16
                        value_23 = 32
                        value_23 &= 63
                        if value_23 >= 64:
                            value_24 = 0
                        else:
                            value_24 = value_22 >> value_23
                        value_25 = int(value_24) & ((1 << 64) - 1)
                        value_26 = float(value_25)
                        value_27 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_21, value_26)
                        local_t2p_l16117_4cd1845f65_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l16117_4cd1845f65_27)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_8113a6d0bf(state, local_t2p_l16118_20cf67c99e_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_8113a6d0bf"
    with state._heap.frame(state, (local_t2p_l16118_20cf67c99e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l16118_20cf67c99e_0.get()
                        value_3 = _roots.keep(state._native.fs_start(value_2, b'', 0, "InspectFollow", False))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l16119_e7ae74c589_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_5 = local_t2p_l16119_e7ae74c589_3
                        value_6 = value_5 & 4294967295
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = float(value_7)
                        value_9 = local_t2p_l16119_e7ae74c589_3
                        value_10 = 32
                        value_10 &= 63
                        if value_10 >= 64:
                            value_11 = 0
                        else:
                            value_11 = value_9 >> value_10
                        value_12 = int(value_11) & ((1 << 64) - 1)
                        value_13 = float(value_12)
                        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
                        local_t2p_l16120_ef7be04a5b_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l16120_ef7be04a5b_14)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_712a2562fd(state, local_t2p_l16121_7500d319fc_0, local_t2p_l16122_9e36d75cb6_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_712a2562fd"
    with state._heap.frame(state, (local_t2p_l16121_7500d319fc_0, local_t2p_l16122_9e36d75cb6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l16122_9e36d75cb6_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l16122_9e36d75cb6_1.get()
                    value_7 = value_6 > 7.0
                    value_5 = value_7
                value_8 = value_5
                if not value_5:
                    value_9 = local_t2p_l16122_9e36d75cb6_1.get()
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
                        value_12 = local_t2p_l16121_7500d319fc_0.get()
                        value_13 = local_t2p_l16122_9e36d75cb6_1.get()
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
                        local_t2p_l16123_eddadef08e_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l16123_eddadef08e_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l16123_eddadef08e_17
                        value_20 = value_19.cells[0].get()
                        value_21 = local_t2p_l16123_eddadef08e_17
                        value_22 = value_21.cells[1].get()
                        value_23 = local_t2p_l16123_eddadef08e_17
                        value_24 = value_23.cells[2].get()
                        value_25 = float(value_24)
                        value_26 = local_t2p_l16123_eddadef08e_17
                        value_27 = value_26.cells[3].get()
                        value_28 = local_t2p_l16123_eddadef08e_17
                        value_29 = value_28.cells[4].get()
                        value_30 = local_t2p_l16123_eddadef08e_17
                        value_31 = value_30.cells[5].get()
                        value_32 = local_t2p_l16123_eddadef08e_17
                        value_33 = value_32.cells[6].get()
                        value_34 = local_t2p_l16123_eddadef08e_17
                        value_35 = value_34.cells[7].get()
                        value_36 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_20, value_22, value_25, value_27, value_29, value_31, value_33, value_35)
                        local_t2p_l16124_30aed37e22_36 = _roots.bind(_Cell(value_36))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l16124_30aed37e22_36)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_64b6d449ae(state, local_t2p_l16125_b0b41ced26_0, local_t2p_l16126_8b4c92b5a0_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_64b6d449ae"
    with state._heap.frame(state, (local_t2p_l16125_b0b41ced26_0, local_t2p_l16126_8b4c92b5a0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l16126_8b4c92b5a0_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l16126_8b4c92b5a0_1.get()
                    value_7 = value_6 > 511.0
                    value_5 = value_7
                value_8 = value_5
                if not value_5:
                    value_9 = local_t2p_l16126_8b4c92b5a0_1.get()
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
                        value_12 = local_t2p_l16125_b0b41ced26_0.get()
                        value_13 = local_t2p_l16126_8b4c92b5a0_1.get()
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
                        local_t2p_l16127_4d78942342_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l16127_4d78942342_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l16127_4d78942342_17
                        value_20 = value_19.cells[0].get()
                        value_21 = local_t2p_l16127_4d78942342_17
                        value_22 = value_21.cells[1].get()
                        value_23 = local_t2p_l16127_4d78942342_17
                        value_24 = value_23.cells[2].get()
                        value_25 = float(value_24)
                        value_26 = local_t2p_l16127_4d78942342_17
                        value_27 = value_26.cells[3].get()
                        value_28 = local_t2p_l16127_4d78942342_17
                        value_29 = value_28.cells[4].get()
                        value_30 = local_t2p_l16127_4d78942342_17
                        value_31 = value_30.cells[5].get()
                        value_32 = local_t2p_l16127_4d78942342_17
                        value_33 = value_32.cells[6].get()
                        value_34 = local_t2p_l16127_4d78942342_17
                        value_35 = value_34.cells[7].get()
                        value_36 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_20, value_22, value_25, value_27, value_29, value_31, value_33, value_35)
                        local_t2p_l16128_de37747174_36 = _roots.bind(_Cell(value_36))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l16128_de37747174_36)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_9bac745cee(state, local_t2p_l16129_b63b7879a9_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_9bac745cee"
    with state._heap.frame(state, (local_t2p_l16129_b63b7879a9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l16129_b63b7879a9_0.get()
                        value_3 = _roots.keep(state._native.filesystem(value_2, b'', 0, "InspectFollow", False))
                        value_4 = _roots.keep(_Tuple([_Cell(value_3[0]), _Cell(value_3[1]), _Cell(value_3[2]), _Cell(value_3[3]), _Cell(value_3[4]), _Cell(value_3[5]), _Cell(value_3[6]), _Cell(value_3[7])]))
                        local_t2p_l16130_52cfecdfa4_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l16130_52cfecdfa4_4)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_6 = local_t2p_l16130_52cfecdfa4_4
                        value_7 = value_6.cells[0].get()
                        value_8 = local_t2p_l16130_52cfecdfa4_4
                        value_9 = value_8.cells[1].get()
                        value_10 = local_t2p_l16130_52cfecdfa4_4
                        value_11 = value_10.cells[2].get()
                        value_12 = float(value_11)
                        value_13 = local_t2p_l16130_52cfecdfa4_4
                        value_14 = value_13.cells[3].get()
                        value_15 = local_t2p_l16130_52cfecdfa4_4
                        value_16 = value_15.cells[4].get()
                        value_17 = local_t2p_l16130_52cfecdfa4_4
                        value_18 = value_17.cells[5].get()
                        value_19 = local_t2p_l16130_52cfecdfa4_4
                        value_20 = value_19.cells[6].get()
                        value_21 = local_t2p_l16130_52cfecdfa4_4
                        value_22 = value_21.cells[7].get()
                        value_23 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_7, value_9, value_12, value_14, value_16, value_18, value_20, value_22)
                        local_t2p_l16131_a6c39f6574_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l16131_a6c39f6574_23)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_f75aac13a1(state, local_t2p_l16132_35503a3b1f_0, local_t2p_l16133_149c40809d_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_f75aac13a1"
    with state._heap.frame(state, (local_t2p_l16132_35503a3b1f_0, local_t2p_l16133_149c40809d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l16132_35503a3b1f_0.get()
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
                value_8 = local_t2p_l16132_35503a3b1f_0.get()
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
                value_13 = local_t2p_l16133_149c40809d_1.get()
                value_14 = value_13 < 0.0
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l16133_149c40809d_1.get()
                    value_17 = value_16 > 1048576.0
                    value_15 = value_17
                value_18 = value_15
                if not value_15:
                    value_19 = local_t2p_l16133_149c40809d_1.get()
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
                        value_22 = local_t2p_l16132_35503a3b1f_0.get()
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
                        value_27 = local_t2p_l16132_35503a3b1f_0.get()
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
                        value_37 = local_t2p_l16133_149c40809d_1.get()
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
                        local_t2p_l16134_02e579d781_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l16134_02e579d781_42)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_44 = local_t2p_l16134_02e579d781_42
                        value_45 = value_44.cells[1].get()
                        local_t2p_l16135_37aa585593_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l16135_37aa585593_45)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l16135_37aa585593_45
                        value_48 = local_t2p_l16135_37aa585593_45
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
                        local_t2p_l16136_fab2cdbf43_54 = _roots.bind(_Cell(value_54))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_56 = local_t2p_l16134_02e579d781_42
                        value_57 = value_56.cells[0].get()
                        value_58 = value_57.cells[0].get()
                        value_59 = local_t2p_l16134_02e579d781_42
                        value_60 = value_59.cells[0].get()
                        value_61 = value_60.cells[1].get()
                        value_62 = local_t2p_l16134_02e579d781_42
                        value_63 = value_62.cells[0].get()
                        value_64 = value_63.cells[2].get()
                        value_65 = float(value_64)
                        value_66 = local_t2p_l16134_02e579d781_42
                        value_67 = value_66.cells[0].get()
                        value_68 = value_67.cells[3].get()
                        value_69 = local_t2p_l16134_02e579d781_42
                        value_70 = value_69.cells[0].get()
                        value_71 = value_70.cells[4].get()
                        value_72 = local_t2p_l16134_02e579d781_42
                        value_73 = value_72.cells[0].get()
                        value_74 = value_73.cells[5].get()
                        value_75 = local_t2p_l16134_02e579d781_42
                        value_76 = value_75.cells[0].get()
                        value_77 = value_76.cells[6].get()
                        value_78 = local_t2p_l16134_02e579d781_42
                        value_79 = value_78.cells[0].get()
                        value_80 = value_79.cells[7].get()
                        value_81 = local_t2p_l16136_fab2cdbf43_54
                        value_82 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(True, value_58, value_61, value_65, value_68, value_71, value_74, value_77, value_80, value_81)
                        local_t2p_l16137_295a85b658_82 = _roots.bind(_Cell(value_82))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = _roots.keep(local_t2p_l16137_295a85b658_82)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_496f2016c4(state, local_t2p_l16138_a4a6d16a7d_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_496f2016c4"
    with state._heap.frame(state, (local_t2p_l16138_a4a6d16a7d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l16138_a4a6d16a7d_0.get()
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
                value_7 = local_t2p_l16138_a4a6d16a7d_0.get()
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
                        value_12 = local_t2p_l16138_a4a6d16a7d_0.get()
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
                        value_17 = local_t2p_l16138_a4a6d16a7d_0.get()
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
                        local_t2p_l16139_f7201c0636_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l16139_f7201c0636_29)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_31 = local_t2p_l16139_f7201c0636_29
                        value_32 = value_31.cells[0].get()
                        value_33 = value_32.cells[0].get()
                        value_34 = local_t2p_l16139_f7201c0636_29
                        value_35 = value_34.cells[0].get()
                        value_36 = value_35.cells[1].get()
                        value_37 = local_t2p_l16139_f7201c0636_29
                        value_38 = value_37.cells[0].get()
                        value_39 = value_38.cells[2].get()
                        value_40 = float(value_39)
                        value_41 = local_t2p_l16139_f7201c0636_29
                        value_42 = value_41.cells[0].get()
                        value_43 = value_42.cells[3].get()
                        value_44 = local_t2p_l16139_f7201c0636_29
                        value_45 = value_44.cells[0].get()
                        value_46 = value_45.cells[4].get()
                        value_47 = local_t2p_l16139_f7201c0636_29
                        value_48 = value_47.cells[0].get()
                        value_49 = value_48.cells[5].get()
                        value_50 = local_t2p_l16139_f7201c0636_29
                        value_51 = value_50.cells[0].get()
                        value_52 = value_51.cells[6].get()
                        value_53 = local_t2p_l16139_f7201c0636_29
                        value_54 = value_53.cells[0].get()
                        value_55 = value_54.cells[7].get()
                        value_56 = local_t2p_l16139_f7201c0636_29
                        value_57 = value_56.cells[1].get()
                        value_58 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_7f9c90d52e(True, value_33, value_36, value_40, value_43, value_46, value_49, value_52, value_55, value_57)
                        local_t2p_l16140_e49e87bc62_58 = _roots.bind(_Cell(value_58))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = _roots.keep(local_t2p_l16140_e49e87bc62_58)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_17a4b5f659(state, local_t2p_l16141_735286d545_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_17a4b5f659"
    with state._heap.frame(state, (local_t2p_l16141_735286d545_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l16141_735286d545_0.get()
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
                value_7 = local_t2p_l16141_735286d545_0.get()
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
                        value_12 = local_t2p_l16141_735286d545_0.get()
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
                        value_17 = local_t2p_l16141_735286d545_0.get()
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
                        local_t2p_l16142_571d6b9de3_27 = value_27
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l16142_571d6b9de3_27
                        value_30 = value_29 & 4294967295
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        value_32 = float(value_31)
                        value_33 = local_t2p_l16142_571d6b9de3_27
                        value_34 = 32
                        value_34 &= 63
                        if value_34 >= 64:
                            value_35 = 0
                        else:
                            value_35 = value_33 >> value_34
                        value_36 = int(value_35) & ((1 << 64) - 1)
                        value_37 = float(value_36)
                        value_38 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_32, value_37)
                        local_t2p_l16143_17c2ba724b_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l16143_17c2ba724b_38)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_d01a7301a0(state, local_t2p_l16144_c58ee69606_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_d01a7301a0"
    with state._heap.frame(state, (local_t2p_l16144_c58ee69606_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l16144_c58ee69606_0.get()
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
                value_7 = local_t2p_l16144_c58ee69606_0.get()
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
                        value_12 = local_t2p_l16144_c58ee69606_0.get()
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
                        value_17 = local_t2p_l16144_c58ee69606_0.get()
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
                        local_t2p_l16145_93aa4d7d1e_27 = value_27
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l16145_93aa4d7d1e_27
                        value_30 = value_29 & 4294967295
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        value_32 = float(value_31)
                        value_33 = local_t2p_l16145_93aa4d7d1e_27
                        value_34 = 32
                        value_34 &= 63
                        if value_34 >= 64:
                            value_35 = 0
                        else:
                            value_35 = value_33 >> value_34
                        value_36 = int(value_35) & ((1 << 64) - 1)
                        value_37 = float(value_36)
                        value_38 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_32, value_37)
                        local_t2p_l16146_8e7aea4176_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l16146_8e7aea4176_38)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_b17a1bb210(state, local_t2p_l16147_702f09fc0d_0, local_t2p_l16148_6f28cbf21c_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_b17a1bb210"
    with state._heap.frame(state, (local_t2p_l16147_702f09fc0d_0, local_t2p_l16148_6f28cbf21c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l16147_702f09fc0d_0.get()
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
                value_8 = local_t2p_l16147_702f09fc0d_0.get()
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
                value_13 = local_t2p_l16148_6f28cbf21c_1.get()
                value_14 = value_13 < 0.0
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l16148_6f28cbf21c_1.get()
                    value_17 = value_16 > 9007199254740991.0
                    value_15 = value_17
                value_18 = value_15
                if not value_15:
                    value_19 = local_t2p_l16148_6f28cbf21c_1.get()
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
                        value_22 = local_t2p_l16147_702f09fc0d_0.get()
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
                        value_27 = local_t2p_l16147_702f09fc0d_0.get()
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
                        value_37 = local_t2p_l16148_6f28cbf21c_1.get()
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
                        local_t2p_l16149_b10fc37d69_40 = value_40
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_42 = local_t2p_l16149_b10fc37d69_40
                        value_43 = value_42 & 4294967295
                        value_44 = int(value_43) & ((1 << 64) - 1)
                        value_45 = float(value_44)
                        value_46 = local_t2p_l16149_b10fc37d69_40
                        value_47 = 32
                        value_47 &= 63
                        if value_47 >= 64:
                            value_48 = 0
                        else:
                            value_48 = value_46 >> value_47
                        value_49 = int(value_48) & ((1 << 64) - 1)
                        value_50 = float(value_49)
                        value_51 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_45, value_50)
                        local_t2p_l16150_7a8c4624ff_51 = _roots.bind(_Cell(value_51))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = _roots.keep(local_t2p_l16150_7a8c4624ff_51)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_39ea0a973e(state, local_t2p_l16151_637d70d11c_0, local_t2p_l16152_fe2c615b11_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_39ea0a973e"
    with state._heap.frame(state, (local_t2p_l16151_637d70d11c_0, local_t2p_l16152_fe2c615b11_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l16152_fe2c615b11_1.get()
                if value_3:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_4 = local_t2p_l16151_637d70d11c_0.get()
                                value_5 = _roots.keep(state._native.identity(value_4, True))
                                value_6 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_5[0][0]), _Cell(value_5[0][1]), _Cell(value_5[0][2]), _Cell(value_5[0][3]), _Cell(value_5[0][4]), _Cell(value_5[0][5]), _Cell(value_5[0][6]), _Cell(value_5[0][7])])), _Cell(value_5[1]), _Cell(value_5[2]), _Cell(value_5[3]), _Cell(_Vector([_Cell(float(item)) for item in value_5[4]], len(value_5[4])))]))
                                local_t2p_l16153_4a0aa84851_6 = value_6
                                _roots.scopes[-1].append(local_t2p_l16153_4a0aa84851_6)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_8 = local_t2p_l16153_4a0aa84851_6
                                value_9 = value_8.cells[4].get()
                                local_t2p_l16154_572638148c_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_11 = local_t2p_l16153_4a0aa84851_6
                                value_12 = value_11.cells[0].get()
                                value_13 = value_12.cells[0].get()
                                value_14 = local_t2p_l16153_4a0aa84851_6
                                value_15 = value_14.cells[0].get()
                                value_16 = value_15.cells[1].get()
                                value_17 = local_t2p_l16153_4a0aa84851_6
                                value_18 = value_17.cells[0].get()
                                value_19 = value_18.cells[2].get()
                                value_20 = float(value_19)
                                value_21 = local_t2p_l16153_4a0aa84851_6
                                value_22 = value_21.cells[0].get()
                                value_23 = value_22.cells[3].get()
                                value_24 = local_t2p_l16153_4a0aa84851_6
                                value_25 = value_24.cells[0].get()
                                value_26 = value_25.cells[4].get()
                                value_27 = local_t2p_l16153_4a0aa84851_6
                                value_28 = value_27.cells[0].get()
                                value_29 = value_28.cells[5].get()
                                value_30 = local_t2p_l16153_4a0aa84851_6
                                value_31 = value_30.cells[0].get()
                                value_32 = value_31.cells[6].get()
                                value_33 = local_t2p_l16153_4a0aa84851_6
                                value_34 = value_33.cells[0].get()
                                value_35 = value_34.cells[7].get()
                                value_36 = local_t2p_l16153_4a0aa84851_6
                                value_37 = value_36.cells[1].get()
                                value_38 = float(value_37)
                                value_39 = local_t2p_l16153_4a0aa84851_6
                                value_40 = value_39.cells[2].get()
                                value_41 = value_40 & 4294967295
                                value_42 = int(value_41) & ((1 << 64) - 1)
                                value_43 = float(value_42)
                                value_44 = local_t2p_l16153_4a0aa84851_6
                                value_45 = value_44.cells[2].get()
                                value_46 = 32
                                value_46 &= 63
                                if value_46 >= 64:
                                    value_47 = 0
                                else:
                                    value_47 = value_45 >> value_46
                                value_48 = int(value_47) & ((1 << 64) - 1)
                                value_49 = float(value_48)
                                value_50 = local_t2p_l16153_4a0aa84851_6
                                value_51 = value_50.cells[3].get()
                                value_52 = value_51 & 4294967295
                                value_53 = int(value_52) & ((1 << 64) - 1)
                                value_54 = float(value_53)
                                value_55 = local_t2p_l16153_4a0aa84851_6
                                value_56 = value_55.cells[3].get()
                                value_57 = 32
                                value_57 &= 63
                                if value_57 >= 64:
                                    value_58 = 0
                                else:
                                    value_58 = value_56 >> value_57
                                value_59 = int(value_58) & ((1 << 64) - 1)
                                value_60 = float(value_59)
                                value_61 = local_t2p_l16154_572638148c_9
                                value_62 = Type_t2p_rt_host_filesystem_ts_HostPathIdenti_df21cb45c5(True, value_13, value_16, value_20, value_23, value_26, value_29, value_32, value_35, value_38, value_43, value_49, value_54, value_60, value_61)
                                local_t2p_l16155_053e0f0970_62 = _roots.bind(_Cell(value_62))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_64 = _roots.keep(local_t2p_l16155_053e0f0970_62)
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
                        value_66 = local_t2p_l16151_637d70d11c_0.get()
                        value_67 = _roots.keep(state._native.identity(value_66, False))
                        value_68 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_67[0][0]), _Cell(value_67[0][1]), _Cell(value_67[0][2]), _Cell(value_67[0][3]), _Cell(value_67[0][4]), _Cell(value_67[0][5]), _Cell(value_67[0][6]), _Cell(value_67[0][7])])), _Cell(value_67[1]), _Cell(value_67[2]), _Cell(value_67[3]), _Cell(_Vector([_Cell(float(item)) for item in value_67[4]], len(value_67[4])))]))
                        local_t2p_l16156_1a3a8473ff_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l16156_1a3a8473ff_68)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_70 = local_t2p_l16156_1a3a8473ff_68
                        value_71 = value_70.cells[4].get()
                        local_t2p_l16157_92ed9d0fea_71 = _roots.bind(_Cell(value_71))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_73 = local_t2p_l16156_1a3a8473ff_68
                        value_74 = value_73.cells[0].get()
                        value_75 = value_74.cells[0].get()
                        value_76 = local_t2p_l16156_1a3a8473ff_68
                        value_77 = value_76.cells[0].get()
                        value_78 = value_77.cells[1].get()
                        value_79 = local_t2p_l16156_1a3a8473ff_68
                        value_80 = value_79.cells[0].get()
                        value_81 = value_80.cells[2].get()
                        value_82 = float(value_81)
                        value_83 = local_t2p_l16156_1a3a8473ff_68
                        value_84 = value_83.cells[0].get()
                        value_85 = value_84.cells[3].get()
                        value_86 = local_t2p_l16156_1a3a8473ff_68
                        value_87 = value_86.cells[0].get()
                        value_88 = value_87.cells[4].get()
                        value_89 = local_t2p_l16156_1a3a8473ff_68
                        value_90 = value_89.cells[0].get()
                        value_91 = value_90.cells[5].get()
                        value_92 = local_t2p_l16156_1a3a8473ff_68
                        value_93 = value_92.cells[0].get()
                        value_94 = value_93.cells[6].get()
                        value_95 = local_t2p_l16156_1a3a8473ff_68
                        value_96 = value_95.cells[0].get()
                        value_97 = value_96.cells[7].get()
                        value_98 = local_t2p_l16156_1a3a8473ff_68
                        value_99 = value_98.cells[1].get()
                        value_100 = float(value_99)
                        value_101 = local_t2p_l16156_1a3a8473ff_68
                        value_102 = value_101.cells[2].get()
                        value_103 = value_102 & 4294967295
                        value_104 = int(value_103) & ((1 << 64) - 1)
                        value_105 = float(value_104)
                        value_106 = local_t2p_l16156_1a3a8473ff_68
                        value_107 = value_106.cells[2].get()
                        value_108 = 32
                        value_108 &= 63
                        if value_108 >= 64:
                            value_109 = 0
                        else:
                            value_109 = value_107 >> value_108
                        value_110 = int(value_109) & ((1 << 64) - 1)
                        value_111 = float(value_110)
                        value_112 = local_t2p_l16156_1a3a8473ff_68
                        value_113 = value_112.cells[3].get()
                        value_114 = value_113 & 4294967295
                        value_115 = int(value_114) & ((1 << 64) - 1)
                        value_116 = float(value_115)
                        value_117 = local_t2p_l16156_1a3a8473ff_68
                        value_118 = value_117.cells[3].get()
                        value_119 = 32
                        value_119 &= 63
                        if value_119 >= 64:
                            value_120 = 0
                        else:
                            value_120 = value_118 >> value_119
                        value_121 = int(value_120) & ((1 << 64) - 1)
                        value_122 = float(value_121)
                        value_123 = local_t2p_l16157_92ed9d0fea_71
                        value_124 = Type_t2p_rt_host_filesystem_ts_HostPathIdenti_df21cb45c5(True, value_75, value_78, value_82, value_85, value_88, value_91, value_94, value_97, value_100, value_105, value_111, value_116, value_122, value_123)
                        local_t2p_l16158_9de004d39b_124 = _roots.bind(_Cell(value_124))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_126 = _roots.keep(local_t2p_l16158_9de004d39b_124)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_919020cc94(state, local_t2p_l16159_2d6ff98e7f_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_919020cc94"
    with state._heap.frame(state, (local_t2p_l16159_2d6ff98e7f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l16159_2d6ff98e7f_0.get()
                        value_3 = _roots.keep(state._native.readlink(value_2))
                        value_4 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_3[0][0]), _Cell(value_3[0][1]), _Cell(value_3[0][2]), _Cell(value_3[0][3]), _Cell(value_3[0][4]), _Cell(value_3[0][5]), _Cell(value_3[0][6]), _Cell(value_3[0][7])])), _Cell(_Vector([_Cell(item) for item in value_3[1]], len(value_3[1])))]))
                        local_t2p_l16160_f432a29f32_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l16160_f432a29f32_4)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_6 = local_t2p_l16160_f432a29f32_4
                        value_7 = value_6.cells[1].get()
                        local_t2p_l16161_c967b988f3_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l16161_c967b988f3_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l16161_c967b988f3_7
                        value_10 = local_t2p_l16161_c967b988f3_7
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
                        local_t2p_l16162_2e17cdcf5e_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l16160_f432a29f32_4
                        value_19 = value_18.cells[0].get()
                        value_20 = value_19.cells[0].get()
                        value_21 = local_t2p_l16160_f432a29f32_4
                        value_22 = value_21.cells[0].get()
                        value_23 = value_22.cells[1].get()
                        value_24 = local_t2p_l16160_f432a29f32_4
                        value_25 = value_24.cells[0].get()
                        value_26 = value_25.cells[2].get()
                        value_27 = float(value_26)
                        value_28 = local_t2p_l16160_f432a29f32_4
                        value_29 = value_28.cells[0].get()
                        value_30 = value_29.cells[3].get()
                        value_31 = local_t2p_l16160_f432a29f32_4
                        value_32 = value_31.cells[0].get()
                        value_33 = value_32.cells[4].get()
                        value_34 = local_t2p_l16160_f432a29f32_4
                        value_35 = value_34.cells[0].get()
                        value_36 = value_35.cells[5].get()
                        value_37 = local_t2p_l16160_f432a29f32_4
                        value_38 = value_37.cells[0].get()
                        value_39 = value_38.cells[6].get()
                        value_40 = local_t2p_l16160_f432a29f32_4
                        value_41 = value_40.cells[0].get()
                        value_42 = value_41.cells[7].get()
                        value_43 = local_t2p_l16162_2e17cdcf5e_16
                        value_44 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(True, value_20, value_23, value_27, value_30, value_33, value_36, value_39, value_42, value_43)
                        local_t2p_l16163_3261505f3f_44 = _roots.bind(_Cell(value_44))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = _roots.keep(local_t2p_l16163_3261505f3f_44)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_cee233c00d(state, local_t2p_l16164_e4de3ea07f_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_cee233c00d"
    with state._heap.frame(state, (local_t2p_l16164_e4de3ea07f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l16164_e4de3ea07f_0.get()
                        value_3 = _roots.keep(state._native.fs_list_start(value_2))
                        if not value_3:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l16165_16ce05dcd8_3 = value_3
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_5 = local_t2p_l16165_16ce05dcd8_3
                        value_6 = value_5 & 4294967295
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = float(value_7)
                        value_9 = local_t2p_l16165_16ce05dcd8_3
                        value_10 = 32
                        value_10 &= 63
                        if value_10 >= 64:
                            value_11 = 0
                        else:
                            value_11 = value_9 >> value_10
                        value_12 = int(value_11) & ((1 << 64) - 1)
                        value_13 = float(value_12)
                        value_14 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_8, value_13)
                        local_t2p_l16166_af66c287f6_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l16166_af66c287f6_14)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_497f68fb05(state, local_t2p_l16167_8fc7d733f9_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_497f68fb05"
    with state._heap.frame(state, (local_t2p_l16167_8fc7d733f9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l16167_8fc7d733f9_0.get()
                        value_3 = _roots.keep(state._native.listdir(value_2))
                        value_4 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_3[0][0]), _Cell(value_3[0][1]), _Cell(value_3[0][2]), _Cell(value_3[0][3]), _Cell(value_3[0][4]), _Cell(value_3[0][5]), _Cell(value_3[0][6]), _Cell(value_3[0][7])])), _Cell(_Vector([_Cell(item) for item in value_3[1]], len(value_3[1])))]))
                        local_t2p_l16168_051bde2a7a_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l16168_051bde2a7a_4)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_6 = local_t2p_l16168_051bde2a7a_4
                        value_7 = value_6.cells[1].get()
                        local_t2p_l16169_2981396dad_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l16169_2981396dad_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l16169_2981396dad_7
                        value_10 = local_t2p_l16169_2981396dad_7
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
                        local_t2p_l16170_45ca3e75ec_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l16168_051bde2a7a_4
                        value_19 = value_18.cells[0].get()
                        value_20 = value_19.cells[0].get()
                        value_21 = local_t2p_l16168_051bde2a7a_4
                        value_22 = value_21.cells[0].get()
                        value_23 = value_22.cells[1].get()
                        value_24 = local_t2p_l16168_051bde2a7a_4
                        value_25 = value_24.cells[0].get()
                        value_26 = value_25.cells[2].get()
                        value_27 = float(value_26)
                        value_28 = local_t2p_l16168_051bde2a7a_4
                        value_29 = value_28.cells[0].get()
                        value_30 = value_29.cells[3].get()
                        value_31 = local_t2p_l16168_051bde2a7a_4
                        value_32 = value_31.cells[0].get()
                        value_33 = value_32.cells[4].get()
                        value_34 = local_t2p_l16168_051bde2a7a_4
                        value_35 = value_34.cells[0].get()
                        value_36 = value_35.cells[5].get()
                        value_37 = local_t2p_l16168_051bde2a7a_4
                        value_38 = value_37.cells[0].get()
                        value_39 = value_38.cells[6].get()
                        value_40 = local_t2p_l16168_051bde2a7a_4
                        value_41 = value_40.cells[0].get()
                        value_42 = value_41.cells[7].get()
                        value_43 = local_t2p_l16170_45ca3e75ec_16
                        value_44 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(True, value_20, value_23, value_27, value_30, value_33, value_36, value_39, value_42, value_43)
                        local_t2p_l16171_5c552d5c80_44 = _roots.bind(_Cell(value_44))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = _roots.keep(local_t2p_l16171_5c552d5c80_44)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_1525d05487(state, local_t2p_l16172_e5ee54c303_0, local_t2p_l16173_b69bdb468d_1):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_1525d05487"
    with state._heap.frame(state, (local_t2p_l16172_e5ee54c303_0, local_t2p_l16173_b69bdb468d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l16173_b69bdb468d_1.get()
                if value_3:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_4 = local_t2p_l16172_e5ee54c303_0.get()
                                value_5 = _roots.keep(state._native.fs_identity_start(value_4, True))
                                if not value_5:
                                    raise PortableFault(1, "t2p: invalid native filesystem request")
                                local_t2p_l16174_e137a2d3e4_5 = value_5
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_7 = local_t2p_l16174_e137a2d3e4_5
                                value_8 = value_7 & 4294967295
                                value_9 = int(value_8) & ((1 << 64) - 1)
                                value_10 = float(value_9)
                                value_11 = local_t2p_l16174_e137a2d3e4_5
                                value_12 = 32
                                value_12 &= 63
                                if value_12 >= 64:
                                    value_13 = 0
                                else:
                                    value_13 = value_11 >> value_12
                                value_14 = int(value_13) & ((1 << 64) - 1)
                                value_15 = float(value_14)
                                value_16 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_10, value_15)
                                local_t2p_l16175_cfff6cf803_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l16175_cfff6cf803_16)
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
                        value_20 = local_t2p_l16172_e5ee54c303_0.get()
                        value_21 = _roots.keep(state._native.fs_identity_start(value_20, False))
                        if not value_21:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        local_t2p_l16176_2b50b0da49_21 = value_21
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_23 = local_t2p_l16176_2b50b0da49_21
                        value_24 = value_23 & 4294967295
                        value_25 = int(value_24) & ((1 << 64) - 1)
                        value_26 = float(value_25)
                        value_27 = local_t2p_l16176_2b50b0da49_21
                        value_28 = 32
                        value_28 &= 63
                        if value_28 >= 64:
                            value_29 = 0
                        else:
                            value_29 = value_27 >> value_28
                        value_30 = int(value_29) & ((1 << 64) - 1)
                        value_31 = float(value_30)
                        value_32 = Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_26, value_31)
                        local_t2p_l16177_fd17cfd027_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l16177_fd17cfd027_32)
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

def fn_t2p_rt_host_filesystem_ts_hostFilesystem_42d89632ec(state, local_t2p_l16178_55cc28f646_0):
    "Generated function: fn_t2p_rt_host_filesystem_ts_hostFilesystem_42d89632ec"
    with state._heap.frame(state, (local_t2p_l16178_55cc28f646_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l16178_55cc28f646_0.get()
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
                value_7 = local_t2p_l16178_55cc28f646_0.get()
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
                        value_12 = local_t2p_l16178_55cc28f646_0.get()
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
                        value_17 = local_t2p_l16178_55cc28f646_0.get()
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
                        local_t2p_l16179_df006a38e9_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l16179_df006a38e9_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = local_t2p_l16179_df006a38e9_28
                        value_31 = value_30.cells[1].get()
                        value_32 = value_31.cells[4].get()
                        local_t2p_l16180_c04cc8a48b_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_34 = local_t2p_l16179_df006a38e9_28
                        value_35 = value_34.cells[0].get()
                        value_36 = local_t2p_l16179_df006a38e9_28
                        value_37 = value_36.cells[1].get()
                        value_38 = value_37.cells[0].get()
                        value_39 = value_38.cells[0].get()
                        value_40 = local_t2p_l16179_df006a38e9_28
                        value_41 = value_40.cells[1].get()
                        value_42 = value_41.cells[0].get()
                        value_43 = value_42.cells[1].get()
                        value_44 = local_t2p_l16179_df006a38e9_28
                        value_45 = value_44.cells[1].get()
                        value_46 = value_45.cells[0].get()
                        value_47 = value_46.cells[2].get()
                        value_48 = float(value_47)
                        value_49 = local_t2p_l16179_df006a38e9_28
                        value_50 = value_49.cells[1].get()
                        value_51 = value_50.cells[0].get()
                        value_52 = value_51.cells[3].get()
                        value_53 = local_t2p_l16179_df006a38e9_28
                        value_54 = value_53.cells[1].get()
                        value_55 = value_54.cells[0].get()
                        value_56 = value_55.cells[4].get()
                        value_57 = local_t2p_l16179_df006a38e9_28
                        value_58 = value_57.cells[1].get()
                        value_59 = value_58.cells[0].get()
                        value_60 = value_59.cells[5].get()
                        value_61 = local_t2p_l16179_df006a38e9_28
                        value_62 = value_61.cells[1].get()
                        value_63 = value_62.cells[0].get()
                        value_64 = value_63.cells[6].get()
                        value_65 = local_t2p_l16179_df006a38e9_28
                        value_66 = value_65.cells[1].get()
                        value_67 = value_66.cells[0].get()
                        value_68 = value_67.cells[7].get()
                        value_69 = local_t2p_l16179_df006a38e9_28
                        value_70 = value_69.cells[1].get()
                        value_71 = value_70.cells[1].get()
                        value_72 = float(value_71)
                        value_73 = local_t2p_l16179_df006a38e9_28
                        value_74 = value_73.cells[1].get()
                        value_75 = value_74.cells[2].get()
                        value_76 = value_75 & 4294967295
                        value_77 = int(value_76) & ((1 << 64) - 1)
                        value_78 = float(value_77)
                        value_79 = local_t2p_l16179_df006a38e9_28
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
                        value_86 = local_t2p_l16179_df006a38e9_28
                        value_87 = value_86.cells[1].get()
                        value_88 = value_87.cells[3].get()
                        value_89 = value_88 & 4294967295
                        value_90 = int(value_89) & ((1 << 64) - 1)
                        value_91 = float(value_90)
                        value_92 = local_t2p_l16179_df006a38e9_28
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
                        value_99 = local_t2p_l16180_c04cc8a48b_32
                        value_100 = Type_t2p_rt_host_filesystem_ts_HostPathIdenti_df21cb45c5(value_35, value_39, value_43, value_48, value_52, value_56, value_60, value_64, value_68, value_72, value_78, value_85, value_91, value_98, value_99)
                        local_t2p_l16181_2e57d892ce_100 = _roots.bind(_Cell(value_100))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = _roots.keep(local_t2p_l16181_2e57d892ce_100)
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
