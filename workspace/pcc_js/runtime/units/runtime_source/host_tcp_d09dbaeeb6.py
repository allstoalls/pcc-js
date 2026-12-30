# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_host_tcp_ts_hostTcpConnect_706____1ff09a313e = False
def fn_t2p_rt_host_tcp_ts_hostTcpConnect_706____1ff09a313e(state, local_t2p_l0_f2d30b3280_0):
    "Generated function: fn_t2p_rt_host_tcp_ts_hostTcpConnect_706____1ff09a313e"
    global _linked_fn_t2p_rt_host_tcp_ts_hostTcpConnect_706____1ff09a313e, unit_767dd32693a4
    if not _linked_fn_t2p_rt_host_tcp_ts_hostTcpConnect_706____1ff09a313e:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_host_tcp_ts_hostTcpConnect_706____1ff09a313e = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l0_f2d30b3280_0.get()
                        value_3 = value_2
                        if math.isnan(value_3):
                            value_3 = 0
                        elif math.isinf(value_3):
                            value_3 = ((1 << 32) - 1) if value_3 > 0 else 0
                        else:
                            value_3 = int(value_3)
                        value_4 = int(value_3) & ((1 << 32) - 1)
                        value_5 = _roots.keep(state._native.tcp.perform("Connect", value_4, b''))
                        value_6 = _roots.keep(_Tuple([_Cell(value_5[0][0]), _Cell(value_5[0][1]), _Cell(value_5[0][2]), _Cell(value_5[0][3]), _Cell(value_5[0][4]), _Cell(value_5[0][5]), _Cell(value_5[0][6]), _Cell(value_5[0][7])]))
                        local_t2p_l1_135d58562b_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l1_135d58562b_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l1_135d58562b_6
                        value_9 = value_8.cells[0].get()
                        value_10 = local_t2p_l1_135d58562b_6
                        value_11 = value_10.cells[1].get()
                        value_12 = local_t2p_l1_135d58562b_6
                        value_13 = value_12.cells[2].get()
                        value_14 = float(value_13)
                        value_15 = local_t2p_l1_135d58562b_6
                        value_16 = value_15.cells[3].get()
                        value_17 = local_t2p_l1_135d58562b_6
                        value_18 = value_17.cells[4].get()
                        value_19 = local_t2p_l1_135d58562b_6
                        value_20 = value_19.cells[5].get()
                        value_21 = local_t2p_l1_135d58562b_6
                        value_22 = value_21.cells[6].get()
                        value_23 = local_t2p_l1_135d58562b_6
                        value_24 = value_23.cells[7].get()
                        value_25 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_9, value_11, value_14, value_16, value_18, value_20, value_22, value_24)
                        local_t2p_l2_2f5406a576_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l2_2f5406a576_25)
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

_linked_fn_t2p_rt_host_tcp_ts_hostTcpConnectTls_963_30954582b8 = False
def fn_t2p_rt_host_tcp_ts_hostTcpConnectTls_963_30954582b8(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1):
    "Generated function: fn_t2p_rt_host_tcp_ts_hostTcpConnectTls_963_30954582b8"
    global _linked_fn_t2p_rt_host_tcp_ts_hostTcpConnectTls_963_30954582b8, unit_767dd32693a4
    if not _linked_fn_t2p_rt_host_tcp_ts_hostTcpConnectTls_963_30954582b8:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_host_tcp_ts_hostTcpConnectTls_963_30954582b8 = True
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l3_4724bf89c3_0.get()
                        value_4 = value_3
                        if math.isnan(value_4):
                            value_4 = 0
                        elif math.isinf(value_4):
                            value_4 = ((1 << 32) - 1) if value_4 > 0 else 0
                        else:
                            value_4 = int(value_4)
                        value_5 = int(value_4) & ((1 << 32) - 1)
                        value_6 = local_t2p_l4_683efe3e44_1.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_7 = value_6.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l4_683efe3e44_1.get()
                        _stmt_stack[-1].append(value_8)
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = len(value_9.cells)
                        value_11 = int(value_10) & ((1 << 64) - 1)
                        value_12 = float(value_11)
                        value_13 = value_12
                        if math.isnan(value_13):
                            value_13 = 0
                        elif math.isinf(value_13):
                            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                        else:
                            value_13 = int(value_13)
                        value_14 = int(value_13) & ((1 << 64) - 1)
                        if 0 < 0 or value_14 < 0 or 0 > len(value_7.cells) or value_14 > len(value_7.cells) - 0:
                            raise PortableFault(1, "t2p: invalid TLS server name range")
                        value_15 = _roots.keep([])
                        for value_16 in range(0, 0 + value_14):
                            value_17 = _roots.keep(value_7.cells[value_16].get())
                            if not (0 <= value_17 <= 255) or value_17 % 1 != 0:
                                raise PortableFault(1, "t2p: invalid TLS server name range")
                            value_15.append(_Cell(int(value_17)))
                        value_18 = _roots.keep(_Vector(value_15, len(value_15)))
                        value_19 = _roots.keep(bytes(cell.get() for cell in value_18.cells))
                        value_20 = _roots.keep(state._native.tcp.perform("ConnectTls", value_5, value_19))
                        value_21 = _roots.keep(_Tuple([_Cell(value_20[0][0]), _Cell(value_20[0][1]), _Cell(value_20[0][2]), _Cell(value_20[0][3]), _Cell(value_20[0][4]), _Cell(value_20[0][5]), _Cell(value_20[0][6]), _Cell(value_20[0][7])]))
                        local_t2p_l5_b0cb50bf84_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_23 = local_t2p_l5_b0cb50bf84_21
                        value_24 = value_23.cells[0].get()
                        value_25 = local_t2p_l5_b0cb50bf84_21
                        value_26 = value_25.cells[1].get()
                        value_27 = local_t2p_l5_b0cb50bf84_21
                        value_28 = value_27.cells[2].get()
                        value_29 = float(value_28)
                        value_30 = local_t2p_l5_b0cb50bf84_21
                        value_31 = value_30.cells[3].get()
                        value_32 = local_t2p_l5_b0cb50bf84_21
                        value_33 = value_32.cells[4].get()
                        value_34 = local_t2p_l5_b0cb50bf84_21
                        value_35 = value_34.cells[5].get()
                        value_36 = local_t2p_l5_b0cb50bf84_21
                        value_37 = value_36.cells[6].get()
                        value_38 = local_t2p_l5_b0cb50bf84_21
                        value_39 = value_38.cells[7].get()
                        value_40 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_24, value_26, value_29, value_31, value_33, value_35, value_37, value_39)
                        local_t2p_l6_67104717c4_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l6_67104717c4_40)
                    value_43 = value_42
                _roots.operands[0].append(value_43)
                return value_43
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_host_tcp_ts_hostTcpSend_1102____e74f3d2b8d = False
def fn_t2p_rt_host_tcp_ts_hostTcpSend_1102____e74f3d2b8d(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1):
    "Generated function: fn_t2p_rt_host_tcp_ts_hostTcpSend_1102____e74f3d2b8d"
    global _linked_fn_t2p_rt_host_tcp_ts_hostTcpSend_1102____e74f3d2b8d, unit_767dd32693a4
    if not _linked_fn_t2p_rt_host_tcp_ts_hostTcpSend_1102____e74f3d2b8d:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_host_tcp_ts_hostTcpSend_1102____e74f3d2b8d = True
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l7_cf2c831fd4_0.get()
                        value_4 = value_3
                        if math.isnan(value_4):
                            value_4 = 0
                        elif math.isinf(value_4):
                            value_4 = ((1 << 32) - 1) if value_4 > 0 else 0
                        else:
                            value_4 = int(value_4)
                        value_5 = int(value_4) & ((1 << 32) - 1)
                        value_6 = local_t2p_l8_73d7c64049_1.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_7 = value_6.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l8_73d7c64049_1.get()
                        _stmt_stack[-1].append(value_8)
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = len(value_9.cells)
                        value_11 = int(value_10) & ((1 << 64) - 1)
                        value_12 = float(value_11)
                        value_13 = value_12
                        if math.isnan(value_13):
                            value_13 = 0
                        elif math.isinf(value_13):
                            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                        else:
                            value_13 = int(value_13)
                        value_14 = int(value_13) & ((1 << 64) - 1)
                        if 0 < 0 or value_14 < 0 or 0 > len(value_7.cells) or value_14 > len(value_7.cells) - 0:
                            raise PortableFault(1, "t2p: invalid TCP byte range")
                        value_15 = _roots.keep([])
                        for value_16 in range(0, 0 + value_14):
                            value_17 = _roots.keep(value_7.cells[value_16].get())
                            if not (0 <= value_17 <= 255) or value_17 % 1 != 0:
                                raise PortableFault(1, "t2p: invalid TCP byte range")
                            value_15.append(_Cell(int(value_17)))
                        value_18 = _roots.keep(_Vector(value_15, len(value_15)))
                        value_19 = _roots.keep(bytes(cell.get() for cell in value_18.cells))
                        value_20 = _roots.keep(state._native.tcp.perform("Send", value_5, value_19))
                        value_21 = _roots.keep(_Tuple([_Cell(value_20[0][0]), _Cell(value_20[0][1]), _Cell(value_20[0][2]), _Cell(value_20[0][3]), _Cell(value_20[0][4]), _Cell(value_20[0][5]), _Cell(value_20[0][6]), _Cell(value_20[0][7])]))
                        local_t2p_l9_48b1474cb7_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_23 = local_t2p_l9_48b1474cb7_21
                        value_24 = value_23.cells[0].get()
                        value_25 = local_t2p_l9_48b1474cb7_21
                        value_26 = value_25.cells[1].get()
                        value_27 = local_t2p_l9_48b1474cb7_21
                        value_28 = value_27.cells[2].get()
                        value_29 = float(value_28)
                        value_30 = local_t2p_l9_48b1474cb7_21
                        value_31 = value_30.cells[3].get()
                        value_32 = local_t2p_l9_48b1474cb7_21
                        value_33 = value_32.cells[4].get()
                        value_34 = local_t2p_l9_48b1474cb7_21
                        value_35 = value_34.cells[5].get()
                        value_36 = local_t2p_l9_48b1474cb7_21
                        value_37 = value_36.cells[6].get()
                        value_38 = local_t2p_l9_48b1474cb7_21
                        value_39 = value_38.cells[7].get()
                        value_40 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_24, value_26, value_29, value_31, value_33, value_35, value_37, value_39)
                        local_t2p_l10_bfb1783f2d_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l10_bfb1783f2d_40)
                    value_43 = value_42
                _roots.operands[0].append(value_43)
                return value_43
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_host_tcp_ts_hostTcpReceive_1230___51eaa13bd9 = False
def fn_t2p_rt_host_tcp_ts_hostTcpReceive_1230___51eaa13bd9(state, local_t2p_l11_3de17e38ad_0):
    "Generated function: fn_t2p_rt_host_tcp_ts_hostTcpReceive_1230___51eaa13bd9"
    global _linked_fn_t2p_rt_host_tcp_ts_hostTcpReceive_1230___51eaa13bd9, unit_767dd32693a4
    if not _linked_fn_t2p_rt_host_tcp_ts_hostTcpReceive_1230___51eaa13bd9:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_host_tcp_ts_hostTcpReceive_1230___51eaa13bd9 = True
    with state._heap.frame(state, (local_t2p_l11_3de17e38ad_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l11_3de17e38ad_0.get()
                        value_3 = value_2
                        if math.isnan(value_3):
                            value_3 = 0
                        elif math.isinf(value_3):
                            value_3 = ((1 << 32) - 1) if value_3 > 0 else 0
                        else:
                            value_3 = int(value_3)
                        value_4 = int(value_3) & ((1 << 32) - 1)
                        value_5 = _roots.keep(state._native.tcp.perform("Receive", value_4, b''))
                        value_6 = _roots.keep(_Tuple([_Cell(_Tuple([_Cell(value_5[0][0]), _Cell(value_5[0][1]), _Cell(value_5[0][2]), _Cell(value_5[0][3]), _Cell(value_5[0][4]), _Cell(value_5[0][5]), _Cell(value_5[0][6]), _Cell(value_5[0][7])])), _Cell(_Vector([_Cell(item) for item in value_5[1]], len(value_5[1])))]))
                        local_t2p_l12_ce5cecb714_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l12_ce5cecb714_6
                        value_9 = value_8.cells[1].get()
                        local_t2p_l13_7c5e0b83ce_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l13_7c5e0b83ce_9
                        value_12 = local_t2p_l13_7c5e0b83ce_9
                        value_13 = len(value_12.cells)
                        value_14 = int(value_13) & ((1 << 64) - 1)
                        if 0 < 0 or value_14 < 0 or 0 > len(value_11.cells) or value_14 > len(value_11.cells) - 0:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_15 = _roots.keep([])
                        for value_16 in range(0, 0 + value_14):
                            value_17 = _roots.keep(value_11.cells[value_16].get())
                            if not (0 <= value_17 <= 255) or value_17 % 1 != 0:
                                raise PortableFault(1, "t2p: invalid native filesystem request")
                            value_15.append(_Cell(float(value_17)))
                        value_18 = _roots.keep(_Vector(value_15, len(value_15)))
                        local_t2p_l14_1e0578a88a_18 = _roots.bind(_Cell(value_18))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l12_ce5cecb714_6
                        value_21 = value_20.cells[0].get()
                        value_22 = value_21.cells[0].get()
                        value_23 = local_t2p_l12_ce5cecb714_6
                        value_24 = value_23.cells[0].get()
                        value_25 = value_24.cells[1].get()
                        value_26 = local_t2p_l12_ce5cecb714_6
                        value_27 = value_26.cells[0].get()
                        value_28 = value_27.cells[2].get()
                        value_29 = float(value_28)
                        value_30 = local_t2p_l12_ce5cecb714_6
                        value_31 = value_30.cells[0].get()
                        value_32 = value_31.cells[3].get()
                        value_33 = local_t2p_l12_ce5cecb714_6
                        value_34 = value_33.cells[0].get()
                        value_35 = value_34.cells[4].get()
                        value_36 = local_t2p_l12_ce5cecb714_6
                        value_37 = value_36.cells[0].get()
                        value_38 = value_37.cells[5].get()
                        value_39 = local_t2p_l12_ce5cecb714_6
                        value_40 = value_39.cells[0].get()
                        value_41 = value_40.cells[6].get()
                        value_42 = local_t2p_l12_ce5cecb714_6
                        value_43 = value_42.cells[0].get()
                        value_44 = value_43.cells[7].get()
                        value_45 = local_t2p_l14_1e0578a88a_18
                        value_46 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(True, value_22, value_25, value_29, value_32, value_35, value_38, value_41, value_44, value_45)
                        local_t2p_l15_c11a0aeb31_46 = _roots.bind(_Cell(value_46))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = _roots.keep(local_t2p_l15_c11a0aeb31_46)
                    value_49 = value_48
                _roots.operands[0].append(value_49)
                return value_49
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_host_tcp_ts_hostTcpClose_1334____32bbed064d = False
def fn_t2p_rt_host_tcp_ts_hostTcpClose_1334____32bbed064d(state, local_t2p_l16_0ee134e0ea_0):
    "Generated function: fn_t2p_rt_host_tcp_ts_hostTcpClose_1334____32bbed064d"
    global _linked_fn_t2p_rt_host_tcp_ts_hostTcpClose_1334____32bbed064d, unit_767dd32693a4
    if not _linked_fn_t2p_rt_host_tcp_ts_hostTcpClose_1334____32bbed064d:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_host_tcp_ts_hostTcpClose_1334____32bbed064d = True
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l16_0ee134e0ea_0.get()
                        value_3 = value_2
                        if math.isnan(value_3):
                            value_3 = 0
                        elif math.isinf(value_3):
                            value_3 = ((1 << 32) - 1) if value_3 > 0 else 0
                        else:
                            value_3 = int(value_3)
                        value_4 = int(value_3) & ((1 << 32) - 1)
                        value_5 = _roots.keep(state._native.tcp.perform("Close", value_4, b''))
                        value_6 = _roots.keep(_Tuple([_Cell(value_5[0][0]), _Cell(value_5[0][1]), _Cell(value_5[0][2]), _Cell(value_5[0][3]), _Cell(value_5[0][4]), _Cell(value_5[0][5]), _Cell(value_5[0][6]), _Cell(value_5[0][7])]))
                        local_t2p_l17_abcbcd630c_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l17_abcbcd630c_6
                        value_9 = value_8.cells[0].get()
                        value_10 = local_t2p_l17_abcbcd630c_6
                        value_11 = value_10.cells[1].get()
                        value_12 = local_t2p_l17_abcbcd630c_6
                        value_13 = value_12.cells[2].get()
                        value_14 = float(value_13)
                        value_15 = local_t2p_l17_abcbcd630c_6
                        value_16 = value_15.cells[3].get()
                        value_17 = local_t2p_l17_abcbcd630c_6
                        value_18 = value_17.cells[4].get()
                        value_19 = local_t2p_l17_abcbcd630c_6
                        value_20 = value_19.cells[5].get()
                        value_21 = local_t2p_l17_abcbcd630c_6
                        value_22 = value_21.cells[6].get()
                        value_23 = local_t2p_l17_abcbcd630c_6
                        value_24 = value_23.cells[7].get()
                        value_25 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_9, value_11, value_14, value_16, value_18, value_20, value_22, value_24)
                        local_t2p_l18_8601e4b9fd_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l18_8601e4b9fd_25)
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

_linked_fn_t2p_rt_host_tcp_ts_hostTcpListen_2241____cee86b3505 = False
def fn_t2p_rt_host_tcp_ts_hostTcpListen_2241____cee86b3505(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1):
    "Generated function: fn_t2p_rt_host_tcp_ts_hostTcpListen_2241____cee86b3505"
    global _linked_fn_t2p_rt_host_tcp_ts_hostTcpListen_2241____cee86b3505, unit_767dd32693a4
    if not _linked_fn_t2p_rt_host_tcp_ts_hostTcpListen_2241____cee86b3505:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_host_tcp_ts_hostTcpListen_2241____cee86b3505 = True
    with state._heap.frame(state, (local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l19_4c1a73dcb3_0.get()
                        value_4 = value_3
                        if math.isnan(value_4):
                            value_4 = 0
                        elif math.isinf(value_4):
                            value_4 = ((1 << 32) - 1) if value_4 > 0 else 0
                        else:
                            value_4 = int(value_4)
                        value_5 = int(value_4) & ((1 << 32) - 1)
                        value_6 = local_t2p_l20_414de710bd_1.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_7 = value_6.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l20_414de710bd_1.get()
                        _stmt_stack[-1].append(value_8)
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = len(value_9.cells)
                        value_11 = int(value_10) & ((1 << 64) - 1)
                        value_12 = float(value_11)
                        value_13 = value_12
                        if math.isnan(value_13):
                            value_13 = 0
                        elif math.isinf(value_13):
                            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                        else:
                            value_13 = int(value_13)
                        value_14 = int(value_13) & ((1 << 64) - 1)
                        if 0 < 0 or value_14 < 0 or 0 > len(value_7.cells) or value_14 > len(value_7.cells) - 0:
                            raise PortableFault(1, "t2p: invalid TCP byte range")
                        value_15 = _roots.keep([])
                        for value_16 in range(0, 0 + value_14):
                            value_17 = _roots.keep(value_7.cells[value_16].get())
                            if not (0 <= value_17 <= 255) or value_17 % 1 != 0:
                                raise PortableFault(1, "t2p: invalid TCP byte range")
                            value_15.append(_Cell(int(value_17)))
                        value_18 = _roots.keep(_Vector(value_15, len(value_15)))
                        value_19 = _roots.keep(bytes(cell.get() for cell in value_18.cells))
                        value_20 = _roots.keep(state._native.tcp.perform("Listen", value_5, value_19))
                        value_21 = _roots.keep(_Tuple([_Cell(value_20[0][0]), _Cell(value_20[0][1]), _Cell(value_20[0][2]), _Cell(value_20[0][3]), _Cell(value_20[0][4]), _Cell(value_20[0][5]), _Cell(value_20[0][6]), _Cell(value_20[0][7])]))
                        local_t2p_l21_5df930dc86_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l21_5df930dc86_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_23 = local_t2p_l21_5df930dc86_21
                        value_24 = value_23.cells[0].get()
                        value_25 = local_t2p_l21_5df930dc86_21
                        value_26 = value_25.cells[1].get()
                        value_27 = local_t2p_l21_5df930dc86_21
                        value_28 = value_27.cells[2].get()
                        value_29 = float(value_28)
                        value_30 = local_t2p_l21_5df930dc86_21
                        value_31 = value_30.cells[3].get()
                        value_32 = local_t2p_l21_5df930dc86_21
                        value_33 = value_32.cells[4].get()
                        value_34 = local_t2p_l21_5df930dc86_21
                        value_35 = value_34.cells[5].get()
                        value_36 = local_t2p_l21_5df930dc86_21
                        value_37 = value_36.cells[6].get()
                        value_38 = local_t2p_l21_5df930dc86_21
                        value_39 = value_38.cells[7].get()
                        value_40 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_24, value_26, value_29, value_31, value_33, value_35, value_37, value_39)
                        local_t2p_l22_ac72df1520_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l22_ac72df1520_40)
                    value_43 = value_42
                _roots.operands[0].append(value_43)
                return value_43
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_host_tcp_ts_hostTcpWatch_2445____f20ea6d669 = False
def fn_t2p_rt_host_tcp_ts_hostTcpWatch_2445____f20ea6d669(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1):
    "Generated function: fn_t2p_rt_host_tcp_ts_hostTcpWatch_2445____f20ea6d669"
    global _linked_fn_t2p_rt_host_tcp_ts_hostTcpWatch_2445____f20ea6d669, unit_767dd32693a4
    if not _linked_fn_t2p_rt_host_tcp_ts_hostTcpWatch_2445____f20ea6d669:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_host_tcp_ts_hostTcpWatch_2445____f20ea6d669 = True
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l23_70c7383ef8_0.get()
                        value_4 = value_3
                        if math.isnan(value_4):
                            value_4 = 0
                        elif math.isinf(value_4):
                            value_4 = ((1 << 32) - 1) if value_4 > 0 else 0
                        else:
                            value_4 = int(value_4)
                        value_5 = int(value_4) & ((1 << 32) - 1)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = local_t2p_l24_80c640f929_1.get()
                                value_7 = _Cell(value_6)
                                value_8 = _Vector([value_7], 1)
                                local_t2p_l25_e68f9c066f_8 = _roots.bind(_Cell(value_8))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_10 = _roots.keep(local_t2p_l25_e68f9c066f_8)
                            value_11 = value_10
                        if value_11 is None:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_12 = value_11.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = 1.0
                        if math.isnan(value_13):
                            value_13 = 0
                        elif math.isinf(value_13):
                            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                        else:
                            value_13 = int(value_13)
                        value_14 = int(value_13) & ((1 << 64) - 1)
                        if 0 < 0 or value_14 < 0 or 0 > len(value_12.cells) or value_14 > len(value_12.cells) - 0:
                            raise PortableFault(1, "t2p: invalid TCP byte range")
                        value_15 = _roots.keep([])
                        for value_16 in range(0, 0 + value_14):
                            value_17 = _roots.keep(value_12.cells[value_16].get())
                            if not (0 <= value_17 <= 255) or value_17 % 1 != 0:
                                raise PortableFault(1, "t2p: invalid TCP byte range")
                            value_15.append(_Cell(int(value_17)))
                        value_18 = _roots.keep(_Vector(value_15, len(value_15)))
                        value_19 = _roots.keep(bytes(cell.get() for cell in value_18.cells))
                        value_20 = _roots.keep(state._native.tcp.perform("Watch", value_5, value_19))
                        value_21 = _roots.keep(_Tuple([_Cell(value_20[0][0]), _Cell(value_20[0][1]), _Cell(value_20[0][2]), _Cell(value_20[0][3]), _Cell(value_20[0][4]), _Cell(value_20[0][5]), _Cell(value_20[0][6]), _Cell(value_20[0][7])]))
                        local_t2p_l26_3953cfda15_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l26_3953cfda15_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_23 = local_t2p_l26_3953cfda15_21
                        value_24 = value_23.cells[0].get()
                        value_25 = local_t2p_l26_3953cfda15_21
                        value_26 = value_25.cells[1].get()
                        value_27 = local_t2p_l26_3953cfda15_21
                        value_28 = value_27.cells[2].get()
                        value_29 = float(value_28)
                        value_30 = local_t2p_l26_3953cfda15_21
                        value_31 = value_30.cells[3].get()
                        value_32 = local_t2p_l26_3953cfda15_21
                        value_33 = value_32.cells[4].get()
                        value_34 = local_t2p_l26_3953cfda15_21
                        value_35 = value_34.cells[5].get()
                        value_36 = local_t2p_l26_3953cfda15_21
                        value_37 = value_36.cells[6].get()
                        value_38 = local_t2p_l26_3953cfda15_21
                        value_39 = value_38.cells[7].get()
                        value_40 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_24, value_26, value_29, value_31, value_33, value_35, value_37, value_39)
                        local_t2p_l27_bbe1d21ecf_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l27_bbe1d21ecf_40)
                    value_43 = value_42
                _roots.operands[0].append(value_43)
                return value_43
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_host_tcp_ts_hostTcpAccept_2562____73d8fcb46c = False
def fn_t2p_rt_host_tcp_ts_hostTcpAccept_2562____73d8fcb46c(state, local_t2p_l28_fa5f01525c_0):
    "Generated function: fn_t2p_rt_host_tcp_ts_hostTcpAccept_2562____73d8fcb46c"
    global _linked_fn_t2p_rt_host_tcp_ts_hostTcpAccept_2562____73d8fcb46c, unit_767dd32693a4
    if not _linked_fn_t2p_rt_host_tcp_ts_hostTcpAccept_2562____73d8fcb46c:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_host_tcp_ts_hostTcpAccept_2562____73d8fcb46c = True
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l28_fa5f01525c_0.get()
                        value_3 = value_2
                        if math.isnan(value_3):
                            value_3 = 0
                        elif math.isinf(value_3):
                            value_3 = ((1 << 32) - 1) if value_3 > 0 else 0
                        else:
                            value_3 = int(value_3)
                        value_4 = int(value_3) & ((1 << 32) - 1)
                        value_5 = _roots.keep(state._native.tcp.perform("Accept", value_4, b''))
                        value_6 = _roots.keep(_Tuple([_Cell(value_5[0][0]), _Cell(value_5[0][1]), _Cell(value_5[0][2]), _Cell(value_5[0][3]), _Cell(value_5[0][4]), _Cell(value_5[0][5]), _Cell(value_5[0][6]), _Cell(value_5[0][7])]))
                        local_t2p_l29_4c5d1997b2_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l29_4c5d1997b2_6
                        value_9 = value_8.cells[0].get()
                        value_10 = local_t2p_l29_4c5d1997b2_6
                        value_11 = value_10.cells[1].get()
                        value_12 = local_t2p_l29_4c5d1997b2_6
                        value_13 = value_12.cells[2].get()
                        value_14 = float(value_13)
                        value_15 = local_t2p_l29_4c5d1997b2_6
                        value_16 = value_15.cells[3].get()
                        value_17 = local_t2p_l29_4c5d1997b2_6
                        value_18 = value_17.cells[4].get()
                        value_19 = local_t2p_l29_4c5d1997b2_6
                        value_20 = value_19.cells[5].get()
                        value_21 = local_t2p_l29_4c5d1997b2_6
                        value_22 = value_21.cells[6].get()
                        value_23 = local_t2p_l29_4c5d1997b2_6
                        value_24 = value_23.cells[7].get()
                        value_25 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_9, value_11, value_14, value_16, value_18, value_20, value_22, value_24)
                        local_t2p_l30_f4b3324412_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l30_f4b3324412_25)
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

_linked_fn_t2p_rt_host_tcp_ts_hostTcpAdopt_2660____be265e538a = False
def fn_t2p_rt_host_tcp_ts_hostTcpAdopt_2660____be265e538a(state, local_t2p_l31_c45a39a612_0):
    "Generated function: fn_t2p_rt_host_tcp_ts_hostTcpAdopt_2660____be265e538a"
    global _linked_fn_t2p_rt_host_tcp_ts_hostTcpAdopt_2660____be265e538a, unit_767dd32693a4
    if not _linked_fn_t2p_rt_host_tcp_ts_hostTcpAdopt_2660____be265e538a:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_host_tcp_ts_hostTcpAdopt_2660____be265e538a = True
    with state._heap.frame(state, (local_t2p_l31_c45a39a612_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l31_c45a39a612_0.get()
                        value_3 = value_2
                        if math.isnan(value_3):
                            value_3 = 0
                        elif math.isinf(value_3):
                            value_3 = ((1 << 32) - 1) if value_3 > 0 else 0
                        else:
                            value_3 = int(value_3)
                        value_4 = int(value_3) & ((1 << 32) - 1)
                        value_5 = _roots.keep(state._native.tcp.perform("Adopt", value_4, b''))
                        value_6 = _roots.keep(_Tuple([_Cell(value_5[0][0]), _Cell(value_5[0][1]), _Cell(value_5[0][2]), _Cell(value_5[0][3]), _Cell(value_5[0][4]), _Cell(value_5[0][5]), _Cell(value_5[0][6]), _Cell(value_5[0][7])]))
                        local_t2p_l32_adacdc6612_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l32_adacdc6612_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l32_adacdc6612_6
                        value_9 = value_8.cells[0].get()
                        value_10 = local_t2p_l32_adacdc6612_6
                        value_11 = value_10.cells[1].get()
                        value_12 = local_t2p_l32_adacdc6612_6
                        value_13 = value_12.cells[2].get()
                        value_14 = float(value_13)
                        value_15 = local_t2p_l32_adacdc6612_6
                        value_16 = value_15.cells[3].get()
                        value_17 = local_t2p_l32_adacdc6612_6
                        value_18 = value_17.cells[4].get()
                        value_19 = local_t2p_l32_adacdc6612_6
                        value_20 = value_19.cells[5].get()
                        value_21 = local_t2p_l32_adacdc6612_6
                        value_22 = value_21.cells[6].get()
                        value_23 = local_t2p_l32_adacdc6612_6
                        value_24 = value_23.cells[7].get()
                        value_25 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_9, value_11, value_14, value_16, value_18, value_20, value_22, value_24)
                        local_t2p_l33_2273933e52_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l33_2273933e52_25)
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

_linked_fn_t2p_rt_host_tcp_ts_hostTcpShutdown_2770__c5301b8ed1 = False
def fn_t2p_rt_host_tcp_ts_hostTcpShutdown_2770__c5301b8ed1(state, local_t2p_l34_ff37ecc8ca_0):
    "Generated function: fn_t2p_rt_host_tcp_ts_hostTcpShutdown_2770__c5301b8ed1"
    global _linked_fn_t2p_rt_host_tcp_ts_hostTcpShutdown_2770__c5301b8ed1, unit_767dd32693a4
    if not _linked_fn_t2p_rt_host_tcp_ts_hostTcpShutdown_2770__c5301b8ed1:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_host_tcp_ts_hostTcpShutdown_2770__c5301b8ed1 = True
    with state._heap.frame(state, (local_t2p_l34_ff37ecc8ca_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l34_ff37ecc8ca_0.get()
                        value_3 = value_2
                        if math.isnan(value_3):
                            value_3 = 0
                        elif math.isinf(value_3):
                            value_3 = ((1 << 32) - 1) if value_3 > 0 else 0
                        else:
                            value_3 = int(value_3)
                        value_4 = int(value_3) & ((1 << 32) - 1)
                        value_5 = _roots.keep(state._native.tcp.perform("Shutdown", value_4, b''))
                        value_6 = _roots.keep(_Tuple([_Cell(value_5[0][0]), _Cell(value_5[0][1]), _Cell(value_5[0][2]), _Cell(value_5[0][3]), _Cell(value_5[0][4]), _Cell(value_5[0][5]), _Cell(value_5[0][6]), _Cell(value_5[0][7])]))
                        local_t2p_l35_b2aa569bbd_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l35_b2aa569bbd_6
                        value_9 = value_8.cells[0].get()
                        value_10 = local_t2p_l35_b2aa569bbd_6
                        value_11 = value_10.cells[1].get()
                        value_12 = local_t2p_l35_b2aa569bbd_6
                        value_13 = value_12.cells[2].get()
                        value_14 = float(value_13)
                        value_15 = local_t2p_l35_b2aa569bbd_6
                        value_16 = value_15.cells[3].get()
                        value_17 = local_t2p_l35_b2aa569bbd_6
                        value_18 = value_17.cells[4].get()
                        value_19 = local_t2p_l35_b2aa569bbd_6
                        value_20 = value_19.cells[5].get()
                        value_21 = local_t2p_l35_b2aa569bbd_6
                        value_22 = value_21.cells[6].get()
                        value_23 = local_t2p_l35_b2aa569bbd_6
                        value_24 = value_23.cells[7].get()
                        value_25 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_9, value_11, value_14, value_16, value_18, value_20, value_22, value_24)
                        local_t2p_l36_817f2a98e4_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l36_817f2a98e4_25)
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

_linked_fn_t2p_rt_host_tcp_ts_hostTcpLocalAddress_2_13845ef299 = False
def fn_t2p_rt_host_tcp_ts_hostTcpLocalAddress_2_13845ef299(state, local_t2p_l37_91a9f6584d_0):
    "Generated function: fn_t2p_rt_host_tcp_ts_hostTcpLocalAddress_2_13845ef299"
    global _linked_fn_t2p_rt_host_tcp_ts_hostTcpLocalAddress_2_13845ef299, unit_767dd32693a4
    if not _linked_fn_t2p_rt_host_tcp_ts_hostTcpLocalAddress_2_13845ef299:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_host_tcp_ts_hostTcpLocalAddress_2_13845ef299 = True
    with state._heap.frame(state, (local_t2p_l37_91a9f6584d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l37_91a9f6584d_0.get()
                        value_3 = value_2
                        if math.isnan(value_3):
                            value_3 = 0
                        elif math.isinf(value_3):
                            value_3 = ((1 << 32) - 1) if value_3 > 0 else 0
                        else:
                            value_3 = int(value_3)
                        value_4 = int(value_3) & ((1 << 32) - 1)
                        value_5 = _roots.keep(state._native.tcp.perform("LocalAddress", value_4, b''))
                        value_6 = _roots.keep(_Tuple([_Cell(value_5[0][0]), _Cell(value_5[0][1]), _Cell(value_5[0][2]), _Cell(value_5[0][3]), _Cell(value_5[0][4]), _Cell(value_5[0][5]), _Cell(value_5[0][6]), _Cell(value_5[0][7])]))
                        local_t2p_l38_1ba6fabe56_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l38_1ba6fabe56_6
                        value_9 = value_8.cells[0].get()
                        value_10 = local_t2p_l38_1ba6fabe56_6
                        value_11 = value_10.cells[1].get()
                        value_12 = local_t2p_l38_1ba6fabe56_6
                        value_13 = value_12.cells[2].get()
                        value_14 = float(value_13)
                        value_15 = local_t2p_l38_1ba6fabe56_6
                        value_16 = value_15.cells[3].get()
                        value_17 = local_t2p_l38_1ba6fabe56_6
                        value_18 = value_17.cells[4].get()
                        value_19 = local_t2p_l38_1ba6fabe56_6
                        value_20 = value_19.cells[5].get()
                        value_21 = local_t2p_l38_1ba6fabe56_6
                        value_22 = value_21.cells[6].get()
                        value_23 = local_t2p_l38_1ba6fabe56_6
                        value_24 = value_23.cells[7].get()
                        value_25 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_9, value_11, value_14, value_16, value_18, value_20, value_22, value_24)
                        local_t2p_l39_f5e4bdac94_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l39_f5e4bdac94_25)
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

_linked_fn_t2p_rt_host_tcp_ts_hostTcpPeerAddress_30_59faf5f8f8 = False
def fn_t2p_rt_host_tcp_ts_hostTcpPeerAddress_30_59faf5f8f8(state, local_t2p_l40_8779ef86a9_0):
    "Generated function: fn_t2p_rt_host_tcp_ts_hostTcpPeerAddress_30_59faf5f8f8"
    global _linked_fn_t2p_rt_host_tcp_ts_hostTcpPeerAddress_30_59faf5f8f8, unit_767dd32693a4
    if not _linked_fn_t2p_rt_host_tcp_ts_hostTcpPeerAddress_30_59faf5f8f8:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_host_tcp_ts_hostTcpPeerAddress_30_59faf5f8f8 = True
    with state._heap.frame(state, (local_t2p_l40_8779ef86a9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l40_8779ef86a9_0.get()
                        value_3 = value_2
                        if math.isnan(value_3):
                            value_3 = 0
                        elif math.isinf(value_3):
                            value_3 = ((1 << 32) - 1) if value_3 > 0 else 0
                        else:
                            value_3 = int(value_3)
                        value_4 = int(value_3) & ((1 << 32) - 1)
                        value_5 = _roots.keep(state._native.tcp.perform("PeerAddress", value_4, b''))
                        value_6 = _roots.keep(_Tuple([_Cell(value_5[0][0]), _Cell(value_5[0][1]), _Cell(value_5[0][2]), _Cell(value_5[0][3]), _Cell(value_5[0][4]), _Cell(value_5[0][5]), _Cell(value_5[0][6]), _Cell(value_5[0][7])]))
                        local_t2p_l41_2e65edf862_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l41_2e65edf862_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l41_2e65edf862_6
                        value_9 = value_8.cells[0].get()
                        value_10 = local_t2p_l41_2e65edf862_6
                        value_11 = value_10.cells[1].get()
                        value_12 = local_t2p_l41_2e65edf862_6
                        value_13 = value_12.cells[2].get()
                        value_14 = float(value_13)
                        value_15 = local_t2p_l41_2e65edf862_6
                        value_16 = value_15.cells[3].get()
                        value_17 = local_t2p_l41_2e65edf862_6
                        value_18 = value_17.cells[4].get()
                        value_19 = local_t2p_l41_2e65edf862_6
                        value_20 = value_19.cells[5].get()
                        value_21 = local_t2p_l41_2e65edf862_6
                        value_22 = value_21.cells[6].get()
                        value_23 = local_t2p_l41_2e65edf862_6
                        value_24 = value_23.cells[7].get()
                        value_25 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_9, value_11, value_14, value_16, value_18, value_20, value_22, value_24)
                        local_t2p_l42_cf6373f4d7_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l42_cf6373f4d7_25)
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

_linked_fn_t2p_rt_host_tcp_ts_hostTcpReady_3158____584407f3c4 = False
def fn_t2p_rt_host_tcp_ts_hostTcpReady_3158____584407f3c4(state, local_t2p_l43_afdf41e8b9_0):
    "Generated function: fn_t2p_rt_host_tcp_ts_hostTcpReady_3158____584407f3c4"
    global _linked_fn_t2p_rt_host_tcp_ts_hostTcpReady_3158____584407f3c4, unit_767dd32693a4
    if not _linked_fn_t2p_rt_host_tcp_ts_hostTcpReady_3158____584407f3c4:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_host_tcp_ts_hostTcpReady_3158____584407f3c4 = True
    with state._heap.frame(state, (local_t2p_l43_afdf41e8b9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l43_afdf41e8b9_0.get()
                        value_3 = value_2
                        if math.isnan(value_3):
                            value_3 = 0
                        elif math.isinf(value_3):
                            value_3 = ((1 << 32) - 1) if value_3 > 0 else 0
                        else:
                            value_3 = int(value_3)
                        value_4 = int(value_3) & ((1 << 32) - 1)
                        value_5 = _roots.keep(state._native.tcp.perform("Ready", value_4, b''))
                        value_6 = _roots.keep(_Tuple([_Cell(value_5[0][0]), _Cell(value_5[0][1]), _Cell(value_5[0][2]), _Cell(value_5[0][3]), _Cell(value_5[0][4]), _Cell(value_5[0][5]), _Cell(value_5[0][6]), _Cell(value_5[0][7])]))
                        local_t2p_l44_98e87f3811_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l44_98e87f3811_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l44_98e87f3811_6
                        value_9 = value_8.cells[0].get()
                        value_10 = local_t2p_l44_98e87f3811_6
                        value_11 = value_10.cells[1].get()
                        value_12 = local_t2p_l44_98e87f3811_6
                        value_13 = value_12.cells[2].get()
                        value_14 = float(value_13)
                        value_15 = local_t2p_l44_98e87f3811_6
                        value_16 = value_15.cells[3].get()
                        value_17 = local_t2p_l44_98e87f3811_6
                        value_18 = value_17.cells[4].get()
                        value_19 = local_t2p_l44_98e87f3811_6
                        value_20 = value_19.cells[5].get()
                        value_21 = local_t2p_l44_98e87f3811_6
                        value_22 = value_21.cells[6].get()
                        value_23 = local_t2p_l44_98e87f3811_6
                        value_24 = value_23.cells[7].get()
                        value_25 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(True, value_9, value_11, value_14, value_16, value_18, value_20, value_22, value_24)
                        local_t2p_l45_43479e4ff3_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l45_43479e4ff3_25)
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

def fn_t2p_rt_host_tcp_ts_t2p_inert_static_boot_04a0f6ad89(state) -> None:
    "Generated function: fn_t2p_rt_host_tcp_ts_t2p_inert_static_boot_04a0f6ad89"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
