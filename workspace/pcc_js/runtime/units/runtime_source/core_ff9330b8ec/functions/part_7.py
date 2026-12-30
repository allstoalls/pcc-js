# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442 = False
def fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442(state, local_t2p_l28_fa5f01525c_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442"
    global _linked_fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442 = True
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l28_fa5f01525c_0.get()
                state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.value = value_2
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_eab0af13be = False
def fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_eab0af13be(state, local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1, local_t2p_l130_57da4bd172_2):
    "Generated function: fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_eab0af13be"
    global _linked_fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_eab0af13be, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_eab0af13be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_eab0af13be = True
    with state._heap.frame(state, (local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1, local_t2p_l130_57da4bd172_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l128_3a025aedb1_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l128_3a025aedb1_0.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_9)
                    value_11 = not (value_10)
                    value_7 = value_11
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: native callable property boundary needs a function")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        _roots.operands[0].append(value_13)
                        return value_13
                    except (_Return, _Thrown) as _stmt_error:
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
                value_14 = None
                try:
                    value_16 = local_t2p_l128_3a025aedb1_0.get()
                    if value_16.tag != 7:
                        raise PortableFault(1, None)
                    value_17 = value_16._read(0)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_15 = value_18
                except PortableFault as value_19:
                    value_14 = value_19
                    value_15 = None
                value_20 = local_t2p_l129_56603719a4_1.get()
                if value_14 is not None:
                    raise value_14
                value_15._cell(10).value = value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_21 = None
                try:
                    value_23 = local_t2p_l128_3a025aedb1_0.get()
                    if value_23.tag != 7:
                        raise PortableFault(1, None)
                    value_24 = value_23._read(0)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    value_22 = value_25
                except PortableFault as value_26:
                    value_21 = value_26
                    value_22 = None
                value_27 = local_t2p_l130_57da4bd172_2.get()
                if value_21 is not None:
                    raise value_21
                value_22._cell(11).value = value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_28 = local_t2p_l128_3a025aedb1_0.get()
                _roots.operands[0].append(value_28)
                return value_28
            finally:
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

_linked_fn_t2p_rt_core_ts_writeArgumentAlias_31428__5ee1bfd70f = False
def fn_t2p_rt_core_ts_writeArgumentAlias_31428__5ee1bfd70f(state, local_t2p_l210_0f00f135c2_0, local_t2p_l211_804722c2e7_1, local_t2p_l212_c44a312e45_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_writeArgumentAlias_31428__5ee1bfd70f"
    global _linked_fn_t2p_rt_core_ts_writeArgumentAlias_31428__5ee1bfd70f, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_writeArgumentAlias_31428__5ee1bfd70f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_writeArgumentAlias_31428__5ee1bfd70f = True
    with state._heap.frame(state, (local_t2p_l210_0f00f135c2_0, local_t2p_l211_804722c2e7_1, local_t2p_l212_c44a312e45_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l210_0f00f135c2_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l211_804722c2e7_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_argumentAlias_30280____2c267c29cc(state, value_5, value_7)
                local_t2p_l213_82c75efeee_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l210_0f00f135c2_0.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                value_13 = _storage._copy_1ace6f09ebc9cd(value_12, False)
                local_t2p_l214_0cab2ba1c0_13 = value_13
                _roots.scopes[-1].append(local_t2p_l214_0cab2ba1c0_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l213_82c75efeee_8
                value_16 = value_15 >= 0.0
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l214_0cab2ba1c0_13
                    value_19 = _storage._read_tag_1ace6f09ebc9cd(value_18, _roots.operands[-1])
                    value_20 = value_19 == 31
                    value_17 = value_20
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l214_0cab2ba1c0_13
                        if value_21.tag != 31:
                            raise PortableFault(1, None)
                        value_22 = value_21.cells[0].get()
                        _stmt_stack[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l213_82c75efeee_8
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
                        value_27 = value_23.cells[value_26].get()
                        _stmt_stack[-1].append(value_27)
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l212_c44a312e45_2.get()
                        _stmt_stack[-1].append(value_30)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_31 = value_29.invoke(value_30)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_viewWrite_52654____05ef34ef3f = False
def fn_t2p_rt_core_ts_viewWrite_52654____05ef34ef3f(state, local_t2p_l357_942e417ea2_0, local_t2p_l358_0a0b7adb78_1, local_t2p_l359_4d42653e51_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_viewWrite_52654____05ef34ef3f"
    global _linked_fn_t2p_rt_core_ts_viewWrite_52654____05ef34ef3f, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_viewWrite_52654____05ef34ef3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_viewWrite_52654____05ef34ef3f = True
    with state._heap.frame(state, (local_t2p_l357_942e417ea2_0, local_t2p_l358_0a0b7adb78_1, local_t2p_l359_4d42653e51_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l357_942e417ea2_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                value_7 = value_6 > 0.0
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l357_942e417ea2_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l358_0a0b7adb78_1.get()
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l359_4d42653e51_2.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_wideWrite_54481____27cdf7184c(state, value_9, value_11, value_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return None
                    finally:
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
                value_15 = local_t2p_l359_4d42653e51_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsToUint8_55438____2a0e4737b2(state, value_16)
                local_t2p_l360_0fb3d2e78f_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l358_0a0b7adb78_1.get()
                value_20 = value_19 >= 0.0
                if value_20:
                    try:
                        value_21 = None
                        try:
                            value_23 = local_t2p_l357_942e417ea2_0.get()
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_22 = value_28
                        except PortableFault as value_29:
                            value_21 = value_29
                            value_22 = None
                        value_30 = local_t2p_l357_942e417ea2_0.get()
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                        value_33 = local_t2p_l358_0a0b7adb78_1.get()
                        value_34 = value_32 + value_33
                        value_35 = value_34
                        if math.isnan(value_35):
                            value_35 = 0
                        elif math.isinf(value_35):
                            value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                        else:
                            value_35 = int(value_35)
                        value_36 = int(value_35) & ((1 << 64) - 1)
                        value_37 = local_t2p_l360_0fb3d2e78f_17
                        if value_21 is not None:
                            raise value_21
                        if value_36 < 0 or value_36 >= len(value_22.cells):
                            raise PortableFault(1, None)
                        value_22.cells[value_36].value = value_37
                    finally:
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

def fn_t2p_rt_core_ts_storeWord_53330____7a3a115a99(state, local_t2p_l364_986e6144f4_0, local_t2p_l365_dc11485d25_1, local_t2p_l366_a68c10f84e_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_storeWord_53330____7a3a115a99"
    with state._heap.frame(state, (local_t2p_l364_986e6144f4_0, local_t2p_l365_dc11485d25_1, local_t2p_l366_a68c10f84e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l366_a68c10f84e_2.get()
                local_t2p_l367_14d9630820_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l368_362cc58a57_5 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_7 = local_t2p_l368_362cc58a57_5
                            value_8 = value_7 < 4.0
                            value_9 = value_8
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_9:
                            break
                        try:
                            try:
                                value_10 = local_t2p_l367_14d9630820_4
                                if 256.0 == 0.0:
                                    value_11 = float('nan')
                                else:
                                    try:
                                        value_11 = math.fmod(value_10, 256.0)
                                    except ValueError:
                                        value_11 = float('nan')
                                local_t2p_l369_94f30f14f9_11 = value_11
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_13 = None
                                try:
                                    value_15 = local_t2p_l364_986e6144f4_0.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_14 = value_16
                                except PortableFault as value_17:
                                    value_13 = value_17
                                    value_14 = None
                                value_18 = local_t2p_l365_dc11485d25_1.get()
                                value_19 = local_t2p_l368_362cc58a57_5
                                value_20 = value_18 + value_19
                                value_21 = value_20
                                if math.isnan(value_21):
                                    value_21 = 0
                                elif math.isinf(value_21):
                                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                                else:
                                    value_21 = int(value_21)
                                value_22 = int(value_21) & ((1 << 64) - 1)
                                value_23 = local_t2p_l369_94f30f14f9_11
                                if value_13 is not None:
                                    raise value_13
                                if value_22 < 0 or value_22 >= len(value_14.cells):
                                    raise PortableFault(1, None)
                                value_14.cells[value_22].value = value_23
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_24 = local_t2p_l367_14d9630820_4
                                value_25 = local_t2p_l369_94f30f14f9_11
                                value_26 = value_24 - value_25
                                if 256.0 == 0.0:
                                    value_27 = float('nan') if value_26 == 0.0 or math.isnan(value_26) else math.copysign(float('inf'), value_26 * math.copysign(1.0, 256.0))
                                else:
                                    value_27 = value_26 / 256.0
                                local_t2p_l367_14d9630820_4 = value_27
                            finally:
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
                                value_28 = local_t2p_l368_362cc58a57_5
                                value_29 = value_28 + 1.0
                                local_t2p_l368_362cc58a57_5 = value_29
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775 = False
def fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, local_t2p_l474_1c07885d0b_0):
    "Generated function: fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775"
    global _linked_fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775 = True
    with state._heap.frame(state, (local_t2p_l474_1c07885d0b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l475_7e914a0058_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l475_7e914a0058_2)
                    value_5 = value_4
                local_t2p_l476_ffeb3cef7b_5 = value_5
                _roots.scopes[-1].append(local_t2p_l476_ffeb3cef7b_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l477_c38470c0d3_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l477_c38470c0d3_6
                            value_9 = local_t2p_l474_1c07885d0b_0.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_8 < value_13
                            value_15 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_15:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l476_ffeb3cef7b_5
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = value_17.capacity
                                try:
                                    value_17.cells.append(_Cell(True))
                                    value_19 = len(value_17.cells)
                                    value_17.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
                                    if value_17.capacity != value_18:
                                        value_17.owner = object()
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
                                value_20 = local_t2p_l477_c38470c0d3_6
                                value_21 = value_20 + 1.0
                                local_t2p_l477_c38470c0d3_6 = value_21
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
                value_22 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_22)
                value_23 = value_22
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_23,))
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l474_1c07885d0b_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l476_ffeb3cef7b_5
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    try:
                        value_30 = local_t2p_l474_1c07885d0b_0.get()
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = len(value_31.cells)
                        value_33 = int(value_32) & ((1 << 64) - 1)
                        value_34 = float(value_33)
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9200____337aa4a3ba(value_34, True, False, False, True)
                        local_t2p_l478_ae37251f97_35 = _roots.bind(_Cell(value_35))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l478_ae37251f97_35)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(3, [value_27, value_29, value_39])
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_25, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = value_42
                _stmt_stack[-1].append(value_43)
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_43,))
                _stmt_stack[-1].append(value_44)
                _roots.operands[0].append(value_44)
                return value_44
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsCallMember_91346____9accf01a02 = False
def fn_t2p_rt_core_ts_jsCallMember_91346____9accf01a02(state, local_t2p_l699_7be156771c_0, local_t2p_l700_7aaa304b72_1, local_t2p_l701_5f794eb7c4_2, local_t2p_l702_aeca9e656a_3):
    "Generated function: fn_t2p_rt_core_ts_jsCallMember_91346____9accf01a02"
    global _linked_fn_t2p_rt_core_ts_jsCallMember_91346____9accf01a02, unit_232313f05355, unit_a3f5c78ce292, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsCallMember_91346____9accf01a02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsCallMember_91346____9accf01a02 = True
    with state._heap.frame(state, (local_t2p_l699_7be156771c_0, local_t2p_l700_7aaa304b72_1, local_t2p_l701_5f794eb7c4_2, local_t2p_l702_aeca9e656a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l699_7be156771c_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_6)
                value_8 = not (value_7)
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l701_5f794eb7c4_2.get()
                        value_10 = value_9 + " is not a function"
                        value_11 = "" + value_10
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        _roots.operands[0].append(value_13)
                        return value_13
                    except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l699_7be156771c_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l700_7aaa304b72_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l702_aeca9e656a_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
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

_linked_fn_t2p_rt_core_ts_jsErrorInitialize_103889__bcdac6f967 = False
def fn_t2p_rt_core_ts_jsErrorInitialize_103889__bcdac6f967(state, local_t2p_l792_e80decd9ae_0, local_t2p_l793_344a959441_1):
    "Generated function: fn_t2p_rt_core_ts_jsErrorInitialize_103889__bcdac6f967"
    global _linked_fn_t2p_rt_core_ts_jsErrorInitialize_103889__bcdac6f967, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsErrorInitialize_103889__bcdac6f967:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsErrorInitialize_103889__bcdac6f967 = True
    with state._heap.frame(state, (local_t2p_l792_e80decd9ae_0, local_t2p_l793_344a959441_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l792_e80decd9ae_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    try:
                        value_6 = local_t2p_l792_e80decd9ae_0.get()
                        _roots.operands[0].append(value_6)
                        return value_6
                    finally:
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
                value_7 = None
                try:
                    value_9 = local_t2p_l792_e80decd9ae_0.get()
                    if value_9.tag != 7:
                        raise PortableFault(1, None)
                    value_10 = value_9._read(0)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_8 = value_11
                except PortableFault as value_12:
                    value_7 = value_12
                    value_8 = None
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(12, [])
                if value_7 is not None:
                    raise value_7
                value_8._cell(5).value = _storage._store_1ace6f09ebc9cd(value_8._cell(5).value, value_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l793_344a959441_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l794_27b0d47a26_17 = value_17
                _roots.scopes[-1].append(local_t2p_l794_27b0d47a26_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l794_27b0d47a26_17
                value_20 = value_19.tag
                value_21 = value_20 != 0
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l792_e80decd9ae_0.get()
                        _stmt_stack[-1].append(value_22)
                        if value_22.tag != 7:
                            raise PortableFault(1, None)
                        value_23 = value_22._read(0)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("message")
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l794_27b0d47a26_17
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_27)
                        value_29 = value_28
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(False)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(True)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(True)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_24, value_25, value_31, value_32, value_33, value_34)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l793_344a959441_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(1.0)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l795_04ea3e215e_39 = value_39
                _roots.scopes[-1].append(local_t2p_l795_04ea3e215e_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l795_04ea3e215e_39
                value_42 = value_41.tag
                value_43 = value_42 == 7
                value_44 = value_43
                if value_43:
                    value_45 = local_t2p_l795_04ea3e215e_39
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = _Cell("cause")
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_46, value_47)
                    value_44 = value_48
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l792_e80decd9ae_0.get()
                        _stmt_stack[-1].append(value_49)
                        if value_49.tag != 7:
                            raise PortableFault(1, None)
                        value_50 = value_49._read(0)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell("cause")
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l795_04ea3e215e_39
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("cause")
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_54, value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(False)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(True)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(True)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_51, value_52, value_57, value_58, value_59, value_60)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_62)
                return value_62
            finally:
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

_linked_fn_t2p_rt_core_ts_symbolCall_120062____eed989b8da = False
def fn_t2p_rt_core_ts_symbolCall_120062____eed989b8da(state, local_t2p_l896_cb333022e9_0, local_t2p_l897_3dd52b6d85_1):
    "Generated function: fn_t2p_rt_core_ts_symbolCall_120062____eed989b8da"
    global _linked_fn_t2p_rt_core_ts_symbolCall_120062____eed989b8da, unit_978244ecfe9e, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_symbolCall_120062____eed989b8da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_symbolCall_120062____eed989b8da = True
    with state._heap.frame(state, (local_t2p_l896_cb333022e9_0, local_t2p_l897_3dd52b6d85_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l897_3dd52b6d85_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l898_3a443874b5_6 = value_6
                _roots.scopes[-1].append(local_t2p_l898_3a443874b5_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l898_3a443874b5_6
                value_9 = value_8.tag
                value_10 = value_9 == 0
                if value_10:
                    value_12 = _Cell(False)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell("")
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(False)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_symbolCreate_118699____761284696e(state, value_12, value_13, value_14)
                    _stmt_stack[-1].append(value_15)
                    value_11 = value_15
                else:
                    value_16 = _Cell(True)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l898_3a443874b5_6
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_18)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(False)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_symbolCreate_118699____761284696e(state, value_16, value_20, value_21)
                    _stmt_stack[-1].append(value_22)
                    value_11 = value_22
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_symbolMethod_124457____efee128b43 = False
def fn_t2p_rt_core_ts_symbolMethod_124457____efee128b43(state, local_t2p_l927_7bd715d3ff_0, local_t2p_l928_9ea648a8e3_1):
    "Generated function: fn_t2p_rt_core_ts_symbolMethod_124457____efee128b43"
    global _linked_fn_t2p_rt_core_ts_symbolMethod_124457____efee128b43, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_symbolMethod_124457____efee128b43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_symbolMethod_124457____efee128b43 = True
    with state._heap.frame(state, (local_t2p_l927_7bd715d3ff_0, local_t2p_l928_9ea648a8e3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l927_7bd715d3ff_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 1
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l927_7bd715d3ff_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 == 0
                    value_6 = value_9
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_10)
                        state._heap.poll()
                        _roots.operands[0].append(value_10)
                        return value_10
                    except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l927_7bd715d3ff_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l928_9ea648a8e3_1.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_12, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l929_04d031ed53_17 = value_17
                _roots.scopes[-1].append(local_t2p_l929_04d031ed53_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l929_04d031ed53_17
                value_20 = value_19.tag
                value_21 = value_20 == 0
                value_22 = value_21
                if not value_21:
                    value_23 = local_t2p_l929_04d031ed53_17
                    value_24 = value_23.tag
                    value_25 = value_24 == 1
                    value_22 = value_25
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_26)
                        state._heap.poll()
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
                value_27 = local_t2p_l929_04d031ed53_17
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_28)
                value_30 = not (value_29)
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l929_04d031ed53_17
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_methodNotCallable_124341__b1ec5b2755(state, value_32)
                        _stmt_stack[-1].append(value_33)
                        _roots.operands[0].append(value_33)
                        return value_33
                    except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l929_04d031ed53_17
                _roots.operands[0].append(value_34)
                return value_34
            finally:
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

_linked_fn_t2p_rt_core_ts_objectOwnNames_131740____0ef74503ab = False
def fn_t2p_rt_core_ts_objectOwnNames_131740____0ef74503ab(state, local_t2p_l995_e0740b51c7_0, local_t2p_l996_fe74c5e2ac_1):
    "Generated function: fn_t2p_rt_core_ts_objectOwnNames_131740____0ef74503ab"
    global _linked_fn_t2p_rt_core_ts_objectOwnNames_131740____0ef74503ab, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectOwnNames_131740____0ef74503ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectOwnNames_131740____0ef74503ab = True
    with state._heap.frame(state, (local_t2p_l995_e0740b51c7_0, local_t2p_l996_fe74c5e2ac_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l996_fe74c5e2ac_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_ownStringKeys_316958____27341fb86c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l997_2b492acdb8_11 = value_11
                _roots.scopes[-1].append(local_t2p_l997_2b492acdb8_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_13 = _Vector([], 0)
                        local_t2p_l998_cf72a4614e_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l998_cf72a4614e_13)
                    value_16 = value_15
                local_t2p_l999_3cd42adecc_16 = value_16
                _roots.scopes[-1].append(local_t2p_l999_3cd42adecc_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1000_690feb8b54_17 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_19 = local_t2p_l1000_690feb8b54_17
                            value_20 = local_t2p_l997_2b492acdb8_11
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = len(value_21.cells)
                            value_23 = int(value_22) & ((1 << 64) - 1)
                            value_24 = float(value_23)
                            value_25 = value_19 < value_24
                            value_26 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l999_3cd42adecc_16
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l997_2b492acdb8_11
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l1000_690feb8b54_17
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
                                value_34 = value_30.cells[value_33].get()
                                value_35 = value_34
                                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                                _stmt_stack[-1].append(value_36)
                                state._heap.poll()
                                value_37 = value_28.capacity
                                try:
                                    value_28.cells.append(_Cell(value_36))
                                    value_38 = len(value_28.cells)
                                    value_28.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                                    if value_28.capacity != value_37:
                                        value_28.owner = object()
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
                                value_39 = local_t2p_l1000_690feb8b54_17
                                value_40 = value_39 + 1.0
                                local_t2p_l1000_690feb8b54_17 = value_40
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
                value_41 = local_t2p_l999_3cd42adecc_16
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_42)
                _stmt_stack[-1].append(value_43)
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

_linked_fn_t2p_rt_core_ts_bigintFromDigits_138657___57cb18fdfb = False
def fn_t2p_rt_core_ts_bigintFromDigits_138657___57cb18fdfb(state, local_t2p_l1037_810c09e7d3_0, local_t2p_l1038_e517f62b16_1):
    "Generated function: fn_t2p_rt_core_ts_bigintFromDigits_138657___57cb18fdfb"
    global _linked_fn_t2p_rt_core_ts_bigintFromDigits_138657___57cb18fdfb, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_bigintFromDigits_138657___57cb18fdfb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_bigintFromDigits_138657___57cb18fdfb = True
    with state._heap.frame(state, (local_t2p_l1037_810c09e7d3_0, local_t2p_l1038_e517f62b16_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l1039_1785849b0e_2 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_4 = local_t2p_l1039_1785849b0e_2
                        value_5 = local_t2p_l1038_e517f62b16_1.get()
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        value_7 = len(value_6.cells)
                        value_8 = int(value_7) & ((1 << 64) - 1)
                        value_9 = float(value_8)
                        value_10 = value_9 - 1.0
                        value_11 = value_4 < value_10
                        value_12 = value_11
                        if value_11:
                            value_13 = local_t2p_l1038_e517f62b16_1.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = local_t2p_l1039_1785849b0e_2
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
                            value_18 = value_14.cells[value_17].get()
                            value_19 = value_18 == 0.0
                            value_12 = value_19
                        value_20 = value_12
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_20:
                        break
                    try:
                        try:
                            value_21 = local_t2p_l1039_1785849b0e_2
                            value_22 = value_21 + 1.0
                            local_t2p_l1039_1785849b0e_2 = value_22
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_23 = _Vector([], 0)
                        local_t2p_l1040_4a3a623d6b_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l1040_4a3a623d6b_23)
                    value_26 = value_25
                local_t2p_l1041_ac7d1b4b58_26 = value_26
                _roots.scopes[-1].append(local_t2p_l1041_ac7d1b4b58_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l1038_e517f62b16_1.get()
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                value_30 = len(value_29.cells)
                value_31 = int(value_30) & ((1 << 64) - 1)
                value_32 = float(value_31)
                value_33 = value_32 == 0.0
                value_34 = value_33
                if not value_33:
                    value_35 = local_t2p_l1038_e517f62b16_1.get()
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    value_37 = len(value_36.cells)
                    value_38 = int(value_37) & ((1 << 64) - 1)
                    value_39 = float(value_38)
                    value_40 = local_t2p_l1039_1785849b0e_2
                    value_41 = value_39 - value_40
                    value_42 = value_41 == 1.0
                    value_43 = value_42
                    if value_42:
                        value_44 = local_t2p_l1038_e517f62b16_1.get()
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        value_46 = local_t2p_l1039_1785849b0e_2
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
                        value_49 = value_45.cells[value_48].get()
                        value_50 = value_49 == 0.0
                        value_43 = value_50
                    value_34 = value_43
                local_t2p_l1042_a61ab5391d_50 = value_34
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l1037_810c09e7d3_0.get()
                value_53 = value_52
                if value_52:
                    value_54 = local_t2p_l1042_a61ab5391d_50
                    value_55 = not (value_54)
                    value_53 = value_55
                if value_53:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l1041_ac7d1b4b58_26
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = value_57.capacity
                        try:
                            value_57.cells.append(_Cell(45.0))
                            value_59 = len(value_57.cells)
                            value_57.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
                            if value_57.capacity != value_58:
                                value_57.owner = object()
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
                value_60 = local_t2p_l1038_e517f62b16_1.get()
                _stmt_stack[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = len(value_61.cells)
                value_63 = int(value_62) & ((1 << 64) - 1)
                value_64 = float(value_63)
                value_65 = value_64 == 0.0
                if value_65:
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l1041_ac7d1b4b58_26
                        if value_66 is None:
                            raise PortableFault(1, None)
                        value_67 = value_66.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = value_67.capacity
                        try:
                            value_67.cells.append(_Cell(48.0))
                            value_69 = len(value_67.cells)
                            value_67.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                            if value_67.capacity != value_68:
                                value_67.owner = object()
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
                try:
                    value_70 = local_t2p_l1039_1785849b0e_2
                    local_t2p_l1043_5ebca06a31_70 = value_70
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_72 = local_t2p_l1043_5ebca06a31_70
                            value_73 = local_t2p_l1038_e517f62b16_1.get()
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73.get()
                            value_75 = len(value_74.cells)
                            value_76 = int(value_75) & ((1 << 64) - 1)
                            value_77 = float(value_76)
                            value_78 = value_72 < value_77
                            value_79 = value_78
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_79:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_80 = local_t2p_l1041_ac7d1b4b58_26
                                if value_80 is None:
                                    raise PortableFault(1, None)
                                value_81 = value_80.get()
                                _stmt_stack[-1].append(value_81)
                                value_82 = local_t2p_l1038_e517f62b16_1.get()
                                _stmt_stack[-1].append(value_82)
                                if value_82 is None:
                                    raise PortableFault(1, None)
                                value_83 = value_82.get()
                                _stmt_stack[-1].append(value_83)
                                value_84 = local_t2p_l1043_5ebca06a31_70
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
                                value_87 = value_83.cells[value_86].get()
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
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_91 = local_t2p_l1043_5ebca06a31_70
                                value_92 = value_91 + 1.0
                                local_t2p_l1043_5ebca06a31_70 = value_92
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
                value_93 = local_t2p_l1041_ac7d1b4b58_26
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93.get()
                _stmt_stack[-1].append(value_94)
                value_95 = 0.0
                if math.isnan(value_95):
                    value_95 = 0
                elif math.isinf(value_95):
                    value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                else:
                    value_95 = int(value_95)
                value_96 = int(value_95) & ((1 << 64) - 1)
                value_97 = local_t2p_l1041_ac7d1b4b58_26
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97.get()
                _stmt_stack[-1].append(value_98)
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
                value_104 = _roots.keep(bytearray())
                for value_105 in range(value_96, value_103):
                    value_106 = _roots.keep(value_94.cells[value_105].get())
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
                _stmt_stack[-1].append(value_110)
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

_linked_fn_t2p_rt_core_ts_bigintMultiplySigned_1500_1282dff160 = False
def fn_t2p_rt_core_ts_bigintMultiplySigned_1500_1282dff160(state, local_t2p_l1154_e0e91b4285_0, local_t2p_l1155_4e1c5f6b6a_1):
    "Generated function: fn_t2p_rt_core_ts_bigintMultiplySigned_1500_1282dff160"
    global _linked_fn_t2p_rt_core_ts_bigintMultiplySigned_1500_1282dff160, unit_51fda80c043a, unit_524762336638, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_bigintMultiplySigned_1500_1282dff160:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_bigintMultiplySigned_1500_1282dff160 = True
    with state._heap.frame(state, (local_t2p_l1154_e0e91b4285_0, local_t2p_l1155_4e1c5f6b6a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1154_e0e91b4285_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = len(value_6.cells)
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = float(value_8)
                value_10 = value_9 == 0.0
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l1155_4e1c5f6b6a_1.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = len(value_15.cells)
                    value_17 = int(value_16) & ((1 << 64) - 1)
                    value_18 = float(value_17)
                    value_19 = value_18 == 0.0
                    value_11 = value_19
                if value_11:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_20 = _Vector([], 0)
                                        local_t2p_l1156_b2736ff5fa_20 = _roots.bind(_Cell(value_20))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_22 = _roots.keep(local_t2p_l1156_b2736ff5fa_20)
                                    value_23 = value_22
                                value_24 = _roots.keep(unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(False, value_23))
                                local_t2p_l1157_6c11c070c5_24 = _roots.bind(_Cell(value_24))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = _roots.keep(local_t2p_l1157_6c11c070c5_24)
                            value_27 = value_26
                        _roots.operands[0].append(value_27)
                        return value_27
                    except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l1154_e0e91b4285_0.get()
                _stmt_stack[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_digits64_149156____b274ec4f3e(state, value_31)
                value_33 = local_t2p_l1155_4e1c5f6b6a_1.get()
                _stmt_stack[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_digits64_149156____b274ec4f3e(state, value_36)
                value_38 = value_32 + value_37
                value_39 = state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148244__7c4d909b0f.get()
                value_40 = value_38 > value_39
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_bigintTooBig_149292____d0ba498a55(state)
                        _stmt_stack[-1].append(value_41)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_42 = local_t2p_l1154_e0e91b4285_0.get()
                        _roots.operands[0].append(value_42)
                        return value_42
                    finally:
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
                        value_43 = local_t2p_l1154_e0e91b4285_0.get()
                        _stmt_stack[-1].append(value_43)
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                        value_46 = local_t2p_l1155_4e1c5f6b6a_1.get()
                        _stmt_stack[-1].append(value_46)
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                        value_49 = value_45 != value_48
                        value_50 = local_t2p_l1154_e0e91b4285_0.get()
                        _stmt_stack[-1].append(value_50)
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l1155_4e1c5f6b6a_1.get()
                        _stmt_stack[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magMul_4072____153c3d16bc(state, value_53, value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _roots.keep(unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(value_49, value_58))
                        local_t2p_l1158_8d21511e14_59 = _roots.bind(_Cell(value_59))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = _roots.keep(local_t2p_l1158_8d21511e14_59)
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

_linked_fn_t2p_rt_core_ts_jsStringOfUnits_160629____a8cd5bef00 = False
def fn_t2p_rt_core_ts_jsStringOfUnits_160629____a8cd5bef00(state, local_t2p_l1252_ccf57baf2e_0):
    "Generated function: fn_t2p_rt_core_ts_jsStringOfUnits_160629____a8cd5bef00"
    global _linked_fn_t2p_rt_core_ts_jsStringOfUnits_160629____a8cd5bef00, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsStringOfUnits_160629____a8cd5bef00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsStringOfUnits_160629____a8cd5bef00 = True
    with state._heap.frame(state, (local_t2p_l1252_ccf57baf2e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1252_ccf57baf2e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1252_ccf57baf2e_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = len(value_6.cells)
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = float(value_8)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_3, value_4, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_thisString_161965____133e60cec6 = False
def fn_t2p_rt_core_ts_thisString_161965____133e60cec6(state, local_t2p_l1263_ded13b6c2a_0, local_t2p_l1264_205ab2dc4c_1) -> str:
    "Generated function: fn_t2p_rt_core_ts_thisString_161965____133e60cec6"
    global _linked_fn_t2p_rt_core_ts_thisString_161965____133e60cec6, unit_232313f05355, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_thisString_161965____133e60cec6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_thisString_161965____133e60cec6 = True
    with state._heap.frame(state, (local_t2p_l1263_ded13b6c2a_0, local_t2p_l1264_205ab2dc4c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1263_ded13b6c2a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l1263_ded13b6c2a_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 == 1
                    value_6 = value_9
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1264_205ab2dc4c_1.get()
                        value_11 = value_10 + " called on null or undefined"
                        value_12 = "String.prototype." + value_11
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_13)
                        _stmt_stack[-1].append(value_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return ""
                    finally:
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
                value_15 = local_t2p_l1263_ded13b6c2a_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_16)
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

def fn_t2p_rt_core_ts_isTrimmed_169336____2cc565086e(state, local_t2p_l1364_02d590daf2_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isTrimmed_169336____2cc565086e"
    with state._heap.frame(state, (local_t2p_l1364_02d590daf2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1364_02d590daf2_0.get()
                value_3 = value_2 == 32.0
                value_4 = value_3
                if not value_3:
                    value_5 = local_t2p_l1364_02d590daf2_0.get()
                    value_6 = value_5 >= 9.0
                    value_7 = value_6
                    if value_6:
                        value_8 = local_t2p_l1364_02d590daf2_0.get()
                        value_9 = value_8 <= 13.0
                        value_7 = value_9
                    value_4 = value_7
                value_10 = value_4
                if not value_4:
                    value_11 = local_t2p_l1364_02d590daf2_0.get()
                    value_12 = value_11 == 160.0
                    value_10 = value_12
                value_13 = value_10
                if not value_10:
                    value_14 = local_t2p_l1364_02d590daf2_0.get()
                    value_15 = value_14 == 65279.0
                    value_13 = value_15
                if value_13:
                    try:
                        return True
                    finally:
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
                value_16 = local_t2p_l1364_02d590daf2_0.get()
                value_17 = value_16 < 5760.0
                if value_17:
                    try:
                        return False
                    finally:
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
                value_18 = local_t2p_l1364_02d590daf2_0.get()
                value_19 = value_18 == 5760.0
                value_20 = value_19
                if not value_19:
                    value_21 = local_t2p_l1364_02d590daf2_0.get()
                    value_22 = value_21 >= 8192.0
                    value_23 = value_22
                    if value_22:
                        value_24 = local_t2p_l1364_02d590daf2_0.get()
                        value_25 = value_24 <= 8202.0
                        value_23 = value_25
                    value_20 = value_23
                value_26 = value_20
                if not value_20:
                    value_27 = local_t2p_l1364_02d590daf2_0.get()
                    value_28 = value_27 == 8232.0
                    value_26 = value_28
                value_29 = value_26
                if not value_26:
                    value_30 = local_t2p_l1364_02d590daf2_0.get()
                    value_31 = value_30 == 8233.0
                    value_29 = value_31
                value_32 = value_29
                if not value_29:
                    value_33 = local_t2p_l1364_02d590daf2_0.get()
                    value_34 = value_33 == 8239.0
                    value_32 = value_34
                value_35 = value_32
                if not value_32:
                    value_36 = local_t2p_l1364_02d590daf2_0.get()
                    value_37 = value_36 == 8287.0
                    value_35 = value_37
                value_38 = value_35
                if not value_35:
                    value_39 = local_t2p_l1364_02d590daf2_0.get()
                    value_40 = value_39 == 12288.0
                    value_38 = value_40
                return value_38
            finally:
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

_linked_fn_t2p_rt_core_ts_stringTrimEnd_170215____ef0cadad10 = False
def fn_t2p_rt_core_ts_stringTrimEnd_170215____ef0cadad10(state, local_t2p_l1376_1843ceeb01_0, local_t2p_l1377_36a11e78b3_1):
    "Generated function: fn_t2p_rt_core_ts_stringTrimEnd_170215____ef0cadad10"
    global _linked_fn_t2p_rt_core_ts_stringTrimEnd_170215____ef0cadad10, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringTrimEnd_170215____ef0cadad10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringTrimEnd_170215____ef0cadad10 = True
    with state._heap.frame(state, (local_t2p_l1376_1843ceeb01_0, local_t2p_l1377_36a11e78b3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1376_1843ceeb01_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("trimEnd")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_trimUnits_169633____e0af86cd69(state, value_4, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_stringRepeat_171501____43ec284749 = False
def fn_t2p_rt_core_ts_stringRepeat_171501____43ec284749(state, local_t2p_l1400_13202c67ed_0, local_t2p_l1401_297f19986d_1):
    "Generated function: fn_t2p_rt_core_ts_stringRepeat_171501____43ec284749"
    global _linked_fn_t2p_rt_core_ts_stringRepeat_171501____43ec284749, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringRepeat_171501____43ec284749:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringRepeat_171501____43ec284749 = True
    with state._heap.frame(state, (local_t2p_l1400_13202c67ed_0, local_t2p_l1401_297f19986d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1400_13202c67ed_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("repeat")
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_thisString_161965____133e60cec6(state, value_4, value_5)
                local_t2p_l1402_bacab908d2_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1401_297f19986d_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_12)
                local_t2p_l1403_a9d081a42f_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1403_a9d081a42f_13
                value_16 = value_15 < 0.0
                value_17 = value_16
                if not value_16:
                    value_18 = local_t2p_l1403_a9d081a42f_13
                    if 0.0 == 0.0:
                        value_19 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_19 = 1.0 / 0.0
                    value_20 = value_18 == value_19
                    value_17 = value_20
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        with _roots.heap.scope_context:
                            try:
                                value_23 = local_t2p_l1403_a9d081a42f_13
                                local_t2p_l1404_188807efad_23 = value_23
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_25 = local_t2p_l1404_188807efad_23
                            value_26 = value_25 == 0.0
                            if value_26:
                                value_27 = "0"
                            else:
                                value_28 = local_t2p_l1404_188807efad_23
                                value_29 = _roots.keep(_t2p_float_text(value_28, 64, "Decimal"))
                                value_27 = value_29
                            value_30 = _roots.keep(value_27)
                        value_31 = value_30 + ""
                        value_32 = "Invalid count value: " + value_31
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_22, value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_35)
                        _stmt_stack[-1].append(value_36)
                        _roots.operands[0].append(value_36)
                        return value_36
                    except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l1403_a9d081a42f_13
                value_38 = local_t2p_l1402_bacab908d2_6
                value_39 = _roots.keep(len(value_38.encode('utf-16-le')) // 2)
                value_40 = int(value_39) & ((1 << 64) - 1)
                value_41 = float(value_40)
                value_42 = value_37 * value_41
                value_43 = value_42 > 536870888.0
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("Invalid string length")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_48)
                        _stmt_stack[-1].append(value_49)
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
                local_t2p_l1405_b7bec9590d_49 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_51 = local_t2p_l1402_bacab908d2_6
                local_t2p_l1406_76b3f97177_51 = value_51
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_53 = local_t2p_l1403_a9d081a42f_13
                local_t2p_l1407_8ae3dcc2cb_53 = value_53
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_55 = local_t2p_l1407_8ae3dcc2cb_53
                        value_56 = value_55 > 0.0
                        value_57 = value_56
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_57:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_58 = local_t2p_l1407_8ae3dcc2cb_53
                            if 2.0 == 0.0:
                                value_59 = float('nan')
                            else:
                                try:
                                    value_59 = math.fmod(value_58, 2.0)
                                except ValueError:
                                    value_59 = float('nan')
                            value_60 = value_59 == 1.0
                            if value_60:
                                try:
                                    value_61 = local_t2p_l1405_b7bec9590d_49
                                    value_62 = local_t2p_l1406_76b3f97177_51
                                    value_63 = value_61 + value_62
                                    local_t2p_l1405_b7bec9590d_49 = value_63
                                finally:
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
                            value_64 = local_t2p_l1407_8ae3dcc2cb_53
                            value_65 = local_t2p_l1407_8ae3dcc2cb_53
                            if 2.0 == 0.0:
                                value_66 = float('nan')
                            else:
                                try:
                                    value_66 = math.fmod(value_65, 2.0)
                                except ValueError:
                                    value_66 = float('nan')
                            value_67 = value_64 - value_66
                            if 2.0 == 0.0:
                                value_68 = float('nan') if value_67 == 0.0 or math.isnan(value_67) else math.copysign(float('inf'), value_67 * math.copysign(1.0, 2.0))
                            else:
                                value_68 = value_67 / 2.0
                            local_t2p_l1407_8ae3dcc2cb_53 = value_68
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_69 = local_t2p_l1407_8ae3dcc2cb_53
                            value_70 = value_69 > 0.0
                            if value_70:
                                try:
                                    value_71 = local_t2p_l1406_76b3f97177_51
                                    value_72 = local_t2p_l1406_76b3f97177_51
                                    value_73 = value_71 + value_72
                                    local_t2p_l1406_76b3f97177_51 = value_73
                                finally:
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l1405_b7bec9590d_49
                value_75 = value_74
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                _roots.operands[0].append(value_76)
                return value_76
            finally:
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

_linked_fn_t2p_rt_core_ts_stringToString_172362____7af6470326 = False
def fn_t2p_rt_core_ts_stringToString_172362____7af6470326(state, local_t2p_l1414_bb53569d08_0, local_t2p_l1415_7f79b0c548_1):
    "Generated function: fn_t2p_rt_core_ts_stringToString_172362____7af6470326"
    global _linked_fn_t2p_rt_core_ts_stringToString_172362____7af6470326, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_stringToString_172362____7af6470326:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_stringToString_172362____7af6470326 = True
    with state._heap.frame(state, (local_t2p_l1414_bb53569d08_0, local_t2p_l1415_7f79b0c548_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1414_bb53569d08_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 4
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l1414_bb53569d08_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 == 5
                    value_6 = value_9
                if value_6:
                    try:
                        value_10 = local_t2p_l1414_bb53569d08_0.get()
                        _roots.operands[0].append(value_10)
                        return value_10
                    finally:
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
                value_11 = local_t2p_l1414_bb53569d08_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = value_11.tag
                value_13 = value_12 == 7
                value_14 = value_13
                if value_13:
                    value_15 = local_t2p_l1414_bb53569d08_0.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15.tag != 7:
                        raise PortableFault(1, None)
                    value_16 = value_15._read(0)
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                    _stmt_stack[-1].append(value_18)
                    value_19 = _storage._read_tag_1ace6f09ebc9cd(value_18, _roots.operands[-1])
                    value_20 = value_19 == 21
                    value_14 = value_20
                if value_14:
                    with _roots.heap.scope_context:
                        try:
                            value_21 = local_t2p_l1414_bb53569d08_0.get()
                            if value_21.tag != 7:
                                raise PortableFault(1, None)
                            value_22 = value_21._read(0)
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = (value_23._fields[5].get() if value_23._addressed & (1 << 5) else value_23._fields[5])
                            if value_24.tag != 21:
                                raise PortableFault(1, None)
                            value_25 = value_24.cells[0].get()
                            local_t2p_l1416_b1b9360b0e_25 = value_25
                            _roots.scopes[-1].append(local_t2p_l1416_b1b9360b0e_25)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_27 = local_t2p_l1416_b1b9360b0e_25
                            value_28 = value_27.tag
                            value_29 = value_28 == 4
                            if value_29:
                                try:
                                    value_30 = local_t2p_l1416_b1b9360b0e_25
                                    _roots.operands[0].append(value_30)
                                    return value_30
                                finally:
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
                value_31 = _Cell("String.prototype.toString requires that 'this' be a String")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_stringLocaleCompare_17997_647002a0bf = False
def fn_t2p_rt_core_ts_stringLocaleCompare_17997_647002a0bf(state, local_t2p_l1528_573427bb05_0, local_t2p_l1529_2cdfe32e2a_1):
    "Generated function: fn_t2p_rt_core_ts_stringLocaleCompare_17997_647002a0bf"
    global _linked_fn_t2p_rt_core_ts_stringLocaleCompare_17997_647002a0bf, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_stringLocaleCompare_17997_647002a0bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_stringLocaleCompare_17997_647002a0bf = True
    with state._heap.frame(state, (local_t2p_l1528_573427bb05_0, local_t2p_l1529_2cdfe32e2a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1528_573427bb05_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("localeCompare")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1530_bff00b1b89_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1530_bff00b1b89_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_8 = local_t2p_l1529_2cdfe32e2a_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(0.0)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_12)
                        value_14 = value_13.encode('utf-16-le')
                        def value_15(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_16 = _roots.keep(value_15(value_14))
                        local_t2p_l1531_b5bcb4915c_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l1531_b5bcb4915c_16)
                    value_19 = value_18
                local_t2p_l1532_3de3f6f628_19 = value_19
                _roots.scopes[-1].append(local_t2p_l1532_3de3f6f628_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l1529_2cdfe32e2a_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l1533_4e7cc570f9_24 = value_24
                _roots.scopes[-1].append(local_t2p_l1533_4e7cc570f9_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l1533_4e7cc570f9_24
                value_27 = value_26.tag
                value_28 = value_27 != 0
                value_29 = value_28
                if value_28:
                    value_30 = local_t2p_l1533_4e7cc570f9_24
                    value_31 = value_30.tag
                    value_32 = value_31 != 4
                    value_33 = value_32
                    if not value_32:
                        value_34 = local_t2p_l1533_4e7cc570f9_24
                        if value_34.tag != 4:
                            raise PortableFault(1, None)
                        value_35 = value_34._read(0)
                        value_36 = value_35 != "en"
                        value_37 = value_36
                        if value_36:
                            value_38 = local_t2p_l1533_4e7cc570f9_24
                            if value_38.tag != 4:
                                raise PortableFault(1, None)
                            value_39 = value_38._read(0)
                            value_40 = value_39 != "en-US"
                            value_37 = value_40
                        value_33 = value_37
                    value_29 = value_33
                value_41 = value_29
                if not value_29:
                    value_42 = local_t2p_l1529_2cdfe32e2a_1.get()
                    _stmt_stack[-1].append(value_42)
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(2.0)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_43, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = value_45.tag
                    value_47 = value_46 != 0
                    value_41 = value_47
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_48 = _Cell("t2p: localeCompare with another locale or with options is not translated yet")
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_48)
                        _stmt_stack[-1].append(value_49)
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
                local_t2p_l1534_2f0126af09_49 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1535_5856fc5108_50 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1536_d8bb7059b9_51 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_53 = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_53:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            while True:
                                _stmt_stack.append([])
                                try:
                                    value_54 = local_t2p_l1534_2f0126af09_49
                                    value_55 = local_t2p_l1530_bff00b1b89_6
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = len(value_56.cells)
                                    value_58 = int(value_57) & ((1 << 64) - 1)
                                    value_59 = float(value_58)
                                    value_60 = value_54 < value_59
                                    value_61 = value_60
                                    if value_60:
                                        value_62 = local_t2p_l1530_bff00b1b89_6
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_63 = value_62.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = local_t2p_l1534_2f0126af09_49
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
                                        value_67 = value_63.cells[value_66].get()
                                        value_68 = value_67 < 128.0
                                        value_61 = value_68
                                    value_69 = value_61
                                    if value_61:
                                        value_70 = local_t2p_l1530_bff00b1b89_6
                                        if value_70 is None:
                                            raise PortableFault(1, None)
                                        value_71 = value_70.get()
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = local_t2p_l1534_2f0126af09_49
                                        value_73 = value_72
                                        if math.isnan(value_73):
                                            value_73 = 0
                                        elif math.isinf(value_73):
                                            value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                                        else:
                                            value_73 = int(value_73)
                                        value_74 = int(value_73) & ((1 << 64) - 1)
                                        if value_74 < 0 or value_74 >= len(value_71.cells):
                                            raise PortableFault(1, None)
                                        value_75 = value_71.cells[value_74].get()
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_asciiPrimary_179262____0a38e73187(state, value_76)
                                        value_78 = value_77 == 0.0
                                        value_69 = value_78
                                    value_79 = value_69
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_79:
                                    break
                                try:
                                    try:
                                        value_80 = local_t2p_l1534_2f0126af09_49
                                        value_81 = value_80 + 1.0
                                        local_t2p_l1534_2f0126af09_49 = value_81
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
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
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                _stmt_stack.append([])
                                try:
                                    value_82 = local_t2p_l1535_5856fc5108_50
                                    value_83 = local_t2p_l1532_3de3f6f628_19
                                    if value_83 is None:
                                        raise PortableFault(1, None)
                                    value_84 = value_83.get()
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = len(value_84.cells)
                                    value_86 = int(value_85) & ((1 << 64) - 1)
                                    value_87 = float(value_86)
                                    value_88 = value_82 < value_87
                                    value_89 = value_88
                                    if value_88:
                                        value_90 = local_t2p_l1532_3de3f6f628_19
                                        if value_90 is None:
                                            raise PortableFault(1, None)
                                        value_91 = value_90.get()
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = local_t2p_l1535_5856fc5108_50
                                        value_93 = value_92
                                        if math.isnan(value_93):
                                            value_93 = 0
                                        elif math.isinf(value_93):
                                            value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                        else:
                                            value_93 = int(value_93)
                                        value_94 = int(value_93) & ((1 << 64) - 1)
                                        if value_94 < 0 or value_94 >= len(value_91.cells):
                                            raise PortableFault(1, None)
                                        value_95 = value_91.cells[value_94].get()
                                        value_96 = value_95 < 128.0
                                        value_89 = value_96
                                    value_97 = value_89
                                    if value_89:
                                        value_98 = local_t2p_l1532_3de3f6f628_19
                                        if value_98 is None:
                                            raise PortableFault(1, None)
                                        value_99 = value_98.get()
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = local_t2p_l1535_5856fc5108_50
                                        value_101 = value_100
                                        if math.isnan(value_101):
                                            value_101 = 0
                                        elif math.isinf(value_101):
                                            value_101 = ((1 << 64) - 1) if value_101 > 0 else 0
                                        else:
                                            value_101 = int(value_101)
                                        value_102 = int(value_101) & ((1 << 64) - 1)
                                        if value_102 < 0 or value_102 >= len(value_99.cells):
                                            raise PortableFault(1, None)
                                        value_103 = value_99.cells[value_102].get()
                                        value_104 = _Cell(value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_asciiPrimary_179262____0a38e73187(state, value_104)
                                        value_106 = value_105 == 0.0
                                        value_97 = value_106
                                    value_107 = value_97
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_107:
                                    break
                                try:
                                    try:
                                        value_108 = local_t2p_l1535_5856fc5108_50
                                        value_109 = value_108 + 1.0
                                        local_t2p_l1535_5856fc5108_50 = value_109
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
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
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_110 = local_t2p_l1530_bff00b1b89_6
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = local_t2p_l1534_2f0126af09_49
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l1532_3de3f6f628_19
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = local_t2p_l1535_5856fc5108_50
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_sameTail_179510____3b8e3dfc4b(state, value_111, value_113, value_115, value_117)
                            if value_118:
                                _stmt_stack.append([])
                                try:
                                    value_119 = local_t2p_l1536_d8bb7059b9_51
                                    value_120 = value_119
                                    value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_120,))
                                    _stmt_stack[-1].append(value_121)
                                    state._heap.poll()
                                    _roots.operands[0].append(value_121)
                                    return value_121
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_122 = local_t2p_l1534_2f0126af09_49
                            value_123 = local_t2p_l1530_bff00b1b89_6
                            if value_123 is None:
                                raise PortableFault(1, None)
                            value_124 = value_123.get()
                            _stmt_stack[-1].append(value_124)
                            value_125 = len(value_124.cells)
                            value_126 = int(value_125) & ((1 << 64) - 1)
                            value_127 = float(value_126)
                            value_128 = value_122 < value_127
                            value_129 = value_128
                            if value_128:
                                value_130 = local_t2p_l1530_bff00b1b89_6
                                if value_130 is None:
                                    raise PortableFault(1, None)
                                value_131 = value_130.get()
                                _stmt_stack[-1].append(value_131)
                                value_132 = local_t2p_l1534_2f0126af09_49
                                value_133 = value_132
                                if math.isnan(value_133):
                                    value_133 = 0
                                elif math.isinf(value_133):
                                    value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
                                else:
                                    value_133 = int(value_133)
                                value_134 = int(value_133) & ((1 << 64) - 1)
                                if value_134 < 0 or value_134 >= len(value_131.cells):
                                    raise PortableFault(1, None)
                                value_135 = value_131.cells[value_134].get()
                                value_136 = value_135 >= 128.0
                                value_129 = value_136
                            value_137 = value_129
                            if not value_129:
                                value_138 = local_t2p_l1535_5856fc5108_50
                                value_139 = local_t2p_l1532_3de3f6f628_19
                                if value_139 is None:
                                    raise PortableFault(1, None)
                                value_140 = value_139.get()
                                _stmt_stack[-1].append(value_140)
                                value_141 = len(value_140.cells)
                                value_142 = int(value_141) & ((1 << 64) - 1)
                                value_143 = float(value_142)
                                value_144 = value_138 < value_143
                                value_145 = value_144
                                if value_144:
                                    value_146 = local_t2p_l1532_3de3f6f628_19
                                    if value_146 is None:
                                        raise PortableFault(1, None)
                                    value_147 = value_146.get()
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = local_t2p_l1535_5856fc5108_50
                                    value_149 = value_148
                                    if math.isnan(value_149):
                                        value_149 = 0
                                    elif math.isinf(value_149):
                                        value_149 = ((1 << 64) - 1) if value_149 > 0 else 0
                                    else:
                                        value_149 = int(value_149)
                                    value_150 = int(value_149) & ((1 << 64) - 1)
                                    if value_150 < 0 or value_150 >= len(value_147.cells):
                                        raise PortableFault(1, None)
                                    value_151 = value_147.cells[value_150].get()
                                    value_152 = value_151 >= 128.0
                                    value_145 = value_152
                                value_137 = value_145
                            if value_137:
                                _stmt_stack.append([])
                                try:
                                    value_153 = _Cell("t2p: localeCompare beyond ASCII needs ICU collation")
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_153)
                                    _stmt_stack[-1].append(value_154)
                                    _roots.operands[0].append(value_154)
                                    return value_154
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_155 = local_t2p_l1534_2f0126af09_49
                            value_156 = local_t2p_l1530_bff00b1b89_6
                            if value_156 is None:
                                raise PortableFault(1, None)
                            value_157 = value_156.get()
                            _stmt_stack[-1].append(value_157)
                            value_158 = len(value_157.cells)
                            value_159 = int(value_158) & ((1 << 64) - 1)
                            value_160 = float(value_159)
                            value_161 = value_155 == value_160
                            if value_161:
                                _stmt_stack.append([])
                                try:
                                    value_162 = -(1.0)
                                    value_163 = value_162
                                    value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_163,))
                                    _stmt_stack[-1].append(value_164)
                                    state._heap.poll()
                                    _roots.operands[0].append(value_164)
                                    return value_164
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_165 = local_t2p_l1535_5856fc5108_50
                            value_166 = local_t2p_l1532_3de3f6f628_19
                            if value_166 is None:
                                raise PortableFault(1, None)
                            value_167 = value_166.get()
                            _stmt_stack[-1].append(value_167)
                            value_168 = len(value_167.cells)
                            value_169 = int(value_168) & ((1 << 64) - 1)
                            value_170 = float(value_169)
                            value_171 = value_165 == value_170
                            if value_171:
                                _stmt_stack.append([])
                                try:
                                    value_172 = 1.0
                                    value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_172,))
                                    _stmt_stack[-1].append(value_173)
                                    state._heap.poll()
                                    _roots.operands[0].append(value_173)
                                    return value_173
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_174 = local_t2p_l1530_bff00b1b89_6
                            if value_174 is None:
                                raise PortableFault(1, None)
                            value_175 = value_174.get()
                            _stmt_stack[-1].append(value_175)
                            value_176 = local_t2p_l1534_2f0126af09_49
                            value_177 = value_176
                            if math.isnan(value_177):
                                value_177 = 0
                            elif math.isinf(value_177):
                                value_177 = ((1 << 64) - 1) if value_177 > 0 else 0
                            else:
                                value_177 = int(value_177)
                            value_178 = int(value_177) & ((1 << 64) - 1)
                            if value_178 < 0 or value_178 >= len(value_175.cells):
                                raise PortableFault(1, None)
                            value_179 = value_175.cells[value_178].get()
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_asciiPrimary_179262____0a38e73187(state, value_180)
                            local_t2p_l1537_806582c30e_181 = value_181
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_183 = local_t2p_l1532_3de3f6f628_19
                            if value_183 is None:
                                raise PortableFault(1, None)
                            value_184 = value_183.get()
                            _stmt_stack[-1].append(value_184)
                            value_185 = local_t2p_l1535_5856fc5108_50
                            value_186 = value_185
                            if math.isnan(value_186):
                                value_186 = 0
                            elif math.isinf(value_186):
                                value_186 = ((1 << 64) - 1) if value_186 > 0 else 0
                            else:
                                value_186 = int(value_186)
                            value_187 = int(value_186) & ((1 << 64) - 1)
                            if value_187 < 0 or value_187 >= len(value_184.cells):
                                raise PortableFault(1, None)
                            value_188 = value_184.cells[value_187].get()
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_asciiPrimary_179262____0a38e73187(state, value_189)
                            local_t2p_l1538_ad9b9c5e2f_190 = value_190
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_192 = local_t2p_l1537_806582c30e_181
                            value_193 = local_t2p_l1538_ad9b9c5e2f_190
                            value_194 = value_192 != value_193
                            if value_194:
                                _stmt_stack.append([])
                                try:
                                    value_195 = local_t2p_l1537_806582c30e_181
                                    value_196 = local_t2p_l1538_ad9b9c5e2f_190
                                    value_197 = value_195 < value_196
                                    if value_197:
                                        value_199 = -(1.0)
                                        value_198 = value_199
                                    else:
                                        value_198 = 1.0
                                    value_200 = value_198
                                    value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_200,))
                                    _stmt_stack[-1].append(value_201)
                                    state._heap.poll()
                                    _roots.operands[0].append(value_201)
                                    return value_201
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_202 = local_t2p_l1536_d8bb7059b9_51
                            value_203 = value_202 == 0.0
                            value_204 = value_203
                            if value_203:
                                value_205 = local_t2p_l1530_bff00b1b89_6
                                if value_205 is None:
                                    raise PortableFault(1, None)
                                value_206 = value_205.get()
                                _stmt_stack[-1].append(value_206)
                                value_207 = local_t2p_l1534_2f0126af09_49
                                value_208 = value_207
                                if math.isnan(value_208):
                                    value_208 = 0
                                elif math.isinf(value_208):
                                    value_208 = ((1 << 64) - 1) if value_208 > 0 else 0
                                else:
                                    value_208 = int(value_208)
                                value_209 = int(value_208) & ((1 << 64) - 1)
                                if value_209 < 0 or value_209 >= len(value_206.cells):
                                    raise PortableFault(1, None)
                                value_210 = value_206.cells[value_209].get()
                                value_211 = local_t2p_l1532_3de3f6f628_19
                                if value_211 is None:
                                    raise PortableFault(1, None)
                                value_212 = value_211.get()
                                _stmt_stack[-1].append(value_212)
                                value_213 = local_t2p_l1535_5856fc5108_50
                                value_214 = value_213
                                if math.isnan(value_214):
                                    value_214 = 0
                                elif math.isinf(value_214):
                                    value_214 = ((1 << 64) - 1) if value_214 > 0 else 0
                                else:
                                    value_214 = int(value_214)
                                value_215 = int(value_214) & ((1 << 64) - 1)
                                if value_215 < 0 or value_215 >= len(value_212.cells):
                                    raise PortableFault(1, None)
                                value_216 = value_212.cells[value_215].get()
                                value_217 = value_210 != value_216
                                value_204 = value_217
                            if value_204:
                                _stmt_stack.append([])
                                try:
                                    value_218 = local_t2p_l1530_bff00b1b89_6
                                    if value_218 is None:
                                        raise PortableFault(1, None)
                                    value_219 = value_218.get()
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = local_t2p_l1534_2f0126af09_49
                                    value_221 = value_220
                                    if math.isnan(value_221):
                                        value_221 = 0
                                    elif math.isinf(value_221):
                                        value_221 = ((1 << 64) - 1) if value_221 > 0 else 0
                                    else:
                                        value_221 = int(value_221)
                                    value_222 = int(value_221) & ((1 << 64) - 1)
                                    if value_222 < 0 or value_222 >= len(value_219.cells):
                                        raise PortableFault(1, None)
                                    value_223 = value_219.cells[value_222].get()
                                    value_224 = local_t2p_l1532_3de3f6f628_19
                                    if value_224 is None:
                                        raise PortableFault(1, None)
                                    value_225 = value_224.get()
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = local_t2p_l1535_5856fc5108_50
                                    value_227 = value_226
                                    if math.isnan(value_227):
                                        value_227 = 0
                                    elif math.isinf(value_227):
                                        value_227 = ((1 << 64) - 1) if value_227 > 0 else 0
                                    else:
                                        value_227 = int(value_227)
                                    value_228 = int(value_227) & ((1 << 64) - 1)
                                    if value_228 < 0 or value_228 >= len(value_225.cells):
                                        raise PortableFault(1, None)
                                    value_229 = value_225.cells[value_228].get()
                                    value_230 = value_223 > value_229
                                    if value_230:
                                        value_232 = -(1.0)
                                        value_231 = value_232
                                    else:
                                        value_231 = 1.0
                                    local_t2p_l1536_d8bb7059b9_51 = value_231
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_233 = local_t2p_l1534_2f0126af09_49
                            value_234 = value_233 + 1.0
                            local_t2p_l1534_2f0126af09_49 = value_234
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_235 = local_t2p_l1535_5856fc5108_50
                            value_236 = value_235 + 1.0
                            local_t2p_l1535_5856fc5108_50 = value_236
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__4156b325c0 = False
def fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__4156b325c0(state, local_t2p_l1606_9baef8b129_0):
    "Generated function: fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__4156b325c0"
    global _linked_fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__4156b325c0, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__4156b325c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__4156b325c0 = True
    with state._heap.frame(state, (local_t2p_l1606_9baef8b129_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1606_9baef8b129_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l1607_c66fa577de_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l1607_c66fa577de_4)
                    value_7 = value_6
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_stringToLowerCase_190341__715de3136e(state, value_3, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arraySpeciesCreate_197600_10e71a3f36 = False
def fn_t2p_rt_core_ts_arraySpeciesCreate_197600_10e71a3f36(state, local_t2p_l1692_eda90cdc6e_0, local_t2p_l1693_155f42afa1_1):
    "Generated function: fn_t2p_rt_core_ts_arraySpeciesCreate_197600_10e71a3f36"
    global _linked_fn_t2p_rt_core_ts_arraySpeciesCreate_197600_10e71a3f36, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arraySpeciesCreate_197600_10e71a3f36:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arraySpeciesCreate_197600_10e71a3f36 = True
    with state._heap.frame(state, (local_t2p_l1692_eda90cdc6e_0, local_t2p_l1693_155f42afa1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_3)
                state._heap.poll()
                local_t2p_l1694_652d4f0a7a_3 = _roots.bind(_Cell(value_3))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1692_eda90cdc6e_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsArray_65896____b400271095(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1692_eda90cdc6e_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("constructor")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l1694_652d4f0a7a_3.value = value_11
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1694_652d4f0a7a_3.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = value_12.tag
                        value_14 = value_13 == 7
                        if value_14:
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l1694_652d4f0a7a_3.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell("species")
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_19)
                                _stmt_stack[-1].append(value_20)
                                local_t2p_l1694_652d4f0a7a_3.value = value_20
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l1694_652d4f0a7a_3.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = value_21.tag
                                value_23 = value_22 == 1
                                if value_23:
                                    with _roots.heap.statement_context:
                                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_24)
                                        state._heap.poll()
                                        local_t2p_l1694_652d4f0a7a_3.value = value_24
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
                value_25 = local_t2p_l1694_652d4f0a7a_3.get()
                _stmt_stack[-1].append(value_25)
                value_26 = value_25.tag
                value_27 = value_26 == 0
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l1694_652d4f0a7a_3.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayGlobal_362892____636c57d1fb(state)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_30, value_32)
                    value_28 = value_33
                if value_28:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l1693_155f42afa1_1.get()
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsArrayHoles_63618____401319a026(state, value_35)
                            _stmt_stack[-1].append(value_36)
                            local_t2p_l1695_0aae7a2891_36 = value_36
                            _roots.scopes[-1].append(local_t2p_l1695_0aae7a2891_36)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_38 = local_t2p_l1692_eda90cdc6e_0.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = value_38.tag
                            value_40 = value_39 == 7
                            value_41 = value_40
                            if value_40:
                                value_42 = local_t2p_l1692_eda90cdc6e_0.get()
                                _stmt_stack[-1].append(value_42)
                                if value_42.tag != 7:
                                    raise PortableFault(1, None)
                                value_43 = value_42._read(0)
                                _stmt_stack[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = (value_44._fields[5].get() if value_44._addressed & (1 << 5) else value_44._fields[5])
                                _stmt_stack[-1].append(value_45)
                                value_46 = _storage._read_tag_1ace6f09ebc9cd(value_45, _roots.operands[-1])
                                value_47 = value_46 == 3
                                value_41 = value_47
                            value_48 = value_41
                            if value_41:
                                value_49 = local_t2p_l1695_0aae7a2891_36
                                value_50 = value_49.tag
                                value_51 = value_50 == 7
                                value_48 = value_51
                            value_52 = value_48
                            if value_48:
                                value_53 = local_t2p_l1695_0aae7a2891_36
                                if value_53.tag != 7:
                                    raise PortableFault(1, None)
                                value_54 = value_53._read(0)
                                _stmt_stack[-1].append(value_54)
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = (value_55._fields[5].get() if value_55._addressed & (1 << 5) else value_55._fields[5])
                                _stmt_stack[-1].append(value_56)
                                value_57 = _storage._read_tag_1ace6f09ebc9cd(value_56, _roots.operands[-1])
                                value_58 = value_57 == 3
                                value_52 = value_58
                            if value_52:
                                try:
                                    value_59 = None
                                    try:
                                        value_61 = local_t2p_l1695_0aae7a2891_36
                                        if value_61.tag != 7:
                                            raise PortableFault(1, None)
                                        value_62 = value_61._read(0)
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_63 = value_62.get()
                                        value_64 = (value_63._fields[5].get() if value_63._addressed & (1 << 5) else value_63._fields[5])
                                        if value_64.tag != 3:
                                            raise PortableFault(1, None)
                                        value_65 = value_64.cells[2].get()
                                        if value_65 is None:
                                            raise PortableFault(1, None)
                                        value_66 = value_65.get()
                                        value_60 = value_66
                                    except PortableFault as value_67:
                                        value_59 = value_67
                                        value_60 = None
                                    value_68 = local_t2p_l1692_eda90cdc6e_0.get()
                                    if value_68.tag != 7:
                                        raise PortableFault(1, None)
                                    value_69 = value_68._read(0)
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    value_71 = (value_70._fields[5].get() if value_70._addressed & (1 << 5) else value_70._fields[5])
                                    if value_71.tag != 3:
                                        raise PortableFault(1, None)
                                    value_72 = value_71.cells[2].get()
                                    if value_72 is None:
                                        raise PortableFault(1, None)
                                    value_73 = value_72.get()
                                    value_74 = (value_73._fields[1].get() if value_73._addressed & (1 << 1) else value_73._fields[1])
                                    if value_59 is not None:
                                        raise value_59
                                    value_60._cell(1).value = value_74
                                finally:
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
                            value_75 = local_t2p_l1695_0aae7a2891_36
                            _roots.operands[0].append(value_75)
                            return value_75
                        finally:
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
                value_76 = local_t2p_l1694_652d4f0a7a_3.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIsConstructor_102989____0bbcb8f225(state, value_77)
                value_79 = not (value_78)
                if value_79:
                    _stmt_stack.append([])
                    try:
                        value_80 = _Cell("object.constructor[Symbol.species] is not a constructor")
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_80)
                        _stmt_stack[-1].append(value_81)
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
                value_82 = local_t2p_l1694_652d4f0a7a_3.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l1693_155f42afa1_1.get()
                        value_85 = value_84
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_85,))
                        _stmt_stack[-1].append(value_86)
                        state._heap.poll()
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _roots.keep(_Vector([value_87], 1))
                        local_t2p_l1696_7c082f9cd6_88 = _roots.bind(_Cell(value_88))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = _roots.keep(local_t2p_l1696_7c082f9cd6_88)
                    value_91 = value_90
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_83, value_92)
                _stmt_stack[-1].append(value_93)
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

_linked_fn_t2p_rt_core_ts_arrayForEach_202575____8164711ce4 = False
def fn_t2p_rt_core_ts_arrayForEach_202575____8164711ce4(state, local_t2p_l1760_a56754c5c5_0, local_t2p_l1761_226bbb179e_1):
    "Generated function: fn_t2p_rt_core_ts_arrayForEach_202575____8164711ce4"
    global _linked_fn_t2p_rt_core_ts_arrayForEach_202575____8164711ce4, unit_3d0c4d3b503e, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayForEach_202575____8164711ce4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayForEach_202575____8164711ce4 = True
    with state._heap.frame(state, (local_t2p_l1760_a56754c5c5_0, local_t2p_l1761_226bbb179e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1760_a56754c5c5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l1762_7b5c061821_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1761_226bbb179e_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1763_196a0fa073_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1763_196a0fa073_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1763_196a0fa073_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_requireCallable_193586____04018d2d82(state, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1761_226bbb179e_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(1.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1764_761977bbe0_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1764_761977bbe0_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1765_66a86edfd2_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_21 = local_t2p_l1765_66a86edfd2_19
                            value_22 = local_t2p_l1762_7b5c061821_5
                            value_23 = value_21 < value_22
                            value_24 = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_24:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l1760_a56754c5c5_0.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                with _roots.heap.scope_context:
                                    try:
                                        value_27 = local_t2p_l1765_66a86edfd2_19
                                        local_t2p_l1766_b803a03842_27 = value_27
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_29 = local_t2p_l1766_b803a03842_27
                                    value_30 = value_29 == 0.0
                                    if value_30:
                                        value_31 = "0"
                                    else:
                                        value_32 = local_t2p_l1766_b803a03842_27
                                        value_33 = _roots.keep(_t2p_float_text(value_32, 64, "Decimal"))
                                        value_31 = value_33
                                    value_34 = _roots.keep(value_31)
                                value_35 = "" + value_34
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_26, value_36)
                                if value_37:
                                    with _roots.heap.statement_context:
                                        value_38 = local_t2p_l1763_196a0fa073_10
                                        value_39 = _Cell(value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = local_t2p_l1764_761977bbe0_18
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        def value_42():
                                            nonlocal local_t2p_l1762_7b5c061821_5, local_t2p_l1765_66a86edfd2_19
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_43 = local_t2p_l1760_a56754c5c5_0.get()
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = _Cell(value_43)
                                                    _stmt_stack[-1].append(value_44)
                                                    value_45 = local_t2p_l1765_66a86edfd2_19
                                                    value_46 = _Cell(value_45)
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_44, value_46)
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = _Cell(value_47)
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = local_t2p_l1765_66a86edfd2_19
                                                    value_50 = value_49
                                                    value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_50,))
                                                    _stmt_stack[-1].append(value_51)
                                                    state._heap.poll()
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = local_t2p_l1760_a56754c5c5_0.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = _roots.keep(_Vector([value_48, value_52, value_54], 3))
                                                    local_t2p_l1767_da81caf929_55 = _roots.bind(_Cell(value_55))
                                                value_57 = _roots.keep(local_t2p_l1767_da81caf929_55)
                                                value_58 = value_57
                                            return value_58
                                        value_59 = _roots.keep(value_42())
                                        value_60 = _Cell(value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_39, value_41, value_60)
                                        _stmt_stack[-1].append(value_61)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_62 = local_t2p_l1765_66a86edfd2_19
                                value_63 = value_62 + 1.0
                                local_t2p_l1765_66a86edfd2_19 = value_63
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
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_64)
                state._heap.poll()
                _roots.operands[0].append(value_64)
                return value_64
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arraySplice_209515____48f0456cb4 = False
def fn_t2p_rt_core_ts_arraySplice_209515____48f0456cb4(state, local_t2p_l1874_3c5f62cc84_0, local_t2p_l1875_b917b22da8_1):
    "Generated function: fn_t2p_rt_core_ts_arraySplice_209515____48f0456cb4"
    global _linked_fn_t2p_rt_core_ts_arraySplice_209515____48f0456cb4, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arraySplice_209515____48f0456cb4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arraySplice_209515____48f0456cb4 = True
    with state._heap.frame(state, (local_t2p_l1874_3c5f62cc84_0, local_t2p_l1875_b917b22da8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_3)
                state._heap.poll()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l1874_3c5f62cc84_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _roots.keep(_Vector([value_8], 1))
                        local_t2p_l1876_600a8ef9d1_9 = _roots.bind(_Cell(value_9))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l1876_600a8ef9d1_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa(state, value_4, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1877_7db9bedb31_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1877_7db9bedb31_14.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("length")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_20)
                local_t2p_l1878_8fe7fe1461_21 = value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l1878_8fe7fe1461_21
                value_24 = value_23 < 0.0
                if value_24:
                    try:
                        local_t2p_l1878_8fe7fe1461_21 = 0.0
                    finally:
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
                value_25 = local_t2p_l1878_8fe7fe1461_21
                value_26 = value_25 > 9007199254740991.0
                if value_26:
                    try:
                        local_t2p_l1878_8fe7fe1461_21 = 9007199254740991.0
                    finally:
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
                value_27 = local_t2p_l1875_b917b22da8_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(0.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l1878_8fe7fe1461_21
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_relativeIndex_193847____def083395e(state, value_31, value_33, value_34)
                local_t2p_l1879_d1454baf46_35 = value_35
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l1875_b917b22da8_1.get()
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = len(value_38.cells)
                value_40 = int(value_39) & ((1 << 64) - 1)
                value_41 = float(value_40)
                value_42 = value_41 > 2.0
                if value_42:
                    value_44 = local_t2p_l1875_b917b22da8_1.get()
                    _stmt_stack[-1].append(value_44)
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    _stmt_stack[-1].append(value_45)
                    value_46 = len(value_45.cells)
                    value_47 = int(value_46) & ((1 << 64) - 1)
                    value_48 = float(value_47)
                    value_49 = value_48 - 2.0
                    value_43 = value_49
                else:
                    value_43 = 0.0
                local_t2p_l1880_657ac10569_49 = value_43
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1881_7b0c7ba553_50 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l1875_b917b22da8_1.get()
                _stmt_stack[-1].append(value_52)
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _stmt_stack[-1].append(value_53)
                value_54 = len(value_53.cells)
                value_55 = int(value_54) & ((1 << 64) - 1)
                value_56 = float(value_55)
                value_57 = value_56 == 1.0
                if value_57:
                    try:
                        value_58 = local_t2p_l1878_8fe7fe1461_21
                        value_59 = local_t2p_l1879_d1454baf46_35
                        value_60 = value_58 - value_59
                        local_t2p_l1881_7b0c7ba553_50 = value_60
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l1875_b917b22da8_1.get()
                        _stmt_stack[-1].append(value_61)
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = len(value_62.cells)
                        value_64 = int(value_63) & ((1 << 64) - 1)
                        value_65 = float(value_64)
                        value_66 = value_65 > 1.0
                        if value_66:
                            _stmt_stack.append([])
                            try:
                                value_67 = local_t2p_l1875_b917b22da8_1.get()
                                _stmt_stack[-1].append(value_67)
                                if value_67 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_67.get()
                                _stmt_stack[-1].append(value_68)
                                value_69 = 1.0
                                if math.isnan(value_69):
                                    value_69 = 0
                                elif math.isinf(value_69):
                                    value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                                else:
                                    value_69 = int(value_69)
                                value_70 = int(value_69) & ((1 << 64) - 1)
                                if value_70 < 0 or value_70 >= len(value_68.cells):
                                    raise PortableFault(1, None)
                                value_71 = value_68.cells[value_70].get()
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_72)
                                local_t2p_l1881_7b0c7ba553_50 = value_73
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_74 = local_t2p_l1881_7b0c7ba553_50
                                value_75 = value_74 < 0.0
                                if value_75:
                                    try:
                                        local_t2p_l1881_7b0c7ba553_50 = 0.0
                                    finally:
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
                                value_76 = local_t2p_l1881_7b0c7ba553_50
                                value_77 = local_t2p_l1878_8fe7fe1461_21
                                value_78 = local_t2p_l1879_d1454baf46_35
                                value_79 = value_77 - value_78
                                value_80 = value_76 > value_79
                                if value_80:
                                    try:
                                        value_81 = local_t2p_l1878_8fe7fe1461_21
                                        value_82 = local_t2p_l1879_d1454baf46_35
                                        value_83 = value_81 - value_82
                                        local_t2p_l1881_7b0c7ba553_50 = value_83
                                    finally:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = local_t2p_l1878_8fe7fe1461_21
                value_85 = local_t2p_l1880_657ac10569_49
                value_86 = value_84 + value_85
                value_87 = local_t2p_l1881_7b0c7ba553_50
                value_88 = value_86 - value_87
                value_89 = value_88 > 9007199254740991.0
                if value_89:
                    _stmt_stack.append([])
                    try:
                        value_90 = _Cell("Invalid array length")
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_90)
                        _stmt_stack[-1].append(value_91)
                        _roots.operands[0].append(value_91)
                        return value_91
                    except (_Return, _Thrown) as _stmt_error:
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
                value_92 = local_t2p_l1877_7db9bedb31_14.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l1881_7b0c7ba553_50
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = fn_t2p_rt_core_ts_arraySpeciesCreate_197600_10e71a3f36(state, value_93, value_95)
                _stmt_stack[-1].append(value_96)
                local_t2p_l1882_24408d83c1_96 = _roots.bind(_Cell(value_96))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l1883_7eedaf20ca_97 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_99 = local_t2p_l1883_7eedaf20ca_97
                            value_100 = local_t2p_l1881_7b0c7ba553_50
                            value_101 = value_99 < value_100
                            value_102 = value_101
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_102:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_103 = local_t2p_l1879_d1454baf46_35
                                            value_104 = local_t2p_l1883_7eedaf20ca_97
                                            value_105 = value_103 + value_104
                                            local_t2p_l1884_e2935acd67_105 = value_105
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_107 = local_t2p_l1884_e2935acd67_105
                                        value_108 = value_107 == 0.0
                                        if value_108:
                                            value_109 = "0"
                                        else:
                                            value_110 = local_t2p_l1884_e2935acd67_105
                                            value_111 = _roots.keep(_t2p_float_text(value_110, 64, "Decimal"))
                                            value_109 = value_111
                                        value_112 = _roots.keep(value_109)
                                    value_113 = "" + value_112
                                    value_114 = value_113
                                    value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                                    _stmt_stack[-1].append(value_115)
                                    state._heap.poll()
                                    local_t2p_l1885_76ecdb8310_115 = _roots.bind(_Cell(value_115))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_117 = local_t2p_l1877_7db9bedb31_14.get()
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = local_t2p_l1885_76ecdb8310_115.get()
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_232313f05355.fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7(state, value_118, value_120)
                                    if value_121:
                                        def value_122():
                                            nonlocal local_t2p_l1878_8fe7fe1461_21, local_t2p_l1879_d1454baf46_35, local_t2p_l1880_657ac10569_49, local_t2p_l1881_7b0c7ba553_50, local_t2p_l1883_7eedaf20ca_97
                                            with _roots.heap.statement_context:
                                                value_123 = local_t2p_l1882_24408d83c1_96.get()
                                                _stmt_stack[-1].append(value_123)
                                                value_124 = _Cell(value_123)
                                                _stmt_stack[-1].append(value_124)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_125 = local_t2p_l1883_7eedaf20ca_97
                                                        local_t2p_l1886_7ac3c057ab_125 = value_125
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_127 = local_t2p_l1886_7ac3c057ab_125
                                                    value_128 = value_127 == 0.0
                                                    if value_128:
                                                        value_129 = "0"
                                                    else:
                                                        value_130 = local_t2p_l1886_7ac3c057ab_125
                                                        value_131 = _roots.keep(_t2p_float_text(value_130, 64, "Decimal"))
                                                        value_129 = value_131
                                                    value_132 = _roots.keep(value_129)
                                                value_133 = "" + value_132
                                                value_134 = value_133
                                                value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                                                _stmt_stack[-1].append(value_135)
                                                state._heap.poll()
                                                value_136 = _Cell(value_135)
                                                _stmt_stack[-1].append(value_136)
                                                value_137 = local_t2p_l1877_7db9bedb31_14.get()
                                                _stmt_stack[-1].append(value_137)
                                                value_138 = _Cell(value_137)
                                                _stmt_stack[-1].append(value_138)
                                                value_139 = local_t2p_l1885_76ecdb8310_115.get()
                                                _stmt_stack[-1].append(value_139)
                                                value_140 = _Cell(value_139)
                                                _stmt_stack[-1].append(value_140)
                                                value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_138, value_140)
                                                _stmt_stack[-1].append(value_141)
                                                value_142 = _Cell(value_141)
                                                _stmt_stack[-1].append(value_142)
                                                value_143 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_124, value_136, value_142)
                                        value_122()
                                    else:
                                        def value_144():
                                            nonlocal local_t2p_l1878_8fe7fe1461_21, local_t2p_l1879_d1454baf46_35, local_t2p_l1880_657ac10569_49, local_t2p_l1881_7b0c7ba553_50, local_t2p_l1883_7eedaf20ca_97
                                            _stmt_stack.append([])
                                            try:
                                                value_145 = local_t2p_l1882_24408d83c1_96.get()
                                                _stmt_stack[-1].append(value_145)
                                                value_146 = _Cell(value_145)
                                                _stmt_stack[-1].append(value_146)
                                                value_147 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_missingArraySpeciesElemen_215d1f68e3(state, value_146)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_144()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_148 = local_t2p_l1883_7eedaf20ca_97
                                value_149 = value_148 + 1.0
                                local_t2p_l1883_7eedaf20ca_97 = value_149
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_150 = local_t2p_l1882_24408d83c1_96.get()
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell("length")
                _stmt_stack[-1].append(value_152)
                value_153 = local_t2p_l1881_7b0c7ba553_50
                value_154 = value_153
                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_154,))
                _stmt_stack[-1].append(value_155)
                state._heap.poll()
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_151, value_152, value_156)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_158 = local_t2p_l1877_7db9bedb31_14.get()
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = local_t2p_l1878_8fe7fe1461_21
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = local_t2p_l1879_d1454baf46_35
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = local_t2p_l1881_7b0c7ba553_50
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = local_t2p_l1880_657ac10569_49
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayMoveTail_207410____9e07e5f834(state, value_159, value_161, value_163, value_165, value_167)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1887_e8d24eeff2_168 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_170 = local_t2p_l1887_e8d24eeff2_168
                            value_171 = local_t2p_l1880_657ac10569_49
                            value_172 = value_170 < value_171
                            value_173 = value_172
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_173:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_174 = local_t2p_l1877_7db9bedb31_14.get()
                                _stmt_stack[-1].append(value_174)
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = local_t2p_l1879_d1454baf46_35
                                value_177 = local_t2p_l1887_e8d24eeff2_168
                                value_178 = value_176 + value_177
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = local_t2p_l1875_b917b22da8_1.get()
                                _stmt_stack[-1].append(value_180)
                                if value_180 is None:
                                    raise PortableFault(1, None)
                                value_181 = value_180.get()
                                _stmt_stack[-1].append(value_181)
                                value_182 = local_t2p_l1887_e8d24eeff2_168
                                value_183 = value_182 + 2.0
                                value_184 = value_183
                                if math.isnan(value_184):
                                    value_184 = 0
                                elif math.isinf(value_184):
                                    value_184 = ((1 << 64) - 1) if value_184 > 0 else 0
                                else:
                                    value_184 = int(value_184)
                                value_185 = int(value_184) & ((1 << 64) - 1)
                                if value_185 < 0 or value_185 >= len(value_181.cells):
                                    raise PortableFault(1, None)
                                value_186 = value_181.cells[value_185].get()
                                _stmt_stack[-1].append(value_186)
                                value_187 = _Cell(value_186)
                                _stmt_stack[-1].append(value_187)
                                value_188 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSetIndex_56206____4b5269c18b(state, value_175, value_179, value_187)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_189 = local_t2p_l1887_e8d24eeff2_168
                                value_190 = value_189 + 1.0
                                local_t2p_l1887_e8d24eeff2_168 = value_190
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
                value_191 = local_t2p_l1877_7db9bedb31_14.get()
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell("length")
                _stmt_stack[-1].append(value_193)
                value_194 = local_t2p_l1878_8fe7fe1461_21
                value_195 = local_t2p_l1881_7b0c7ba553_50
                value_196 = value_194 - value_195
                value_197 = local_t2p_l1880_657ac10569_49
                value_198 = value_196 + value_197
                value_199 = value_198
                value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_199,))
                _stmt_stack[-1].append(value_200)
                state._heap.poll()
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_192, value_193, value_201)
            except (_Return, _Thrown) as _stmt_error:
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
                value_203 = local_t2p_l1882_24408d83c1_96.get()
                _roots.operands[0].append(value_203)
                return value_203
            finally:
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

_linked_fn_t2p_rt_core_ts_sortGallopLeft_216719____dd1af1d468 = False
def fn_t2p_rt_core_ts_sortGallopLeft_216719____dd1af1d468(state, local_t2p_l1961_2b72974e14_0, local_t2p_l1962_a090753d35_1, local_t2p_l1963_76f0b6ca26_2, local_t2p_l1964_7d83f17a53_3, local_t2p_l1965_cec1d26e1f_4, local_t2p_l1966_03eb18d02c_5) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortGallopLeft_216719____dd1af1d468"
    global _linked_fn_t2p_rt_core_ts_sortGallopLeft_216719____dd1af1d468, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_sortGallopLeft_216719____dd1af1d468:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_sortGallopLeft_216719____dd1af1d468 = True
    with state._heap.frame(state, (local_t2p_l1961_2b72974e14_0, local_t2p_l1962_a090753d35_1, local_t2p_l1963_76f0b6ca26_2, local_t2p_l1964_7d83f17a53_3, local_t2p_l1965_cec1d26e1f_4, local_t2p_l1966_03eb18d02c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l1967_f4d726422e_6 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1968_aa7fe8e065_7 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1961_2b72974e14_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1962_a090753d35_1.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1964_7d83f17a53_3.get()
                value_14 = local_t2p_l1966_03eb18d02c_5.get()
                value_15 = value_13 + value_14
                value_16 = value_15
                if math.isnan(value_16):
                    value_16 = 0
                elif math.isinf(value_16):
                    value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                else:
                    value_16 = int(value_16)
                value_17 = int(value_16) & ((1 << 64) - 1)
                if value_17 < 0 or value_17 >= len(value_12.cells):
                    raise PortableFault(1, None)
                value_18 = value_12.cells[value_17].get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1963_76f0b6ca26_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_sortCompare_213898____0c32be0910(state, value_10, value_19, value_21)
                value_23 = value_22 < 0.0
                if value_23:
                    try:
                        value_24 = local_t2p_l1965_cec1d26e1f_4.get()
                        value_25 = local_t2p_l1966_03eb18d02c_5.get()
                        value_26 = value_24 - value_25
                        local_t2p_l1969_f58017f353_26 = value_26
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_28 = local_t2p_l1968_aa7fe8e065_7
                                value_29 = local_t2p_l1969_f58017f353_26
                                value_30 = value_28 < value_29
                                value_31 = value_30
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_31:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l1961_2b72974e14_0.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l1962_a090753d35_1.get()
                                    _stmt_stack[-1].append(value_34)
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l1964_7d83f17a53_3.get()
                                    value_37 = local_t2p_l1966_03eb18d02c_5.get()
                                    value_38 = value_36 + value_37
                                    value_39 = local_t2p_l1968_aa7fe8e065_7
                                    value_40 = value_38 + value_39
                                    value_41 = value_40
                                    if math.isnan(value_41):
                                        value_41 = 0
                                    elif math.isinf(value_41):
                                        value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                    else:
                                        value_41 = int(value_41)
                                    value_42 = int(value_41) & ((1 << 64) - 1)
                                    if value_42 < 0 or value_42 >= len(value_35.cells):
                                        raise PortableFault(1, None)
                                    value_43 = value_35.cells[value_42].get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l1963_76f0b6ca26_2.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_sortCompare_213898____0c32be0910(state, value_33, value_44, value_46)
                                    value_48 = value_47 >= 0.0
                                    if value_48:
                                        def value_49():
                                            nonlocal local_t2p_l1967_f4d726422e_6, local_t2p_l1968_aa7fe8e065_7, local_t2p_l1969_f58017f353_26
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_49()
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
                                    value_50 = local_t2p_l1968_aa7fe8e065_7
                                    local_t2p_l1967_f4d726422e_6 = value_50
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_51 = local_t2p_l1968_aa7fe8e065_7
                                    value_52 = value_51 * 2.0
                                    value_53 = value_52 + 1.0
                                    local_t2p_l1968_aa7fe8e065_7 = value_53
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l1968_aa7fe8e065_7
                        value_55 = local_t2p_l1969_f58017f353_26
                        value_56 = value_54 > value_55
                        if value_56:
                            try:
                                value_57 = local_t2p_l1969_f58017f353_26
                                local_t2p_l1968_aa7fe8e065_7 = value_57
                            finally:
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
                        value_58 = local_t2p_l1967_f4d726422e_6
                        value_59 = local_t2p_l1966_03eb18d02c_5.get()
                        value_60 = value_58 + value_59
                        local_t2p_l1967_f4d726422e_6 = value_60
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_61 = local_t2p_l1968_aa7fe8e065_7
                        value_62 = local_t2p_l1966_03eb18d02c_5.get()
                        value_63 = value_61 + value_62
                        local_t2p_l1968_aa7fe8e065_7 = value_63
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    try:
                        value_64 = local_t2p_l1966_03eb18d02c_5.get()
                        value_65 = value_64 + 1.0
                        local_t2p_l1970_b71adb3bff_65 = value_65
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_67 = local_t2p_l1968_aa7fe8e065_7
                                value_68 = local_t2p_l1970_b71adb3bff_65
                                value_69 = value_67 < value_68
                                value_70 = value_69
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_70:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_71 = local_t2p_l1961_2b72974e14_0.get()
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = local_t2p_l1962_a090753d35_1.get()
                                    _stmt_stack[-1].append(value_73)
                                    if value_73 is None:
                                        raise PortableFault(1, None)
                                    value_74 = value_73.get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l1964_7d83f17a53_3.get()
                                    value_76 = local_t2p_l1966_03eb18d02c_5.get()
                                    value_77 = value_75 + value_76
                                    value_78 = local_t2p_l1968_aa7fe8e065_7
                                    value_79 = value_77 - value_78
                                    value_80 = value_79
                                    if math.isnan(value_80):
                                        value_80 = 0
                                    elif math.isinf(value_80):
                                        value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                                    else:
                                        value_80 = int(value_80)
                                    value_81 = int(value_80) & ((1 << 64) - 1)
                                    if value_81 < 0 or value_81 >= len(value_74.cells):
                                        raise PortableFault(1, None)
                                    value_82 = value_74.cells[value_81].get()
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = local_t2p_l1963_76f0b6ca26_2.get()
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_eb829ee37b31.fn_t2p_rt_core_ts_sortCompare_213898____0c32be0910(state, value_72, value_83, value_85)
                                    value_87 = value_86 < 0.0
                                    if value_87:
                                        def value_88():
                                            nonlocal local_t2p_l1967_f4d726422e_6, local_t2p_l1968_aa7fe8e065_7, local_t2p_l1970_b71adb3bff_65
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_88()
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
                                    value_89 = local_t2p_l1968_aa7fe8e065_7
                                    local_t2p_l1967_f4d726422e_6 = value_89
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_90 = local_t2p_l1968_aa7fe8e065_7
                                    value_91 = value_90 * 2.0
                                    value_92 = value_91 + 1.0
                                    local_t2p_l1968_aa7fe8e065_7 = value_92
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l1968_aa7fe8e065_7
                        value_94 = local_t2p_l1970_b71adb3bff_65
                        value_95 = value_93 > value_94
                        if value_95:
                            try:
                                value_96 = local_t2p_l1970_b71adb3bff_65
                                local_t2p_l1968_aa7fe8e065_7 = value_96
                            finally:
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
                        value_97 = local_t2p_l1967_f4d726422e_6
                        local_t2p_l1971_717629dd55_97 = value_97
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_99 = local_t2p_l1966_03eb18d02c_5.get()
                        value_100 = local_t2p_l1968_aa7fe8e065_7
                        value_101 = value_99 - value_100
                        local_t2p_l1967_f4d726422e_6 = value_101
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_102 = local_t2p_l1966_03eb18d02c_5.get()
                        value_103 = local_t2p_l1971_717629dd55_97
                        value_104 = value_102 - value_103
                        local_t2p_l1968_aa7fe8e065_7 = value_104
                    finally:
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
            try:
                value_105 = local_t2p_l1967_f4d726422e_6
                value_106 = value_105 + 1.0
                local_t2p_l1967_f4d726422e_6 = value_106
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_107 = local_t2p_l1967_f4d726422e_6
                        value_108 = local_t2p_l1968_aa7fe8e065_7
                        value_109 = value_107 < value_108
                        value_110 = value_109
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_110:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_111 = local_t2p_l1967_f4d726422e_6
                            value_112 = local_t2p_l1968_aa7fe8e065_7
                            value_113 = local_t2p_l1967_f4d726422e_6
                            value_114 = value_112 - value_113
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortHalf_214579____a7025aecf4(state, value_115)
                            value_117 = value_111 + value_116
                            local_t2p_l1972_777f13de07_117 = value_117
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_119 = local_t2p_l1961_2b72974e14_0.get()
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = local_t2p_l1962_a090753d35_1.get()
                            _stmt_stack[-1].append(value_121)
                            if value_121 is None:
                                raise PortableFault(1, None)
                            value_122 = value_121.get()
                            _stmt_stack[-1].append(value_122)
                            value_123 = local_t2p_l1964_7d83f17a53_3.get()
                            value_124 = local_t2p_l1972_777f13de07_117
                            value_125 = value_123 + value_124
                            value_126 = value_125
                            if math.isnan(value_126):
                                value_126 = 0
                            elif math.isinf(value_126):
                                value_126 = ((1 << 64) - 1) if value_126 > 0 else 0
                            else:
                                value_126 = int(value_126)
                            value_127 = int(value_126) & ((1 << 64) - 1)
                            if value_127 < 0 or value_127 >= len(value_122.cells):
                                raise PortableFault(1, None)
                            value_128 = value_122.cells[value_127].get()
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = local_t2p_l1963_76f0b6ca26_2.get()
                            _stmt_stack[-1].append(value_130)
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = unit_eb829ee37b31.fn_t2p_rt_core_ts_sortCompare_213898____0c32be0910(state, value_120, value_129, value_131)
                            value_133 = value_132 < 0.0
                            if value_133:
                                try:
                                    value_134 = local_t2p_l1972_777f13de07_117
                                    value_135 = value_134 + 1.0
                                    local_t2p_l1967_f4d726422e_6 = value_135
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                try:
                                    value_136 = local_t2p_l1972_777f13de07_117
                                    local_t2p_l1968_aa7fe8e065_7 = value_136
                                finally:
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_137 = local_t2p_l1968_aa7fe8e065_7
                return value_137
            finally:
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

_linked_fn_t2p_rt_core_ts_sortLength_227900____1cf1c9ae87 = False
def fn_t2p_rt_core_ts_sortLength_227900____1cf1c9ae87(state, local_t2p_l2056_5152425bb9_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortLength_227900____1cf1c9ae87"
    global _linked_fn_t2p_rt_core_ts_sortLength_227900____1cf1c9ae87, unit_8bbb157562b1, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_sortLength_227900____1cf1c9ae87:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_sortLength_227900____1cf1c9ae87 = True
    with state._heap.frame(state, (local_t2p_l2056_5152425bb9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2056_5152425bb9_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("length")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_6)
                local_t2p_l2057_144e9cf091_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2057_144e9cf091_7
                value_10 = value_9 < 0.0
                if value_10:
                    try:
                        local_t2p_l2057_144e9cf091_7 = 0.0
                    finally:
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
                value_11 = local_t2p_l2057_144e9cf091_7
                value_12 = value_11 > 9007199254740991.0
                if value_12:
                    try:
                        local_t2p_l2057_144e9cf091_7 = 9007199254740991.0
                    finally:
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
                value_13 = local_t2p_l2057_144e9cf091_7
                return value_13
            finally:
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

_linked_fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330 = False
def fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330(state, local_t2p_l2227_2bd3d90331_0, local_t2p_l2228_f8682416b5_1):
    "Generated function: fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330"
    global _linked_fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330, unit_232313f05355, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330 = True
    with state._heap.frame(state, (local_t2p_l2227_2bd3d90331_0, local_t2p_l2228_f8682416b5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2227_2bd3d90331_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l2228_f8682416b5_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2229_0b4e5c2943_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2229_0b4e5c2943_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2229_0b4e5c2943_7
                value_10 = value_9.tag
                value_11 = value_10 == 0
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l2229_0b4e5c2943_7
                    value_14 = value_13.tag
                    value_15 = value_14 == 1
                    value_12 = value_15
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_16)
                        state._heap.poll()
                        _roots.operands[0].append(value_16)
                        return value_16
                    except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l2229_0b4e5c2943_7
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_18)
                value_20 = not (value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l2228_f8682416b5_1.get()
                        value_22 = value_21 == "apply"
                        value_23 = value_22
                        if not value_22:
                            value_24 = local_t2p_l2228_f8682416b5_1.get()
                            value_25 = value_24 == "construct"
                            value_23 = value_25
                        if value_23:
                            _stmt_stack.append([])
                            try:
                                value_26 = _Cell("t2p: noncallable Proxy call/construct traps need original callsite diagnostics")
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_26)
                                _stmt_stack[-1].append(value_27)
                                _roots.operands[0].append(value_27)
                                return value_27
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = local_t2p_l2229_0b4e5c2943_7
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakDiagnostic_289985____f9e18bc851(state, value_29)
                        value_31 = "'" + value_30
                        value_32 = value_31 + "' returned for property '"
                        value_33 = local_t2p_l2228_f8682416b5_1.get()
                        value_34 = value_32 + value_33
                        value_35 = value_34 + "' of object '"
                        value_36 = local_t2p_l2227_2bd3d90331_0.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakDiagnostic_289985____f9e18bc851(state, value_37)
                        value_39 = value_35 + value_38
                        value_40 = value_39 + "' is not a function"
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_41)
                        _stmt_stack[-1].append(value_42)
                        _roots.operands[0].append(value_42)
                        return value_42
                    except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l2229_0b4e5c2943_7
                _roots.operands[0].append(value_43)
                return value_43
            finally:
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

def fn_t2p_rt_core_ts_proxyArgumentArray_250539_c3972141f3(state, local_t2p_l2271_6e7c434a92_0):
    "Generated function: fn_t2p_rt_core_ts_proxyArgumentArray_250539_c3972141f3"
    with state._heap.frame(state, (local_t2p_l2271_6e7c434a92_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l2272_3a3034b26b_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l2272_3a3034b26b_2)
                    value_5 = value_4
                local_t2p_l2273_27c24d3fb4_5 = value_5
                _roots.scopes[-1].append(local_t2p_l2273_27c24d3fb4_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2274_fd9289a24d_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l2274_fd9289a24d_6
                            value_9 = local_t2p_l2271_6e7c434a92_0.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_8 < value_13
                            value_15 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_15:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l2273_27c24d3fb4_5
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l2271_6e7c434a92_0.get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l2274_fd9289a24d_6
                                value_21 = value_20
                                if math.isnan(value_21):
                                    value_21 = 0
                                elif math.isinf(value_21):
                                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                                else:
                                    value_21 = int(value_21)
                                value_22 = int(value_21) & ((1 << 64) - 1)
                                if value_22 < 0 or value_22 >= len(value_19.cells):
                                    raise PortableFault(1, None)
                                value_23 = value_19.cells[value_22].get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = value_17.capacity
                                try:
                                    value_17.cells.append(_Cell(value_23))
                                    value_25 = len(value_17.cells)
                                    value_17.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
                                    if value_17.capacity != value_24:
                                        value_17.owner = object()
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
                                value_26 = local_t2p_l2274_fd9289a24d_6
                                value_27 = value_26 + 1.0
                                local_t2p_l2274_fd9289a24d_6 = value_27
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
                value_28 = local_t2p_l2273_27c24d3fb4_5
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_29)
                _stmt_stack[-1].append(value_30)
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

_linked_fn_t2p_rt_core_ts_proxyDescriptor_251549____0e90a327d1 = False
def fn_t2p_rt_core_ts_proxyDescriptor_251549____0e90a327d1(state, local_t2p_l2292_b2ab7afeb7_0, local_t2p_l2293_7ff8aea2ec_1):
    "Generated function: fn_t2p_rt_core_ts_proxyDescriptor_251549____0e90a327d1"
    global _linked_fn_t2p_rt_core_ts_proxyDescriptor_251549____0e90a327d1, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyDescriptor_251549____0e90a327d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyDescriptor_251549____0e90a327d1 = True
    with state._heap.frame(state, (local_t2p_l2292_b2ab7afeb7_0, local_t2p_l2293_7ff8aea2ec_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2292_b2ab7afeb7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("getOwnPropertyDescriptor")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyState_245526____45aaa0bff3(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2294_fa6268923a_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2294_fa6268923a_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l2294_fa6268923a_6
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                local_t2p_l2295_2ec9f2604d_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2295_2ec9f2604d_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = local_t2p_l2294_fa6268923a_6
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                local_t2p_l2296_d3d0ec5a00_14 = value_14
                _roots.scopes[-1].append(local_t2p_l2296_d3d0ec5a00_14)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2296_d3d0ec5a00_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("getOwnPropertyDescriptor")
                _stmt_stack[-1].append(value_18)
                value_19 = fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l2297_0ef6dc4434_19 = value_19
                _roots.scopes[-1].append(local_t2p_l2297_0ef6dc4434_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l2297_0ef6dc4434_19
                value_22 = value_21.tag
                value_23 = value_22 == 0
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_24)
                        state._heap.poll()
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = local_t2p_l2295_2ec9f2604d_10
                                value_27 = _Cell(value_26)
                                value_28 = local_t2p_l2293_7ff8aea2ec_1.get()
                                value_29 = _Cell(value_28)
                                value_30 = _Vector([value_27, value_29], 2)
                                local_t2p_l2298_63e6832a76_30 = _roots.bind(_Cell(value_30))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = _roots.keep(local_t2p_l2298_63e6832a76_30)
                            value_33 = value_32
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5(state, value_25, value_34)
                        _stmt_stack[-1].append(value_35)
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
                value_36 = local_t2p_l2297_0ef6dc4434_19
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l2296_d3d0ec5a00_14
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                with _roots.heap.scope_context:
                    try:
                        value_40 = local_t2p_l2295_2ec9f2604d_10
                        value_41 = _Cell(value_40)
                        value_42 = local_t2p_l2293_7ff8aea2ec_1.get()
                        value_43 = _Cell(value_42)
                        value_44 = _Vector([value_41, value_43], 2)
                        local_t2p_l2299_4284c996c6_44 = _roots.bind(_Cell(value_44))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = _roots.keep(local_t2p_l2299_4284c996c6_44)
                    value_47 = value_46
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_37, value_39, value_48)
                _stmt_stack[-1].append(value_49)
                local_t2p_l2300_4d77deacbf_49 = value_49
                _roots.scopes[-1].append(local_t2p_l2300_4d77deacbf_49)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2301_c96c311476_50 = "'getOwnPropertyDescriptor' on proxy: trap "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l2293_7ff8aea2ec_1.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_53)
                value_55 = "'" + value_54
                value_56 = value_55 + "'"
                local_t2p_l2302_1c26a75962_56 = value_56
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l2300_4d77deacbf_49
                value_59 = value_58.tag
                value_60 = value_59 != 7
                value_61 = value_60
                if value_60:
                    value_62 = local_t2p_l2300_4d77deacbf_49
                    value_63 = value_62.tag
                    value_64 = value_63 != 0
                    value_61 = value_64
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l2301_c96c311476_50
                        value_66 = value_65 + "returned neither object nor undefined for property "
                        value_67 = local_t2p_l2302_1c26a75962_56
                        value_68 = value_66 + value_67
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_69)
                        _stmt_stack[-1].append(value_70)
                        _roots.operands[0].append(value_70)
                        return value_70
                    except (_Return, _Thrown) as _stmt_error:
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
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_71)
                state._heap.poll()
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                with _roots.heap.scope_context:
                    try:
                        value_73 = local_t2p_l2295_2ec9f2604d_10
                        value_74 = _Cell(value_73)
                        value_75 = local_t2p_l2293_7ff8aea2ec_1.get()
                        value_76 = _Cell(value_75)
                        value_77 = _Vector([value_74, value_76], 2)
                        local_t2p_l2303_3138060387_77 = _roots.bind(_Cell(value_77))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = _roots.keep(local_t2p_l2303_3138060387_77)
                    value_80 = value_79
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5(state, value_72, value_81)
                _stmt_stack[-1].append(value_82)
                local_t2p_l2304_d2981250c3_82 = value_82
                _roots.scopes[-1].append(local_t2p_l2304_d2981250c3_82)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = local_t2p_l2300_4d77deacbf_49
                value_85 = value_84.tag
                value_86 = value_85 == 0
                if value_86:
                    _stmt_stack.append([])
                    try:
                        value_87 = local_t2p_l2304_d2981250c3_82
                        value_88 = value_87.tag
                        value_89 = value_88 == 0
                        if value_89:
                            try:
                                value_90 = local_t2p_l2300_4d77deacbf_49
                                _roots.operands[0].append(value_90)
                                return value_90
                            finally:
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
                        value_91 = local_t2p_l2304_d2981250c3_82
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("configurable")
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_95)
                        value_97 = not (value_96)
                        if value_97:
                            _stmt_stack.append([])
                            try:
                                value_98 = local_t2p_l2301_c96c311476_50
                                value_99 = value_98 + "returned undefined for property "
                                value_100 = local_t2p_l2302_1c26a75962_56
                                value_101 = value_99 + value_100
                                value_102 = value_101 + " which is non-configurable in the proxy target"
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_103)
                                _stmt_stack[-1].append(value_104)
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
                        value_105 = local_t2p_l2295_2ec9f2604d_10
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520(state, value_106)
                        value_108 = not (value_107)
                        if value_108:
                            _stmt_stack.append([])
                            try:
                                value_109 = local_t2p_l2301_c96c311476_50
                                value_110 = value_109 + "returned undefined for property "
                                value_111 = local_t2p_l2302_1c26a75962_56
                                value_112 = value_110 + value_111
                                value_113 = value_112 + " which exists in the non-extensible proxy target"
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_114)
                                _stmt_stack[-1].append(value_115)
                                _roots.operands[0].append(value_115)
                                return value_115
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_116 = local_t2p_l2300_4d77deacbf_49
                        _roots.operands[0].append(value_116)
                        return value_116
                    finally:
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
                value_117 = local_t2p_l2295_2ec9f2604d_10
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520(state, value_118)
                local_t2p_l2305_2b7feb29ae_119 = value_119
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_121 = local_t2p_l2300_4d77deacbf_49
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_normalizedDescriptor_2368_56ebfbcdad(state, value_122)
                _stmt_stack[-1].append(value_123)
                local_t2p_l2306_b959f12cc5_123 = value_123
                _roots.scopes[-1].append(local_t2p_l2306_b959f12cc5_123)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_125 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_125)
                local_t2p_l2307_84702502d9_125 = value_125
                _roots.scopes[-1].append(local_t2p_l2307_84702502d9_125)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_127 = local_t2p_l2306_b959f12cc5_123
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell("get")
                _stmt_stack[-1].append(value_129)
                value_130 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_128, value_129)
                value_131 = value_130
                if not value_130:
                    value_132 = local_t2p_l2306_b959f12cc5_123
                    value_133 = _Cell(value_132)
                    _stmt_stack[-1].append(value_133)
                    value_134 = _Cell("set")
                    _stmt_stack[-1].append(value_134)
                    value_135 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_133, value_134)
                    value_131 = value_135
                if value_131:
                    _stmt_stack.append([])
                    try:
                        value_136 = local_t2p_l2307_84702502d9_125
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell("get")
                        _stmt_stack[-1].append(value_138)
                        value_139 = local_t2p_l2306_b959f12cc5_123
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell("get")
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_140, value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_137, value_138, value_143)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_145 = local_t2p_l2307_84702502d9_125
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell("set")
                        _stmt_stack[-1].append(value_147)
                        value_148 = local_t2p_l2306_b959f12cc5_123
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell("set")
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_149, value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_146, value_147, value_152)
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_154 = local_t2p_l2307_84702502d9_125
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell("value")
                        _stmt_stack[-1].append(value_156)
                        value_157 = local_t2p_l2306_b959f12cc5_123
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell("value")
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_158, value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_155, value_156, value_161)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_163 = local_t2p_l2307_84702502d9_125
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell("writable")
                        _stmt_stack[-1].append(value_165)
                        value_166 = local_t2p_l2306_b959f12cc5_123
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell("writable")
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_167, value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_170)
                        value_172 = value_171
                        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_172,))
                        _stmt_stack[-1].append(value_173)
                        state._heap.poll()
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_164, value_165, value_174)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_176 = local_t2p_l2307_84702502d9_125
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell("enumerable")
                _stmt_stack[-1].append(value_178)
                value_179 = local_t2p_l2306_b959f12cc5_123
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell("enumerable")
                _stmt_stack[-1].append(value_181)
                value_182 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_180, value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_183)
                value_185 = value_184
                value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_185,))
                _stmt_stack[-1].append(value_186)
                state._heap.poll()
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_177, value_178, value_187)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_189 = local_t2p_l2306_b959f12cc5_123
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell("configurable")
                _stmt_stack[-1].append(value_191)
                value_192 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_190, value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_193)
                local_t2p_l2308_5d6e7580c6_194 = value_194
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_196 = local_t2p_l2307_84702502d9_125
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell("configurable")
                _stmt_stack[-1].append(value_198)
                value_199 = local_t2p_l2308_5d6e7580c6_194
                value_200 = value_199
                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_200,))
                _stmt_stack[-1].append(value_201)
                state._heap.poll()
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_197, value_198, value_202)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_204 = local_t2p_l2304_d2981250c3_82
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = local_t2p_l2307_84702502d9_125
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = local_t2p_l2305_2b7feb29ae_119
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = unit_51fda80c043a.fn_t2p_rt_core_ts_compatibleDescriptor_2391_28158e43d7(state, value_205, value_207, value_209)
                value_211 = not (value_210)
                if value_211:
                    _stmt_stack.append([])
                    try:
                        value_212 = local_t2p_l2301_c96c311476_50
                        value_213 = value_212 + "returned descriptor for property "
                        value_214 = local_t2p_l2302_1c26a75962_56
                        value_215 = value_213 + value_214
                        value_216 = value_215 + " that is incompatible with the existing property in the proxy target"
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_217)
                        _stmt_stack[-1].append(value_218)
                        _roots.operands[0].append(value_218)
                        return value_218
                    except (_Return, _Thrown) as _stmt_error:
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
                value_219 = local_t2p_l2308_5d6e7580c6_194
                value_220 = not (value_219)
                if value_220:
                    _stmt_stack.append([])
                    try:
                        value_221 = local_t2p_l2304_d2981250c3_82
                        value_222 = value_221.tag
                        value_223 = value_222 == 0
                        value_224 = value_223
                        if not value_223:
                            value_225 = local_t2p_l2304_d2981250c3_82
                            value_226 = _Cell(value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = _Cell("configurable")
                            _stmt_stack[-1].append(value_227)
                            value_228 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_226, value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell(value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_229)
                            value_224 = value_230
                        if value_224:
                            _stmt_stack.append([])
                            try:
                                value_231 = local_t2p_l2301_c96c311476_50
                                value_232 = value_231 + "reported non-configurability for property "
                                value_233 = local_t2p_l2302_1c26a75962_56
                                value_234 = value_232 + value_233
                                value_235 = value_234 + " which is either non-existent or configurable in the proxy target"
                                value_236 = _Cell(value_235)
                                _stmt_stack[-1].append(value_236)
                                value_237 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_236)
                                _stmt_stack[-1].append(value_237)
                                _roots.operands[0].append(value_237)
                                return value_237
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_238 = local_t2p_l2307_84702502d9_125
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = _Cell("writable")
                        _stmt_stack[-1].append(value_240)
                        value_241 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_239, value_240)
                        value_242 = value_241
                        if value_241:
                            value_243 = local_t2p_l2307_84702502d9_125
                            value_244 = _Cell(value_243)
                            _stmt_stack[-1].append(value_244)
                            value_245 = _Cell("writable")
                            _stmt_stack[-1].append(value_245)
                            value_246 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_244, value_245)
                            _stmt_stack[-1].append(value_246)
                            value_247 = _Cell(value_246)
                            _stmt_stack[-1].append(value_247)
                            value_248 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_247)
                            value_249 = not (value_248)
                            value_242 = value_249
                        value_250 = value_242
                        if value_242:
                            value_251 = local_t2p_l2304_d2981250c3_82
                            value_252 = _Cell(value_251)
                            _stmt_stack[-1].append(value_252)
                            value_253 = _Cell("writable")
                            _stmt_stack[-1].append(value_253)
                            value_254 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_252, value_253)
                            _stmt_stack[-1].append(value_254)
                            value_255 = _Cell(value_254)
                            _stmt_stack[-1].append(value_255)
                            value_256 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_255)
                            value_250 = value_256
                        if value_250:
                            _stmt_stack.append([])
                            try:
                                value_257 = local_t2p_l2301_c96c311476_50
                                value_258 = value_257 + "reported non-configurable and non-writable for property "
                                value_259 = local_t2p_l2302_1c26a75962_56
                                value_260 = value_258 + value_259
                                value_261 = value_260 + " which is non-configurable, writable in the proxy target"
                                value_262 = _Cell(value_261)
                                _stmt_stack[-1].append(value_262)
                                value_263 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_262)
                                _stmt_stack[-1].append(value_263)
                                _roots.operands[0].append(value_263)
                                return value_263
                            except (_Return, _Thrown) as _stmt_error:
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
                value_264 = local_t2p_l2307_84702502d9_125
                _roots.operands[0].append(value_264)
                return value_264
            finally:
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

_linked_fn_t2p_rt_core_ts_proxyDeleteMode_260660____565f2309a7 = False
def fn_t2p_rt_core_ts_proxyDeleteMode_260660____565f2309a7(state, local_t2p_l2380_79e4731f5d_0, local_t2p_l2381_bec785af05_1, local_t2p_l2382_e4f1ef2514_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyDeleteMode_260660____565f2309a7"
    global _linked_fn_t2p_rt_core_ts_proxyDeleteMode_260660____565f2309a7, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyDeleteMode_260660____565f2309a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyDeleteMode_260660____565f2309a7 = True
    with state._heap.frame(state, (local_t2p_l2380_79e4731f5d_0, local_t2p_l2381_bec785af05_1, local_t2p_l2382_e4f1ef2514_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2380_79e4731f5d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("deleteProperty")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyState_245526____45aaa0bff3(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2383_20d39dd500_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2383_20d39dd500_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l2383_20d39dd500_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                local_t2p_l2384_b454300488_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2384_b454300488_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l2383_20d39dd500_7
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                local_t2p_l2385_29702a686e_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2385_29702a686e_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2385_29702a686e_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("deleteProperty")
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2386_da0dc383be_20 = value_20
                _roots.scopes[-1].append(local_t2p_l2386_da0dc383be_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l2386_da0dc383be_20
                value_23 = value_22.tag
                value_24 = value_23 == 0
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l2384_b454300488_11
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l2381_bec785af05_1.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l2382_e4f1ef2514_2.get()
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = fn_t2p_rt_core_ts_jsDeletePropertyMode_3933_68bf326e3f(state, value_26, value_28, value_30)
                        return value_31
                    except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l2386_da0dc383be_20
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l2385_29702a686e_15
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                with _roots.heap.scope_context:
                    try:
                        value_36 = local_t2p_l2384_b454300488_11
                        value_37 = _Cell(value_36)
                        value_38 = local_t2p_l2381_bec785af05_1.get()
                        value_39 = _Cell(value_38)
                        value_40 = _Vector([value_37, value_39], 2)
                        local_t2p_l2387_6edb331aa4_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l2387_6edb331aa4_40)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_33, value_35, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_46)
                value_48 = not (value_47)
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l2382_e4f1ef2514_2.get()
                        if value_49:
                            _stmt_stack.append([])
                            try:
                                value_50 = local_t2p_l2381_bec785af05_1.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_51)
                                value_53 = "'deleteProperty' on proxy: trap returned falsish for property '" + value_52
                                value_54 = value_53 + "'"
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_55)
                                _stmt_stack[-1].append(value_56)
                            except (_Return, _Thrown) as _stmt_error:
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
                        return False
                    finally:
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
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_57)
                state._heap.poll()
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                with _roots.heap.scope_context:
                    try:
                        value_59 = local_t2p_l2384_b454300488_11
                        value_60 = _Cell(value_59)
                        value_61 = local_t2p_l2381_bec785af05_1.get()
                        value_62 = _Cell(value_61)
                        value_63 = _Vector([value_60, value_62], 2)
                        local_t2p_l2388_ad22449c8c_63 = _roots.bind(_Cell(value_63))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_65 = _roots.keep(local_t2p_l2388_ad22449c8c_63)
                    value_66 = value_65
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5(state, value_58, value_67)
                _stmt_stack[-1].append(value_68)
                local_t2p_l2389_f3d10a2b0c_68 = value_68
                _roots.scopes[-1].append(local_t2p_l2389_f3d10a2b0c_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l2389_f3d10a2b0c_68
                value_71 = value_70.tag
                value_72 = value_71 == 0
                if value_72:
                    try:
                        return True
                    finally:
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
                value_73 = local_t2p_l2389_f3d10a2b0c_68
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("configurable")
                _stmt_stack[-1].append(value_75)
                value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_74, value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_77)
                value_79 = not (value_78)
                if value_79:
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l2381_bec785af05_1.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_81)
                        value_83 = "'deleteProperty' on proxy: trap returned truish for property '" + value_82
                        value_84 = value_83 + "' which is non-configurable in the proxy target"
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_85)
                        _stmt_stack[-1].append(value_86)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_87 = local_t2p_l2384_b454300488_11
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520(state, value_88)
                value_90 = not (value_89)
                if value_90:
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l2381_bec785af05_1.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_92)
                        value_94 = "'deleteProperty' on proxy: trap returned truish for property '" + value_93
                        value_95 = value_94 + "' but the proxy target is non-extensible"
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_96)
                        _stmt_stack[-1].append(value_97)
                    except (_Return, _Thrown) as _stmt_error:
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
                return True
            finally:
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

_linked_fn_t2p_rt_core_ts_jsReflectGlobal_263625____64a8ece386 = False
def fn_t2p_rt_core_ts_jsReflectGlobal_263625____64a8ece386(state):
    "Generated function: fn_t2p_rt_core_ts_jsReflectGlobal_263625____64a8ece386"
    global _linked_fn_t2p_rt_core_ts_jsReflectGlobal_263625____64a8ece386, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsReflectGlobal_263625____64a8ece386:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsReflectGlobal_263625____64a8ece386 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_reflectGlobalCache_236818_5ae36c7f21.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                            _stmt_stack[-1].append(value_4)
                            local_t2p_l2407_7f7a6a023f_4 = value_4
                            _roots.scopes[-1].append(local_t2p_l2407_7f7a6a023f_4)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l2407_7f7a6a023f_4
                            value_7 = value_6.tag
                            value_8 = value_7 == 7
                            if value_8:
                                try:
                                    value_9 = None
                                    try:
                                        value_11 = local_t2p_l2407_7f7a6a023f_4
                                        if value_11.tag != 7:
                                            raise PortableFault(1, None)
                                        value_12 = value_11._read(0)
                                        if value_12 is None:
                                            raise PortableFault(1, None)
                                        value_13 = value_12.get()
                                        value_10 = value_13
                                    except PortableFault as value_14:
                                        value_9 = value_14
                                        value_10 = None
                                    if value_9 is not None:
                                        raise value_9
                                    value_10._cell(7).value = "Reflect"
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_15 = local_t2p_l2407_7f7a6a023f_4
                                    if value_15.tag != 7:
                                        raise PortableFault(1, None)
                                    value_16 = value_15._read(0)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = _Cell(value_16)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell("toStringTag")
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = "Reflect"
                                    value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                    _stmt_stack[-1].append(value_22)
                                    state._heap.poll()
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(False)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(False)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(True)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_17, value_20, value_23, value_24, value_25, value_26)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l2407_7f7a6a023f_4
                                    if value_28.tag != 7:
                                        raise PortableFault(1, None)
                                    value_29 = value_28._read(0)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("construct")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("construct")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_33)
                                    def value_34():
                                        def invoke(argument0, argument1):
                                            return unit_8bbb157562b1.fn_t2p_rt_core_ts_reflectConstruct_236246___ef310fb204(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_34()
                                        return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_reflectConstruct_236246___ef310fb204, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_reflectConstruct_236246___ef310fb204), (state, ))
                                    value_35 = _roots.keep(value_34())
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_32, value_33, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(False)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(True)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(True)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_30, value_31, value_38, value_39, value_40, value_41)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l2407_7f7a6a023f_4
                                    if value_43.tag != 7:
                                        raise PortableFault(1, None)
                                    value_44 = value_43._read(0)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell("get")
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell("get")
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_48)
                                    def value_49():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_reflectGet_132253____2d9c026ec3(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_49()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_reflectGet_132253____2d9c026ec3, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_reflectGet_132253____2d9c026ec3), (state, ))
                                    value_50 = _roots.keep(value_49())
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_47, value_48, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(False)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(True)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(True)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_45, value_46, value_53, value_54, value_55, value_56)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l2407_7f7a6a023f_4
                                    if value_58.tag != 7:
                                        raise PortableFault(1, None)
                                    value_59 = value_58._read(0)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell("set")
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("set")
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_63)
                                    def value_64():
                                        def invoke(argument0, argument1):
                                            return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_reflectSet_243123____fea5980629(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_64()
                                        return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_reflectSet_243123____fea5980629, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_reflectSet_243123____fea5980629), (state, ))
                                    value_65 = _roots.keep(value_64())
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_62, value_63, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(False)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(True)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(True)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_60, value_61, value_68, value_69, value_70, value_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l2407_7f7a6a023f_4
                                    if value_73.tag != 7:
                                        raise PortableFault(1, None)
                                    value_74 = value_73._read(0)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell("has")
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell("has")
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_78)
                                    def value_79():
                                        def invoke(argument0, argument1):
                                            return unit_de618a50001c.fn_t2p_rt_core_ts_reflectHas_243439____8b6aec82e4(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_79()
                                        return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_reflectHas_243439____8b6aec82e4, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_reflectHas_243439____8b6aec82e4), (state, ))
                                    value_80 = _roots.keep(value_79())
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_77, value_78, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(False)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(True)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(True)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_75, value_76, value_83, value_84, value_85, value_86)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_88 = local_t2p_l2407_7f7a6a023f_4
                                    if value_88.tag != 7:
                                        raise PortableFault(1, None)
                                    value_89 = value_88._read(0)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell("apply")
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("apply")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_93)
                                    def value_94():
                                        def invoke(argument0, argument1):
                                            return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_reflectApply_243698____b94c371961(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_94()
                                        return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_reflectApply_243698____b94c371961, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_reflectApply_243698____b94c371961), (state, ))
                                    value_95 = _roots.keep(value_94())
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_92, value_93, value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(False)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(True)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(True)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_90, value_91, value_98, value_99, value_100, value_101)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_103 = local_t2p_l2407_7f7a6a023f_4
                                    if value_103.tag != 7:
                                        raise PortableFault(1, None)
                                    value_104 = value_103._read(0)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell("getOwnPropertyDescriptor")
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell("getOwnPropertyDescriptor")
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_108)
                                    def value_109():
                                        def invoke(argument0, argument1):
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_reflectDescriptor_244234__5b6dbc7ace(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_109()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_reflectDescriptor_244234__5b6dbc7ace, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_reflectDescriptor_244234__5b6dbc7ace), (state, ))
                                    value_110 = _roots.keep(value_109())
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_107, value_108, value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(False)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(True)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(True)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_105, value_106, value_113, value_114, value_115, value_116)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_118 = local_t2p_l2407_7f7a6a023f_4
                                    if value_118.tag != 7:
                                        raise PortableFault(1, None)
                                    value_119 = value_118._read(0)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell("defineProperty")
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell("defineProperty")
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_123)
                                    def value_124():
                                        def invoke(argument0, argument1):
                                            return unit_232313f05355.fn_t2p_rt_core_ts_reflectDefine_244472____912e868f03(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_124()
                                        return _Function(unit_232313f05355.fn_t2p_rt_core_ts_reflectDefine_244472____912e868f03, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_reflectDefine_244472____912e868f03), (state, ))
                                    value_125 = _roots.keep(value_124())
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_122, value_123, value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(False)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(True)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(True)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_120, value_121, value_128, value_129, value_130, value_131)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_133 = local_t2p_l2407_7f7a6a023f_4
                                    if value_133.tag != 7:
                                        raise PortableFault(1, None)
                                    value_134 = value_133._read(0)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell(value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell("deleteProperty")
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell("deleteProperty")
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_138)
                                    def value_139():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_reflectDelete_244788____715e73e0c8(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_139()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_reflectDelete_244788____715e73e0c8, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_reflectDelete_244788____715e73e0c8), (state, ))
                                    value_140 = _roots.keep(value_139())
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_137, value_138, value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(False)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell(True)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _Cell(True)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_135, value_136, value_143, value_144, value_145, value_146)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_148 = local_t2p_l2407_7f7a6a023f_4
                                    if value_148.tag != 7:
                                        raise PortableFault(1, None)
                                    value_149 = value_148._read(0)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell("getPrototypeOf")
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _Cell("getPrototypeOf")
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_153)
                                    def value_154():
                                        def invoke(argument0, argument1):
                                            return unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectPrototype_245064___8b8122dd64(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_154()
                                        return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectPrototype_245064___8b8122dd64, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectPrototype_245064___8b8122dd64), (state, ))
                                    value_155 = _roots.keep(value_154())
                                    value_156 = _Cell(value_155)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_152, value_153, value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(False)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell(True)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(True)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_150, value_151, value_158, value_159, value_160, value_161)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_163 = local_t2p_l2407_7f7a6a023f_4
                                    if value_163.tag != 7:
                                        raise PortableFault(1, None)
                                    value_164 = value_163._read(0)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = _Cell("isExtensible")
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell("isExtensible")
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_168)
                                    def value_169():
                                        def invoke(argument0, argument1):
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_reflectExtensible_245281__cd6e833c91(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_169()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_reflectExtensible_245281__cd6e833c91, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_reflectExtensible_245281__cd6e833c91), (state, ))
                                    value_170 = _roots.keep(value_169())
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_167, value_168, value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = _Cell(False)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = _Cell(True)
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = _Cell(True)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_165, value_166, value_173, value_174, value_175, value_176)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_178 = local_t2p_l2407_7f7a6a023f_4
                                    if value_178.tag != 7:
                                        raise PortableFault(1, None)
                                    value_179 = value_178._read(0)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell("ownKeys")
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _Cell("ownKeys")
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_183)
                                    def value_184():
                                        def invoke(argument0, argument1):
                                            return unit_51fda80c043a.fn_t2p_rt_core_ts_reflectOwnKeys_132013____7f94f8d53c(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_184()
                                        return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_reflectOwnKeys_132013____7f94f8d53c, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_reflectOwnKeys_132013____7f94f8d53c), (state, ))
                                    value_185 = _roots.keep(value_184())
                                    value_186 = _Cell(value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_182, value_183, value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _Cell(False)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _Cell(True)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = _Cell(True)
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_180, value_181, value_188, value_189, value_190, value_191)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_193 = local_t2p_l2407_7f7a6a023f_4
                                    if value_193.tag != 7:
                                        raise PortableFault(1, None)
                                    value_194 = value_193._read(0)
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = _Cell(value_194)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = _Cell("setPrototypeOf")
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = _Cell("setPrototypeOf")
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_198)
                                    def value_199():
                                        def invoke(argument0, argument1):
                                            return unit_eb829ee37b31.fn_t2p_rt_core_ts_reflectSetPrototypeOf_327_12a0bd9f16(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_199()
                                        return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_reflectSetPrototypeOf_327_12a0bd9f16, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_reflectSetPrototypeOf_327_12a0bd9f16), (state, ))
                                    value_200 = _roots.keep(value_199())
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_197, value_198, value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = _Cell(False)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(True)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = _Cell(True)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_195, value_196, value_203, value_204, value_205, value_206)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_208 = local_t2p_l2407_7f7a6a023f_4
                                    if value_208.tag != 7:
                                        raise PortableFault(1, None)
                                    value_209 = value_208._read(0)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell("preventExtensions")
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell("preventExtensions")
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_213)
                                    def value_214():
                                        def invoke(argument0, argument1):
                                            return unit_de618a50001c.fn_t2p_rt_core_ts_reflectPreventExtensions__c4b339aeb2(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_214()
                                        return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_reflectPreventExtensions__c4b339aeb2, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_reflectPreventExtensions__c4b339aeb2), (state, ))
                                    value_215 = _roots.keep(value_214())
                                    value_216 = _Cell(value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_212, value_213, value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _Cell(value_217)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _Cell(False)
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = _Cell(True)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(True)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_210, value_211, value_218, value_219, value_220, value_221)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_223 = local_t2p_l2407_7f7a6a023f_4
                                    if value_223.tag != 7:
                                        raise PortableFault(1, None)
                                    value_224 = value_223._read(0)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = _Cell(value_224)
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = _Cell("Reflect")
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_225, value_226)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_228 = local_t2p_l2407_7f7a6a023f_4
                            state.global_t2p_rt_core_ts_reflectGlobalCache_236818_5ae36c7f21.value = value_228
                        finally:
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
                value_229 = state.global_t2p_rt_core_ts_reflectGlobalCache_236818_5ae36c7f21.get()
                _roots.operands[0].append(value_229)
                return value_229
            finally:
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

_linked_fn_t2p_rt_core_ts_t2p_top_273308____ec20480747 = False
def fn_t2p_rt_core_ts_t2p_top_273308____ec20480747(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273308____ec20480747"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273308____ec20480747, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273308____ec20480747:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_273308____ec20480747 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("trimLeft")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_170093____bf7e531ef8(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_170093____bf7e531ef8, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_170093____bf7e531ef8), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_273919____06eb19a028 = False
def fn_t2p_rt_core_ts_t2p_top_273919____06eb19a028(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273919____06eb19a028"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273919____06eb19a028, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273919____06eb19a028:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273919____06eb19a028 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("localeCompare")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_stringLocaleCompare_17997_647002a0bf(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(fn_t2p_rt_core_ts_stringLocaleCompare_17997_647002a0bf, invoke, clone, state._function_code(fn_t2p_rt_core_ts_stringLocaleCompare_17997_647002a0bf), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_274159____59e246de66 = False
def fn_t2p_rt_core_ts_t2p_top_274159____59e246de66(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274159____59e246de66"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274159____59e246de66, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274159____59e246de66:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274159____59e246de66 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toUpperCase")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_stringToUpperCase_190224__626ecc6064(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_stringToUpperCase_190224__626ecc6064, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_stringToUpperCase_190224__626ecc6064), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_arrayEntries_276620____abde89f43a = False
def fn_t2p_rt_core_ts_arrayEntries_276620____abde89f43a(state, local_t2p_l2440_51d05a4ade_0, local_t2p_l2441_ef1319cc27_1):
    "Generated function: fn_t2p_rt_core_ts_arrayEntries_276620____abde89f43a"
    global _linked_fn_t2p_rt_core_ts_arrayEntries_276620____abde89f43a, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_arrayEntries_276620____abde89f43a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_arrayEntries_276620____abde89f43a = True
    with state._heap.frame(state, (local_t2p_l2440_51d05a4ade_0, local_t2p_l2441_ef1319cc27_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2440_51d05a4ade_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayIteratorSource_27600_9acfc66f96(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("array-entries")
                _stmt_stack[-1].append(value_7)
                value_8 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_9cd92fac71.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_builtinIterator_275577____a2ae9a4c49(state, value_6, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsWeakRefClass_293288____fca3a57e40 = False
def fn_t2p_rt_core_ts_jsWeakRefClass_293288____fca3a57e40(state):
    "Generated function: fn_t2p_rt_core_ts_jsWeakRefClass_293288____fca3a57e40"
    global _linked_fn_t2p_rt_core_ts_jsWeakRefClass_293288____fca3a57e40, unit_3d0c4d3b503e, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsWeakRefClass_293288____fca3a57e40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsWeakRefClass_293288____fca3a57e40 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_weakRefClassCache_292555__6ef006ad0c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("WeakRef")
                            _stmt_stack[-1].append(value_4)
                            def value_5():
                                def invoke(argument0, argument1):
                                    return unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakRefConstruct_292615___e53780bd2d(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_5()
                                return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakRefConstruct_292615___e53780bd2d, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakRefConstruct_292615___e53780bd2d), (state, ))
                            value_6 = _roots.keep(value_5())
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsClassNew_85409____8a3c06ec7c(state, value_4, value_7, value_9)
                            _stmt_stack[-1].append(value_10)
                            local_t2p_l2547_3033cc2a87_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l2547_3033cc2a87_10)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_12 = local_t2p_l2547_3033cc2a87_10
                            state.global_t2p_rt_core_ts_weakRefClassCache_292555__6ef006ad0c.value = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l2547_3033cc2a87_10
                            value_14 = value_13.tag
                            value_15 = value_14 == 7
                            if value_15:
                                _stmt_stack.append([])
                                try:
                                    value_16 = local_t2p_l2547_3033cc2a87_10
                                    if value_16.tag != 7:
                                        raise PortableFault(1, None)
                                    value_17 = value_16._read(0)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell(value_17)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell("length")
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = 1.0
                                    value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_20,))
                                    _stmt_stack[-1].append(value_21)
                                    state._heap.poll()
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(False)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(False)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(True)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_18, value_19, value_22, value_23, value_24, value_25)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_27 = local_t2p_l2547_3033cc2a87_10
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell("prototype")
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                            _stmt_stack[-1].append(value_30)
                            local_t2p_l2548_f7114f6555_30 = value_30
                            _roots.scopes[-1].append(local_t2p_l2548_f7114f6555_30)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l2548_f7114f6555_30
                            value_33 = value_32.tag
                            value_34 = value_33 == 7
                            if value_34:
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l2548_f7114f6555_30
                                    if value_35.tag != 7:
                                        raise PortableFault(1, None)
                                    value_36 = value_35._read(0)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("deref")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("deref")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_40)
                                    def value_41():
                                        def invoke(argument0, argument1):
                                            return unit_978244ecfe9e.fn_t2p_rt_core_ts_weakRefDeref_293005____78ef3c400d(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_41()
                                        return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_weakRefDeref_293005____78ef3c400d, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_weakRefDeref_293005____78ef3c400d), (state, ))
                                    value_42 = _roots.keep(value_41())
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_39, value_40, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(False)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(True)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(True)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_37, value_38, value_45, value_46, value_47, value_48)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_50 = local_t2p_l2548_f7114f6555_30
                                    if value_50.tag != 7:
                                        raise PortableFault(1, None)
                                    value_51 = value_50._read(0)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell("toStringTag")
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = "WeakRef"
                                    value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                                    _stmt_stack[-1].append(value_57)
                                    state._heap.poll()
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(False)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(False)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(True)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_52, value_55, value_58, value_59, value_60, value_61)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_63 = state.global_t2p_rt_core_ts_weakRefClassCache_292555__6ef006ad0c.get()
                _roots.operands[0].append(value_63)
                return value_63
            finally:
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

_linked_fn_t2p_rt_core_ts_entriesClear_303812____dfad504a93 = False
def fn_t2p_rt_core_ts_entriesClear_303812____dfad504a93(state, local_t2p_l2648_5156f2e91c_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_entriesClear_303812____dfad504a93"
    global _linked_fn_t2p_rt_core_ts_entriesClear_303812____dfad504a93, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_entriesClear_303812____dfad504a93:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_entriesClear_303812____dfad504a93 = True
    with state._heap.frame(state, (local_t2p_l2648_5156f2e91c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2649_3240fbff18_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l2649_3240fbff18_1
                            value_4 = local_t2p_l2648_5156f2e91c_0.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = len(value_7.cells)
                            value_9 = int(value_8) & ((1 << 64) - 1)
                            value_10 = float(value_9)
                            value_11 = value_3 < value_10
                            value_12 = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_12:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l2648_5156f2e91c_0.get()
                                _stmt_stack[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                                _stmt_stack[-1].append(value_15)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l2649_3240fbff18_1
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
                                value_20 = value_16.cells[value_19].get()
                                if value_20:
                                    try:
                                        value_21 = None
                                        try:
                                            value_23 = local_t2p_l2648_5156f2e91c_0.get()
                                            if value_23 is None:
                                                raise PortableFault(1, None)
                                            value_24 = value_23.get()
                                            value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                                            if value_25 is None:
                                                raise PortableFault(1, None)
                                            value_26 = value_25.get()
                                            value_22 = value_26
                                        except PortableFault as value_27:
                                            value_21 = value_27
                                            value_22 = None
                                        value_28 = local_t2p_l2649_3240fbff18_1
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
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_31 = None
                                        try:
                                            value_33 = local_t2p_l2648_5156f2e91c_0.get()
                                            if value_33 is None:
                                                raise PortableFault(1, None)
                                            value_34 = value_33.get()
                                            value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                                            if value_35 is None:
                                                raise PortableFault(1, None)
                                            value_36 = value_35.get()
                                            value_32 = value_36
                                        except PortableFault as value_37:
                                            value_31 = value_37
                                            value_32 = None
                                        value_38 = local_t2p_l2649_3240fbff18_1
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
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_42 = None
                                        try:
                                            value_44 = local_t2p_l2648_5156f2e91c_0.get()
                                            if value_44 is None:
                                                raise PortableFault(1, None)
                                            value_45 = value_44.get()
                                            value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                                            if value_46 is None:
                                                raise PortableFault(1, None)
                                            value_47 = value_46.get()
                                            value_43 = value_47
                                        except PortableFault as value_48:
                                            value_42 = value_48
                                            value_43 = None
                                        value_49 = local_t2p_l2649_3240fbff18_1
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
                                    finally:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_53 = local_t2p_l2649_3240fbff18_1
                                value_54 = value_53 + 1.0
                                local_t2p_l2649_3240fbff18_1 = value_54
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
            try:
                value_55 = None
                try:
                    value_57 = local_t2p_l2648_5156f2e91c_0.get()
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    value_56 = value_58
                except PortableFault as value_59:
                    value_55 = value_59
                    value_56 = None
                if value_55 is not None:
                    raise value_55
                value_56._cell(3).value = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32247_1ba8e9fb3d = False
def fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32247_1ba8e9fb3d(state, local_t2p_l2836_8b350e58bf_0, local_t2p_l2837_08f82a80b7_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32247_1ba8e9fb3d"
    global _linked_fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32247_1ba8e9fb3d, unit_4d89f1d7a209, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32247_1ba8e9fb3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32247_1ba8e9fb3d = True
    with state._heap.frame(state, (local_t2p_l2836_8b350e58bf_0, local_t2p_l2837_08f82a80b7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2836_8b350e58bf_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l2838_670635f262_5 = value_5
                _roots.scopes[-1].append(local_t2p_l2838_670635f262_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2838_670635f262_5
                value_8 = value_7.tag
                value_9 = value_8 == 4
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l2837_08f82a80b7_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = value_10.tag
                        value_12 = value_11 == 4
                        if value_12:
                            value_14 = local_t2p_l2837_08f82a80b7_1.get()
                            _stmt_stack[-1].append(value_14)
                            if value_14.tag != 4:
                                raise PortableFault(1, None)
                            value_15 = value_14._read(0)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_16)
                            value_13 = value_17
                        else:
                            value_18 = -(1.0)
                            value_13 = value_18
                        local_t2p_l2839_c79ffa820d_18 = value_13
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l2837_08f82a80b7_1.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("length")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsKeyIs_115779____d9cb53019d(state, value_21, value_22)
                        value_24 = value_23
                        if not value_23:
                            value_25 = local_t2p_l2839_c79ffa820d_18
                            value_26 = value_25 >= 0.0
                            value_27 = value_26
                            if value_26:
                                value_28 = local_t2p_l2839_c79ffa820d_18
                                value_29 = local_t2p_l2838_670635f262_5
                                if value_29.tag != 4:
                                    raise PortableFault(1, None)
                                value_30 = value_29._read(0)
                                value_31 = _roots.keep(len(value_30.encode('utf-16-le')) // 2)
                                value_32 = int(value_31) & ((1 << 64) - 1)
                                value_33 = float(value_32)
                                value_34 = value_28 < value_33
                                value_27 = value_34
                            value_24 = value_27
                        return value_24
                    except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l2838_670635f262_5
                value_36 = value_35.tag
                value_37 = value_36 != 7
                if value_37:
                    try:
                        return False
                    finally:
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
                value_38 = local_t2p_l2838_670635f262_5
                if value_38.tag != 7:
                    raise PortableFault(1, None)
                value_39 = value_38._read(0)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                value_41 = (value_40._fields[5].get() if value_40._addressed & (1 << 5) else value_40._fields[5])
                value_42 = _storage._copy_1ace6f09ebc9cd(value_41, False)
                local_t2p_l2840_81ff64ef66_42 = value_42
                _roots.scopes[-1].append(local_t2p_l2840_81ff64ef66_42)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l2840_81ff64ef66_42
                value_45 = _storage._read_tag_1ace6f09ebc9cd(value_44, _roots.operands[-1])
                value_46 = value_45 == 1
                if value_46:
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l2838_670635f262_5
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l2837_08f82a80b7_1.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = fn_t2p_rt_core_ts_proxyDescriptor_251549____0e90a327d1(state, value_48, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = value_51.tag
                        value_53 = value_52 != 0
                        return value_53
                    except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l2840_81ff64ef66_42
                value_55 = _storage._read_tag_1ace6f09ebc9cd(value_54, _roots.operands[-1])
                value_56 = value_55 == 30
                value_57 = value_56
                if value_56:
                    value_58 = local_t2p_l2837_08f82a80b7_1.get()
                    _stmt_stack[-1].append(value_58)
                    value_59 = value_58.tag
                    value_60 = value_59 == 4
                    value_57 = value_60
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l2840_81ff64ef66_42
                        if value_61.tag != 30:
                            raise PortableFault(1, None)
                        value_62 = value_61.cells[1].get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l2837_08f82a80b7_1.get()
                        _stmt_stack[-1].append(value_64)
                        if value_64.tag != 4:
                            raise PortableFault(1, None)
                        value_65 = value_64._read(0)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993(state, value_63, value_66)
                        local_t2p_l2841_db0f8ef34d_67 = value_67
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l2841_db0f8ef34d_67
                        value_70 = value_69 < 0.0
                        if value_70:
                            try:
                                return False
                            finally:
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
                        value_71 = local_t2p_l2840_81ff64ef66_42
                        if value_71.tag != 30:
                            raise PortableFault(1, None)
                        value_72 = value_71.cells[0].get()
                        _stmt_stack[-1].append(value_72)
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l2841_db0f8ef34d_67
                        value_75 = value_74
                        if math.isnan(value_75):
                            value_75 = 0
                        elif math.isinf(value_75):
                            value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                        else:
                            value_75 = int(value_75)
                        value_76 = int(value_75) & ((1 << 64) - 1)
                        if value_76 < 0 or value_76 >= len(value_73.cells):
                            raise PortableFault(1, None)
                        value_77 = value_73.cells[value_76].get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(True)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceValue_20542____3b7d0849ac(state, value_78, value_79)
                        _stmt_stack[-1].append(value_80)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return True
                    finally:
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
                value_81 = local_t2p_l2840_81ff64ef66_42
                value_82 = _storage._read_tag_1ace6f09ebc9cd(value_81, _roots.operands[-1])
                value_83 = value_82 == 3
                if value_83:
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l2837_08f82a80b7_1.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = value_84.tag
                        value_86 = value_85 == 4
                        if value_86:
                            value_88 = local_t2p_l2837_08f82a80b7_1.get()
                            _stmt_stack[-1].append(value_88)
                            if value_88.tag != 4:
                                raise PortableFault(1, None)
                            value_89 = value_88._read(0)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_90)
                            value_87 = value_91
                        else:
                            value_92 = -(1.0)
                            value_87 = value_92
                        local_t2p_l2842_8fdfd07cf8_92 = value_87
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_94 = local_t2p_l2837_08f82a80b7_1.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell("length")
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsKeyIs_115779____d9cb53019d(state, value_95, value_96)
                        value_98 = value_97
                        if not value_97:
                            value_99 = local_t2p_l2842_8fdfd07cf8_92
                            value_100 = value_99 >= 0.0
                            value_101 = value_100
                            if value_100:
                                value_102 = local_t2p_l2842_8fdfd07cf8_92
                                value_103 = local_t2p_l2840_81ff64ef66_42
                                if value_103.tag != 3:
                                    raise PortableFault(1, None)
                                value_104 = value_103.cells[0].get()
                                _stmt_stack[-1].append(value_104)
                                if value_104 is None:
                                    raise PortableFault(1, None)
                                value_105 = value_104.get()
                                _stmt_stack[-1].append(value_105)
                                value_106 = len(value_105.cells)
                                value_107 = int(value_106) & ((1 << 64) - 1)
                                value_108 = float(value_107)
                                value_109 = value_102 < value_108
                                value_101 = value_109
                            value_110 = value_101
                            if value_101:
                                value_111 = local_t2p_l2840_81ff64ef66_42
                                if value_111.tag != 3:
                                    raise PortableFault(1, None)
                                value_112 = value_111.cells[1].get()
                                _stmt_stack[-1].append(value_112)
                                if value_112 is None:
                                    raise PortableFault(1, None)
                                value_113 = value_112.get()
                                _stmt_stack[-1].append(value_113)
                                value_114 = local_t2p_l2842_8fdfd07cf8_92
                                value_115 = value_114
                                if math.isnan(value_115):
                                    value_115 = 0
                                elif math.isinf(value_115):
                                    value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                                else:
                                    value_115 = int(value_115)
                                value_116 = int(value_115) & ((1 << 64) - 1)
                                if value_116 < 0 or value_116 >= len(value_113.cells):
                                    raise PortableFault(1, None)
                                value_117 = value_113.cells[value_116].get()
                                value_110 = value_117
                            value_98 = value_110
                        if value_98:
                            try:
                                return True
                            finally:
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
                value_118 = local_t2p_l2840_81ff64ef66_42
                value_119 = _storage._read_tag_1ace6f09ebc9cd(value_118, _roots.operands[-1])
                value_120 = value_119 == 33
                value_121 = value_120
                if value_120:
                    value_122 = local_t2p_l2840_81ff64ef66_42
                    if value_122.tag != 33:
                        raise PortableFault(1, None)
                    value_123 = value_122.cells[0].get()
                    _stmt_stack[-1].append(value_123)
                    value_124 = _Cell(value_123)
                    _stmt_stack[-1].append(value_124)
                    value_125 = local_t2p_l2837_08f82a80b7_1.get()
                    _stmt_stack[-1].append(value_125)
                    value_126 = _Cell(value_125)
                    _stmt_stack[-1].append(value_126)
                    value_127 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_viewIndex_51747____1edf4f43ff(state, value_124, value_126)
                    value_128 = -(2.0)
                    value_129 = value_127 != value_128
                    value_121 = value_129
                if value_121:
                    _stmt_stack.append([])
                    try:
                        value_130 = local_t2p_l2838_670635f262_5
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l2837_08f82a80b7_1.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(False)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_viewHas_322219____087b30733b(state, value_131, value_133, value_134)
                        return value_135
                    except (_Return, _Thrown) as _stmt_error:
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
                value_136 = local_t2p_l2838_670635f262_5
                if value_136.tag != 7:
                    raise PortableFault(1, None)
                value_137 = value_136._read(0)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l2837_08f82a80b7_1.get()
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf(state, value_138, value_140)
                local_t2p_l2843_3e13e3fdcc_141 = value_141
            except (_Return, _Thrown) as _stmt_error:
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
                value_143 = local_t2p_l2843_3e13e3fdcc_141
                value_144 = value_143 >= 0.0
                return value_144
            finally:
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

_linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_41e5c3fe30 = False
def fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_41e5c3fe30(state, local_t2p_l2924_edf74d251e_0, local_t2p_l2925_dc1e7ef6a5_1):
    "Generated function: fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_41e5c3fe30"
    global _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_41e5c3fe30, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_41e5c3fe30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_41e5c3fe30 = True
    with state._heap.frame(state, (local_t2p_l2924_edf74d251e_0, local_t2p_l2925_dc1e7ef6a5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2925_dc1e7ef6a5_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2926_6ab9830b34_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2926_6ab9830b34_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2926_6ab9830b34_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_ownPropertyKeys_130885____88dbd7bfee(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l2927_e8a0277a4c_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2927_e8a0277a4c_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_14)
                local_t2p_l2928_99ec78c52f_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2928_99ec78c52f_14.get()
                _stmt_stack[-1].append(value_16)
                value_17 = value_16.tag
                value_18 = value_17 != 7
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("t2p: missing descriptor result object")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_19)
                        _stmt_stack[-1].append(value_20)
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
                try:
                    local_t2p_l2929_f30514be7d_20 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_22 = local_t2p_l2929_f30514be7d_20
                            value_23 = local_t2p_l2927_e8a0277a4c_12
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = len(value_24.cells)
                            value_26 = int(value_25) & ((1 << 64) - 1)
                            value_27 = float(value_26)
                            value_28 = value_22 < value_27
                            value_29 = value_28
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_29:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_30 = local_t2p_l2927_e8a0277a4c_12
                                    if value_30 is None:
                                        raise PortableFault(1, None)
                                    value_31 = value_30.get()
                                    value_32 = local_t2p_l2929_f30514be7d_20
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
                                    value_35 = value_31.cells[value_34].get()
                                    local_t2p_l2930_23167ebdff_35 = _roots.bind(_Cell(value_35))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_37)
                                    state._heap.poll()
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_39 = local_t2p_l2926_6ab9830b34_8
                                            value_40 = _Cell(value_39)
                                            value_41 = local_t2p_l2930_23167ebdff_35.get()
                                            value_42 = _Cell(value_41)
                                            value_43 = _Vector([value_40, value_42], 2)
                                            local_t2p_l2931_cfb537b207_43 = _roots.bind(_Cell(value_43))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_45 = _roots.keep(local_t2p_l2931_cfb537b207_43)
                                        value_46 = value_45
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5(state, value_38, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    local_t2p_l2932_cf62b6983c_48 = _roots.bind(_Cell(value_48))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_50 = local_t2p_l2932_cf62b6983c_48.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = value_50.tag
                                    value_52 = value_51 != 0
                                    if value_52:
                                        def value_53():
                                            nonlocal local_t2p_l2929_f30514be7d_20
                                            with _roots.heap.statement_context:
                                                value_54 = local_t2p_l2928_99ec78c52f_14.get()
                                                _stmt_stack[-1].append(value_54)
                                                if value_54.tag != 7:
                                                    raise PortableFault(1, None)
                                                value_55 = value_54._read(0)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = _Cell(value_55)
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = local_t2p_l2930_23167ebdff_35.get()
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = _Cell(value_57)
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = local_t2p_l2932_cf62b6983c_48.get()
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = _Cell(value_59)
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = _Cell(True)
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = _Cell(True)
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = _Cell(True)
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_56, value_58, value_60, value_61, value_62, value_63)
                                        value_53()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_65 = local_t2p_l2929_f30514be7d_20
                                value_66 = value_65 + 1.0
                                local_t2p_l2929_f30514be7d_20 = value_66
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
            try:
                value_67 = local_t2p_l2928_99ec78c52f_14.get()
                _roots.operands[0].append(value_67)
                return value_67
            finally:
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

_linked_fn_t2p_rt_core_ts_objectPreventExtensions_3_896c500d50 = False
def fn_t2p_rt_core_ts_objectPreventExtensions_3_896c500d50(state, local_t2p_l3019_6d383f1730_0, local_t2p_l3020_c46e945e50_1):
    "Generated function: fn_t2p_rt_core_ts_objectPreventExtensions_3_896c500d50"
    global _linked_fn_t2p_rt_core_ts_objectPreventExtensions_3_896c500d50, unit_232313f05355, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_objectPreventExtensions_3_896c500d50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_objectPreventExtensions_3_896c500d50 = True
    with state._heap.frame(state, (local_t2p_l3019_6d383f1730_0, local_t2p_l3020_c46e945e50_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3020_c46e945e50_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3021_769c770f1d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3021_769c770f1d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3021_769c770f1d_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_preventObjectExtensions_3_9b44ea6cd6(state, value_9)
                if value_10:
                    try:
                        value_11 = local_t2p_l3021_769c770f1d_6
                        _roots.operands[0].append(value_11)
                        return value_11
                    finally:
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
                value_12 = local_t2p_l3021_769c770f1d_6
                value_13 = value_12.tag
                value_14 = value_13 == 7
                value_15 = value_14
                if value_14:
                    value_16 = local_t2p_l3021_769c770f1d_6
                    if value_16.tag != 7:
                        raise PortableFault(1, None)
                    value_17 = value_16._read(0)
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = (value_18._fields[5].get() if value_18._addressed & (1 << 5) else value_18._fields[5])
                    _stmt_stack[-1].append(value_19)
                    value_20 = _storage._read_tag_1ace6f09ebc9cd(value_19, _roots.operands[-1])
                    value_21 = value_20 == 1
                    value_15 = value_21
                if value_15:
                    value_22 = "'preventExtensions' on proxy: trap returned falsish"
                else:
                    value_22 = "Cannot prevent extensions"
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101 = False
def fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, local_t2p_l3069_82e2dd8596_0, local_t2p_l3070_3c97677913_1, local_t2p_l3071_13aeff033f_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101"
    global _linked_fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101 = True
    with state._heap.frame(state, (local_t2p_l3069_82e2dd8596_0, local_t2p_l3070_3c97677913_1, local_t2p_l3071_13aeff033f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3069_82e2dd8596_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 == 0
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l3069_82e2dd8596_0.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = value_8.tag
                    value_10 = value_9 == 1
                    value_7 = value_10
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Cannot convert undefined or null to object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_11)
                        _stmt_stack[-1].append(value_12)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return False
                    finally:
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
                value_13 = local_t2p_l3069_82e2dd8596_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3070_3c97677913_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3071_13aeff033f_2.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_core_ts_jsDeletePropertyMode_3933_68bf326e3f(state, value_14, value_18, value_20)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_plainNumeric_366499____5f72599f62(state, local_t2p_l3187_dca8c4f939_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_plainNumeric_366499____5f72599f62"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l3187_dca8c4f939_0.get()
            value_3 = value_2.tag
            value_4 = value_3 != 8
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l3187_dca8c4f939_0.get()
                value_7 = value_6.tag
                value_8 = value_7 != 7
                value_5 = value_8
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3187_dca8c4f939_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_mathRound_375729____54f8a15785 = False
def fn_t2p_rt_core_ts_mathRound_375729____54f8a15785(state, local_t2p_l3280_fcac4ce013_0, local_t2p_l3281_6ef702e8f3_1):
    "Generated function: fn_t2p_rt_core_ts_mathRound_375729____54f8a15785"
    global _linked_fn_t2p_rt_core_ts_mathRound_375729____54f8a15785, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mathRound_375729____54f8a15785:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mathRound_375729____54f8a15785 = True
    with state._heap.frame(state, (local_t2p_l3280_fcac4ce013_0, local_t2p_l3281_6ef702e8f3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3281_6ef702e8f3_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_numberArg_375369____bd78505077(state, value_4, value_5)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_roundNumber_375181____fd61038037(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_sumParts_378681____3e6b657ead = False
def fn_t2p_rt_core_ts_sumParts_378681____3e6b657ead(state, local_t2p_l3319_f8c299f28e_0, local_t2p_l3320_0f29162ea1_1):
    "Generated function: fn_t2p_rt_core_ts_sumParts_378681____3e6b657ead"
    global _linked_fn_t2p_rt_core_ts_sumParts_378681____3e6b657ead, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_sumParts_378681____3e6b657ead:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_sumParts_378681____3e6b657ead = True
    with state._heap.frame(state, (local_t2p_l3319_f8c299f28e_0, local_t2p_l3320_0f29162ea1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3319_f8c299f28e_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3320_0f29162ea1_1.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_twoSum_378541____b7cf429410(state, value_6, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l3321_1313c503ec_11 = value_11
                _roots.scopes[-1].append(local_t2p_l3321_1313c503ec_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3321_1313c503ec_11
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3321_1313c503ec_11
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                value_20 = local_t2p_l3319_f8c299f28e_0.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                value_23 = local_t2p_l3320_0f29162ea1_1.get()
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                value_26 = value_22 + value_25
                value_27 = value_19 + value_26
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_twoSum_378541____b7cf429410(state, value_16, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_positiveLog_379510____e1dd4651a1 = False
def fn_t2p_rt_core_ts_positiveLog_379510____e1dd4651a1(state, local_t2p_l3339_92be4676c5_0):
    "Generated function: fn_t2p_rt_core_ts_positiveLog_379510____e1dd4651a1"
    global _linked_fn_t2p_rt_core_ts_positiveLog_379510____e1dd4651a1, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_positiveLog_379510____e1dd4651a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_positiveLog_379510____e1dd4651a1 = True
    with state._heap.frame(state, (local_t2p_l3339_92be4676c5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l3339_92be4676c5_0.get()
                local_t2p_l3340_d54da8f489_2 = value_2
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l3341_d35751435c_3 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_5 = local_t2p_l3340_d54da8f489_2
                        value_6 = value_5 > 1.4142135623730951
                        value_7 = value_6
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_7:
                        break
                    try:
                        try:
                            value_8 = local_t2p_l3340_d54da8f489_2
                            if 2.0 == 0.0:
                                value_9 = float('nan') if value_8 == 0.0 or math.isnan(value_8) else math.copysign(float('inf'), value_8 * math.copysign(1.0, 2.0))
                            else:
                                value_9 = value_8 / 2.0
                            local_t2p_l3340_d54da8f489_2 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_10 = local_t2p_l3341_d35751435c_3
                            value_11 = value_10 + 1.0
                            local_t2p_l3341_d35751435c_3 = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_12 = local_t2p_l3340_d54da8f489_2
                        value_13 = value_12 < 0.7071067811865476
                        value_14 = value_13
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_14:
                        break
                    try:
                        try:
                            value_15 = local_t2p_l3340_d54da8f489_2
                            value_16 = value_15 * 2.0
                            local_t2p_l3340_d54da8f489_2 = value_16
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_17 = local_t2p_l3341_d35751435c_3
                            value_18 = value_17 - 1.0
                            local_t2p_l3341_d35751435c_3 = value_18
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l3341_d35751435c_3
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_precise_378474____9a65f15daa(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_lnTwo_379416____c4537927de(state)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_productParts_378847____a6ae59004e(state, value_22, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l3342_12ec423b7e_25 = value_25
                _roots.scopes[-1].append(local_t2p_l3342_12ec423b7e_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l3340_d54da8f489_2
                value_28 = value_27 == 1.0
                if value_28:
                    try:
                        value_29 = local_t2p_l3342_12ec423b7e_25
                        _roots.operands[0].append(value_29)
                        return value_29
                    finally:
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
                value_30 = local_t2p_l3340_d54da8f489_2
                value_31 = value_30 - 1.0
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_precise_378474____9a65f15daa(state, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3340_d54da8f489_2
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(1.0)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_twoSum_378541____b7cf429410(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_ratioParts_379222____ba74170084(state, value_34, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l3343_17f29730df_40 = value_40
                _roots.scopes[-1].append(local_t2p_l3343_17f29730df_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l3343_17f29730df_40
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l3343_17f29730df_40
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_productParts_378847____a6ae59004e(state, value_43, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l3344_46a6be13f7_46 = value_46
                _roots.scopes[-1].append(local_t2p_l3344_46a6be13f7_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = _Cell(0.0)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_precise_378474____9a65f15daa(state, value_48)
                _stmt_stack[-1].append(value_49)
                local_t2p_l3345_f8a30502d6_49 = _roots.bind(_Cell(value_49))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l3346_feac028b09_50 = 45.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_52 = local_t2p_l3346_feac028b09_50
                            value_53 = value_52 >= 1.0
                            value_54 = value_53
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_54:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_55 = _Cell(2.0)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_precise_378474____9a65f15daa(state, value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = local_t2p_l3346_feac028b09_50
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_precise_378474____9a65f15daa(state, value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_ratioParts_379222____ba74170084(state, value_57, value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l3344_46a6be13f7_46
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l3345_f8a30502d6_49.get()
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_productParts_378847____a6ae59004e(state, value_65, value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = fn_t2p_rt_core_ts_sumParts_378681____3e6b657ead(state, value_63, value_69)
                                _stmt_stack[-1].append(value_70)
                                local_t2p_l3345_f8a30502d6_49.value = value_70
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_71 = local_t2p_l3346_feac028b09_50
                                value_72 = value_71 - 2.0
                                local_t2p_l3346_feac028b09_50 = value_72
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
                value_73 = local_t2p_l3342_12ec423b7e_25
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l3343_17f29730df_40
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l3345_f8a30502d6_49.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_productParts_378847____a6ae59004e(state, value_76, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = fn_t2p_rt_core_ts_sumParts_378681____3e6b657ead(state, value_74, value_80)
                _stmt_stack[-1].append(value_81)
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

_linked_fn_t2p_rt_core_ts_numberReceiver_385520____4cf8d56611 = False
def fn_t2p_rt_core_ts_numberReceiver_385520____4cf8d56611(state, local_t2p_l3392_6f6c32a0a2_0, local_t2p_l3393_5dce145151_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_numberReceiver_385520____4cf8d56611"
    global _linked_fn_t2p_rt_core_ts_numberReceiver_385520____4cf8d56611, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_numberReceiver_385520____4cf8d56611:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_numberReceiver_385520____4cf8d56611 = True
    with state._heap.frame(state, (local_t2p_l3392_6f6c32a0a2_0, local_t2p_l3393_5dce145151_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3392_6f6c32a0a2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 3
                if value_5:
                    try:
                        value_6 = local_t2p_l3392_6f6c32a0a2_0.get()
                        if value_6.tag != 3:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
                        return value_7
                    finally:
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
                value_8 = local_t2p_l3392_6f6c32a0a2_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 7
                if value_10:
                    with _roots.heap.scope_context:
                        try:
                            value_11 = local_t2p_l3392_6f6c32a0a2_0.get()
                            if value_11.tag != 7:
                                raise PortableFault(1, None)
                            value_12 = value_11._read(0)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                            value_15 = _storage._copy_1ace6f09ebc9cd(value_14, False)
                            local_t2p_l3394_baffc59724_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l3394_baffc59724_15)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l3394_baffc59724_15
                            value_18 = _storage._read_tag_1ace6f09ebc9cd(value_17, _roots.operands[-1])
                            value_19 = value_18 == 21
                            value_20 = value_19
                            if value_19:
                                value_21 = local_t2p_l3394_baffc59724_15
                                if value_21.tag != 21:
                                    raise PortableFault(1, None)
                                value_22 = value_21.cells[0].get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = value_22.tag
                                value_24 = value_23 == 3
                                value_20 = value_24
                            if value_20:
                                try:
                                    value_25 = local_t2p_l3394_baffc59724_15
                                    if value_25.tag != 21:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.cells[0].get()
                                    if value_26.tag != 3:
                                        raise PortableFault(1, None)
                                    value_27 = value_26._read(0)
                                    return value_27
                                finally:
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
                value_28 = local_t2p_l3393_5dce145151_1.get()
                value_29 = "Number.prototype." + value_28
                value_30 = value_29 + " requires that 'this' be a Number"
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_31)
                _stmt_stack[-1].append(value_32)
            except (_Return, _Thrown) as _stmt_error:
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
                return 0.0
            finally:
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

_linked_fn_t2p_rt_core_ts_jsDeletePropertyMode_3933_68bf326e3f = False
def fn_t2p_rt_core_ts_jsDeletePropertyMode_3933_68bf326e3f(state, local_t2p_l3448_6dc95846fa_0, local_t2p_l3449_c758abe69d_1, local_t2p_l3450_4d56c8ac06_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDeletePropertyMode_3933_68bf326e3f"
    global _linked_fn_t2p_rt_core_ts_jsDeletePropertyMode_3933_68bf326e3f, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsDeletePropertyMode_3933_68bf326e3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsDeletePropertyMode_3933_68bf326e3f = True
    with state._heap.frame(state, (local_t2p_l3448_6dc95846fa_0, local_t2p_l3449_c758abe69d_1, local_t2p_l3450_4d56c8ac06_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3448_6dc95846fa_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                if value_6:
                    try:
                        return True
                    finally:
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
                value_7 = local_t2p_l3448_6dc95846fa_0.get()
                if value_7.tag != 7:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                local_t2p_l3451_d935fdf43f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3451_d935fdf43f_8)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = local_t2p_l3451_d935fdf43f_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                value_13 = _storage._copy_1ace6f09ebc9cd(value_12, False)
                local_t2p_l3452_c8393e8ce0_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3452_c8393e8ce0_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3452_c8393e8ce0_13
                value_16 = _storage._read_tag_1ace6f09ebc9cd(value_15, _roots.operands[-1])
                value_17 = value_16 == 1
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l3448_6dc95846fa_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l3449_c758abe69d_1.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l3450_4d56c8ac06_2.get()
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = fn_t2p_rt_core_ts_proxyDeleteMode_260660____565f2309a7(state, value_19, value_21, value_23)
                        return value_24
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l3452_c8393e8ce0_13
                value_26 = _storage._read_tag_1ace6f09ebc9cd(value_25, _roots.operands[-1])
                value_27 = value_26 == 16
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l3452_c8393e8ce0_13
                        if value_28.tag != 16:
                            raise PortableFault(1, None)
                        value_29 = value_28.cells[2].get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l3449_c758abe69d_1.get()
                        _stmt_stack[-1].append(value_30)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_31 = value_29.invoke(value_30)
                        return value_31
                    except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l3452_c8393e8ce0_13
                value_33 = _storage._read_tag_1ace6f09ebc9cd(value_32, _roots.operands[-1])
                value_34 = value_33 == 33
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l3452_c8393e8ce0_13
                        if value_35.tag != 33:
                            raise PortableFault(1, None)
                        value_36 = value_35.cells[0].get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l3449_c758abe69d_1.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_viewIndex_51747____1edf4f43ff(state, value_37, value_39)
                        local_t2p_l3453_36e3b45c01_40 = value_40
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l3453_36e3b45c01_40
                        value_43 = -(1.0)
                        value_44 = value_42 == value_43
                        if value_44:
                            try:
                                return True
                            finally:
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
                        value_45 = local_t2p_l3453_36e3b45c01_40
                        value_46 = value_45 >= 0.0
                        if value_46:
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l3450_4d56c8ac06_2.get()
                                if value_47:
                                    with _roots.heap.statement_context:
                                        def value_48():
                                            nonlocal local_t2p_l3453_36e3b45c01_40
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_49 = local_t2p_l3453_36e3b45c01_40
                                                    local_t2p_l3454_e1ee2b0f22_49 = value_49
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_51 = local_t2p_l3454_e1ee2b0f22_49
                                                value_52 = value_51 == 0.0
                                                if value_52:
                                                    value_53 = "0"
                                                else:
                                                    value_54 = local_t2p_l3454_e1ee2b0f22_49
                                                    value_55 = _roots.keep(_t2p_float_text(value_54, 64, "Decimal"))
                                                    value_53 = value_55
                                                value_56 = _roots.keep(value_53)
                                            return value_56
                                        value_57 = _roots.keep(value_48())
                                        value_58 = "Cannot delete property '" + value_57
                                        value_59 = state.global_t2p_rt_core_ts_jsTypedArrayNames_52972___b9a4e58b08.get()
                                        _stmt_stack[-1].append(value_59)
                                        if value_59 is None:
                                            raise PortableFault(1, None)
                                        value_60 = value_59.get()
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = local_t2p_l3452_c8393e8ce0_13
                                        if value_61.tag != 33:
                                            raise PortableFault(1, None)
                                        value_62 = value_61.cells[0].get()
                                        _stmt_stack[-1].append(value_62)
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_63 = value_62.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = (value_63._fields[3].get() if value_63._addressed & (1 << 3) else value_63._fields[3])
                                        value_65 = value_64
                                        if math.isnan(value_65):
                                            value_65 = 0
                                        elif math.isinf(value_65):
                                            value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                                        else:
                                            value_65 = int(value_65)
                                        value_66 = int(value_65) & ((1 << 64) - 1)
                                        if value_66 < 0 or value_66 >= len(value_60.cells):
                                            raise PortableFault(1, None)
                                        value_67 = value_60.cells[value_66].get()
                                        value_68 = value_67 + "]"
                                        value_69 = "' of [object " + value_68
                                        value_70 = value_58 + value_69
                                        value_71 = _Cell(value_70)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_71)
                                        _stmt_stack[-1].append(value_72)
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
                                return False
                            finally:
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
                value_73 = local_t2p_l3452_c8393e8ce0_13
                value_74 = _storage._read_tag_1ace6f09ebc9cd(value_73, _roots.operands[-1])
                value_75 = value_74 == 30
                value_76 = value_75
                if value_75:
                    value_77 = local_t2p_l3449_c758abe69d_1.get()
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77.tag
                    value_79 = value_78 == 4
                    value_76 = value_79
                if value_76:
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l3452_c8393e8ce0_13
                        if value_80.tag != 30:
                            raise PortableFault(1, None)
                        value_81 = value_80.cells[1].get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l3449_c758abe69d_1.get()
                        _stmt_stack[-1].append(value_83)
                        if value_83.tag != 4:
                            raise PortableFault(1, None)
                        value_84 = value_83._read(0)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993(state, value_82, value_85)
                        value_87 = value_86 < 0.0
                        if value_87:
                            try:
                                return True
                            finally:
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
                        value_88 = local_t2p_l3450_4d56c8ac06_2.get()
                        value_89 = not (value_88)
                        if value_89:
                            try:
                                return False
                            finally:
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
                        value_90 = local_t2p_l3449_c758abe69d_1.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_91)
                        value_93 = value_92 + "' of [object Module]"
                        value_94 = "Cannot delete property '" + value_93
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_95)
                        _stmt_stack[-1].append(value_96)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return False
                    finally:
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
            with _roots.heap.statement_context:
                value_97 = local_t2p_l3452_c8393e8ce0_13
                value_98 = _storage._read_tag_1ace6f09ebc9cd(value_97, _roots.operands[-1])
                value_99 = value_98 == 3
                value_100 = value_99
                if value_99:
                    value_101 = local_t2p_l3449_c758abe69d_1.get()
                    _stmt_stack[-1].append(value_101)
                    value_102 = value_101.tag
                    value_103 = value_102 == 4
                    value_100 = value_103
                if value_100:
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l3449_c758abe69d_1.get()
                        _stmt_stack[-1].append(value_104)
                        if value_104.tag != 4:
                            raise PortableFault(1, None)
                        value_105 = value_104._read(0)
                        value_106 = value_105 == "length"
                        if value_106:
                            _stmt_stack.append([])
                            try:
                                value_107 = local_t2p_l3450_4d56c8ac06_2.get()
                                if value_107:
                                    _stmt_stack.append([])
                                    try:
                                        value_108 = _Cell("Cannot delete property 'length' of [object Array]")
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_108)
                                        _stmt_stack[-1].append(value_109)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                return False
                            finally:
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
                        value_110 = local_t2p_l3449_c758abe69d_1.get()
                        _stmt_stack[-1].append(value_110)
                        if value_110.tag != 4:
                            raise PortableFault(1, None)
                        value_111 = value_110._read(0)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_112)
                        local_t2p_l3455_4a2a5aa69a_113 = value_113
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_115 = local_t2p_l3455_4a2a5aa69a_113
                        value_116 = value_115 >= 0.0
                        value_117 = value_116
                        if value_116:
                            value_118 = local_t2p_l3455_4a2a5aa69a_113
                            value_119 = local_t2p_l3452_c8393e8ce0_13
                            if value_119.tag != 3:
                                raise PortableFault(1, None)
                            value_120 = value_119.cells[0].get()
                            _stmt_stack[-1].append(value_120)
                            if value_120 is None:
                                raise PortableFault(1, None)
                            value_121 = value_120.get()
                            _stmt_stack[-1].append(value_121)
                            value_122 = len(value_121.cells)
                            value_123 = int(value_122) & ((1 << 64) - 1)
                            value_124 = float(value_123)
                            value_125 = value_118 < value_124
                            value_117 = value_125
                        value_126 = value_117
                        if value_117:
                            value_127 = local_t2p_l3452_c8393e8ce0_13
                            if value_127.tag != 3:
                                raise PortableFault(1, None)
                            value_128 = value_127.cells[1].get()
                            _stmt_stack[-1].append(value_128)
                            if value_128 is None:
                                raise PortableFault(1, None)
                            value_129 = value_128.get()
                            _stmt_stack[-1].append(value_129)
                            value_130 = local_t2p_l3455_4a2a5aa69a_113
                            value_131 = value_130
                            if math.isnan(value_131):
                                value_131 = 0
                            elif math.isinf(value_131):
                                value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                            else:
                                value_131 = int(value_131)
                            value_132 = int(value_131) & ((1 << 64) - 1)
                            if value_132 < 0 or value_132 >= len(value_129.cells):
                                raise PortableFault(1, None)
                            value_133 = value_129.cells[value_132].get()
                            value_126 = value_133
                        if value_126:
                            with _roots.heap.statement_context:
                                value_134 = local_t2p_l3452_c8393e8ce0_13
                                if value_134.tag != 3:
                                    raise PortableFault(1, None)
                                value_135 = value_134.cells[2].get()
                                _stmt_stack[-1].append(value_135)
                                if value_135 is None:
                                    raise PortableFault(1, None)
                                value_136 = value_135.get()
                                _stmt_stack[-1].append(value_136)
                                value_137 = (value_136._fields[3].get() if value_136._addressed & (1 << 3) else value_136._fields[3])
                                if value_137:
                                    with _roots.heap.statement_context:
                                        value_138 = local_t2p_l3450_4d56c8ac06_2.get()
                                        if value_138:
                                            def value_139():
                                                nonlocal local_t2p_l3455_4a2a5aa69a_113
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_140 = local_t2p_l3455_4a2a5aa69a_113
                                                            local_t2p_l3456_e2f22c3609_140 = value_140
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_142 = local_t2p_l3456_e2f22c3609_140
                                                        value_143 = value_142 == 0.0
                                                        if value_143:
                                                            value_144 = "0"
                                                        else:
                                                            value_145 = local_t2p_l3456_e2f22c3609_140
                                                            value_146 = _roots.keep(_t2p_float_text(value_145, 64, "Decimal"))
                                                            value_144 = value_146
                                                        value_147 = _roots.keep(value_144)
                                                    value_148 = value_147 + "' of [object Array]"
                                                    value_149 = "Cannot delete property '" + value_148
                                                    value_150 = _Cell(value_149)
                                                    _stmt_stack[-1].append(value_150)
                                                    value_151 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_150)
                                                    _stmt_stack[-1].append(value_151)
                                            value_139()
                                        else:
                                            pass
                                    try:
                                        return False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            try:
                                value_152 = None
                                try:
                                    value_154 = local_t2p_l3452_c8393e8ce0_13
                                    if value_154.tag != 3:
                                        raise PortableFault(1, None)
                                    value_155 = value_154.cells[1].get()
                                    if value_155 is None:
                                        raise PortableFault(1, None)
                                    value_156 = value_155.get()
                                    value_153 = value_156
                                except PortableFault as value_157:
                                    value_152 = value_157
                                    value_153 = None
                                value_158 = local_t2p_l3455_4a2a5aa69a_113
                                value_159 = value_158
                                if math.isnan(value_159):
                                    value_159 = 0
                                elif math.isinf(value_159):
                                    value_159 = ((1 << 64) - 1) if value_159 > 0 else 0
                                else:
                                    value_159 = int(value_159)
                                value_160 = int(value_159) & ((1 << 64) - 1)
                                if value_152 is not None:
                                    raise value_152
                                if value_160 < 0 or value_160 >= len(value_153.cells):
                                    raise PortableFault(1, None)
                                value_153.cells[value_160].value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_161 = None
                                try:
                                    value_163 = local_t2p_l3452_c8393e8ce0_13
                                    if value_163.tag != 3:
                                        raise PortableFault(1, None)
                                    value_164 = value_163.cells[0].get()
                                    _stmt_stack[-1].append(value_164)
                                    if value_164 is None:
                                        raise PortableFault(1, None)
                                    value_165 = value_164.get()
                                    _stmt_stack[-1].append(value_165)
                                    value_162 = value_165
                                except PortableFault as value_166:
                                    value_161 = value_166
                                    value_162 = None
                                value_167 = local_t2p_l3455_4a2a5aa69a_113
                                value_168 = value_167
                                if math.isnan(value_168):
                                    value_168 = 0
                                elif math.isinf(value_168):
                                    value_168 = ((1 << 64) - 1) if value_168 > 0 else 0
                                else:
                                    value_168 = int(value_168)
                                value_169 = int(value_168) & ((1 << 64) - 1)
                                value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_170)
                                state._heap.poll()
                                if value_161 is not None:
                                    raise value_161
                                if value_169 < 0 or value_169 >= len(value_162.cells):
                                    raise PortableFault(1, None)
                                value_162.cells[value_169].value = value_170
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_171 = None
                                try:
                                    value_173 = local_t2p_l3452_c8393e8ce0_13
                                    if value_173.tag != 3:
                                        raise PortableFault(1, None)
                                    value_174 = value_173.cells[2].get()
                                    if value_174 is None:
                                        raise PortableFault(1, None)
                                    value_175 = value_174.get()
                                    value_172 = value_175
                                except PortableFault as value_176:
                                    value_171 = value_176
                                    value_172 = None
                                if value_171 is not None:
                                    raise value_171
                                value_172._cell(1).value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                return True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_177 = local_t2p_l3451_d935fdf43f_8
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = local_t2p_l3449_c758abe69d_1.get()
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf(state, value_178, value_180)
                local_t2p_l3457_b763ec8194_181 = value_181
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_183 = local_t2p_l3457_b763ec8194_181
                value_184 = value_183 < 0.0
                if value_184:
                    try:
                        return True
                    finally:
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
                value_185 = local_t2p_l3451_d935fdf43f_8
                if value_185 is None:
                    raise PortableFault(1, None)
                value_186 = value_185.get()
                _stmt_stack[-1].append(value_186)
                value_187 = (value_186._fields[3].get() if value_186._addressed & (1 << 3) else value_186._fields[3])
                _stmt_stack[-1].append(value_187)
                if value_187 is None:
                    raise PortableFault(1, None)
                value_188 = value_187.get()
                _stmt_stack[-1].append(value_188)
                value_189 = local_t2p_l3457_b763ec8194_181
                value_190 = value_189
                if math.isnan(value_190):
                    value_190 = 0
                elif math.isinf(value_190):
                    value_190 = ((1 << 64) - 1) if value_190 > 0 else 0
                else:
                    value_190 = int(value_190)
                value_191 = int(value_190) & ((1 << 64) - 1)
                if value_191 < 0 or value_191 >= len(value_188.cells):
                    raise PortableFault(1, None)
                value_192 = value_188.cells[value_191].get()
                _stmt_stack[-1].append(value_192)
                if value_192 is None:
                    raise PortableFault(1, None)
                value_193 = value_192.get()
                _stmt_stack[-1].append(value_193)
                value_194 = (value_193._fields[7].get() if value_193._addressed & (1 << 7) else value_193._fields[7])
                value_195 = not (value_194)
                if value_195:
                    _stmt_stack.append([])
                    try:
                        value_196 = local_t2p_l3450_4d56c8ac06_2.get()
                        value_197 = not (value_196)
                        if value_197:
                            try:
                                return False
                            finally:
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
                        value_198 = local_t2p_l3449_c758abe69d_1.get()
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_199)
                        value_201 = "Cannot delete property '" + value_200
                        value_202 = local_t2p_l3448_6dc95846fa_0.get()
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_propertyReceiverLabel_419_a4fe243084(state, value_203)
                        value_205 = value_204 + ""
                        value_206 = "' of " + value_205
                        value_207 = value_201 + value_206
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_208)
                        _stmt_stack[-1].append(value_209)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return False
                    finally:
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
                        value_210 = _Vector([], 0)
                        local_t2p_l3458_696b705923_210 = _roots.bind(_Cell(value_210))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_212 = _roots.keep(local_t2p_l3458_696b705923_210)
                    value_213 = value_212
                local_t2p_l3459_74a0134125_213 = value_213
                _roots.scopes[-1].append(local_t2p_l3459_74a0134125_213)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l3460_6f95e04e75_214 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_216 = local_t2p_l3460_6f95e04e75_214
                            value_217 = local_t2p_l3451_d935fdf43f_8
                            if value_217 is None:
                                raise PortableFault(1, None)
                            value_218 = value_217.get()
                            value_219 = (value_218._fields[3].get() if value_218._addressed & (1 << 3) else value_218._fields[3])
                            if value_219 is None:
                                raise PortableFault(1, None)
                            value_220 = value_219.get()
                            value_221 = len(value_220.cells)
                            value_222 = int(value_221) & ((1 << 64) - 1)
                            value_223 = float(value_222)
                            value_224 = value_216 < value_223
                            value_225 = value_224
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_225:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_226 = local_t2p_l3460_6f95e04e75_214
                                value_227 = local_t2p_l3457_b763ec8194_181
                                value_228 = value_226 != value_227
                                if value_228:
                                    with _roots.heap.statement_context:
                                        value_229 = local_t2p_l3459_74a0134125_213
                                        if value_229 is None:
                                            raise PortableFault(1, None)
                                        value_230 = value_229.get()
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = local_t2p_l3451_d935fdf43f_8
                                        if value_231 is None:
                                            raise PortableFault(1, None)
                                        value_232 = value_231.get()
                                        _stmt_stack[-1].append(value_232)
                                        value_233 = (value_232._fields[3].get() if value_232._addressed & (1 << 3) else value_232._fields[3])
                                        _stmt_stack[-1].append(value_233)
                                        if value_233 is None:
                                            raise PortableFault(1, None)
                                        value_234 = value_233.get()
                                        _stmt_stack[-1].append(value_234)
                                        value_235 = local_t2p_l3460_6f95e04e75_214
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
                                        value_238 = value_234.cells[value_237].get()
                                        _stmt_stack[-1].append(value_238)
                                        value_239 = value_230.capacity
                                        try:
                                            value_230.cells.append(_Cell(value_238))
                                            value_240 = len(value_230.cells)
                                            value_230.capacity = value_239 if value_240 <= value_239 else max(value_240, max(1, value_239 * 2))
                                            if value_230.capacity != value_239:
                                                value_230.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_241 = local_t2p_l3460_6f95e04e75_214
                                value_242 = value_241 + 1.0
                                local_t2p_l3460_6f95e04e75_214 = value_242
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
                value_243 = local_t2p_l3451_d935fdf43f_8
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                value_245 = local_t2p_l3459_74a0134125_213
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsReplaceProperties_4673__500cf1ac78(state, value_244, value_246)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_248 = local_t2p_l3449_c758abe69d_1.get()
                _stmt_stack[-1].append(value_248)
                value_249 = value_248.tag
                value_250 = value_249 == 4
                if value_250:
                    _stmt_stack.append([])
                    try:
                        value_251 = local_t2p_l3451_d935fdf43f_8
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = local_t2p_l3449_c758abe69d_1.get()
                        _stmt_stack[-1].append(value_253)
                        if value_253.tag != 4:
                            raise PortableFault(1, None)
                        value_254 = value_253._read(0)
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_disconnectArgumentAlias_3_0bd6e7a3a0(state, value_252, value_255)
                    except (_Return, _Thrown) as _stmt_error:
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
                return True
            finally:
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

_linked_fn_t2p_rt_core_ts_t2p_top_405267____adaa31a671 = False
def fn_t2p_rt_core_ts_t2p_top_405267____adaa31a671(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405267____adaa31a671"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405267____adaa31a671, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405267____adaa31a671:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_405267____adaa31a671 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBooleanGlobal_135565____93967f5365(state)
                _stmt_stack[-1].append(value_1)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_405657____b92c8dd54c = False
def fn_t2p_rt_core_ts_t2p_top_405657____b92c8dd54c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405657____b92c8dd54c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405657____b92c8dd54c, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405657____b92c8dd54c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_405657____b92c8dd54c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_9184c0ceed.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("valueOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_numberValueOf_385909____b40e6e0405(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_numberValueOf_385909____b40e6e0405, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_numberValueOf_385909____b40e6e0405), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_t2p_static_fn_88139____0a96695429(state, local_t2p_l3564_6062cf8774_0, local_t2p_l3565_edc7bc94bb_1, local_t2p_l3566_2e9f5dc92c_2, local_t2p_l3567_d118b66780_3):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_88139____0a96695429"
    with state._heap.frame(state, (local_t2p_l3564_6062cf8774_0, local_t2p_l3565_edc7bc94bb_1, local_t2p_l3566_2e9f5dc92c_2, local_t2p_l3567_d118b66780_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3564_6062cf8774_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3565_edc7bc94bb_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3566_2e9f5dc92c_2.get()
                _stmt_stack[-1].append(value_7)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_6, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_static_fn_262434____4d119d2472 = False
def fn_t2p_rt_core_ts_t2p_static_fn_262434____4d119d2472(state, local_t2p_l3570_2af2e6821a_0, local_t2p_l3571_8576c99ce4_1, local_t2p_l3572_054189089b_2):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_262434____4d119d2472"
    global _linked_fn_t2p_rt_core_ts_t2p_static_fn_262434____4d119d2472, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_static_fn_262434____4d119d2472:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_static_fn_262434____4d119d2472 = True
    with state._heap.frame(state, (local_t2p_l3570_2af2e6821a_0, local_t2p_l3571_8576c99ce4_1, local_t2p_l3572_054189089b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l3570_2af2e6821a_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                local_t2p_l3573_88326ceb44_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3573_88326ceb44_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l3570_2af2e6821a_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                state._heap.poll()
                if value_8 is not None:
                    raise value_8
                value_9._cell(0).value = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3573_88326ceb44_6
                value_15 = value_14.tag
                value_16 = value_15 == 7
                if value_16:
                    with _roots.heap.scope_context:
                        try:
                            value_17 = local_t2p_l3573_88326ceb44_6
                            if value_17.tag != 7:
                                raise PortableFault(1, None)
                            value_18 = value_17._read(0)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                            value_21 = _storage._copy_1ace6f09ebc9cd(value_20, False)
                            local_t2p_l3574_14e620f517_21 = value_21
                            _roots.scopes[-1].append(local_t2p_l3574_14e620f517_21)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l3574_14e620f517_21
                            value_24 = _storage._read_tag_1ace6f09ebc9cd(value_23, _roots.operands[-1])
                            value_25 = value_24 == 1
                            if value_25:
                                try:
                                    value_26 = None
                                    try:
                                        value_28 = local_t2p_l3574_14e620f517_21
                                        if value_28.tag != 1:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.cells[0].get()
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        value_27 = value_30
                                    except PortableFault as value_31:
                                        value_26 = value_31
                                        value_27 = None
                                    if value_26 is not None:
                                        raise value_26
                                    value_27._cell(2).value = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = None
                                    try:
                                        value_34 = local_t2p_l3574_14e620f517_21
                                        if value_34.tag != 1:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.cells[0].get()
                                        _stmt_stack[-1].append(value_35)
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        _stmt_stack[-1].append(value_36)
                                        value_33 = value_36
                                    except PortableFault as value_37:
                                        value_32 = value_37
                                        value_33 = None
                                    value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_38)
                                    state._heap.poll()
                                    if value_32 is not None:
                                        raise value_32
                                    value_33._cell(0).value = value_38
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_39 = None
                                    try:
                                        value_41 = local_t2p_l3574_14e620f517_21
                                        if value_41.tag != 1:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.cells[0].get()
                                        _stmt_stack[-1].append(value_42)
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_42.get()
                                        _stmt_stack[-1].append(value_43)
                                        value_40 = value_43
                                    except PortableFault as value_44:
                                        value_39 = value_44
                                        value_40 = None
                                    value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_45)
                                    state._heap.poll()
                                    if value_39 is not None:
                                        raise value_39
                                    value_40._cell(1).value = value_45
                                except (_Return, _Thrown) as _stmt_error:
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
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_46)
                state._heap.poll()
                _roots.operands[0].append(value_46)
                return value_46
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846 = False
def fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846(state):
    "Generated function: fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846"
    global _linked_fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_syntaxErrorClassCache_145_39356935db = False
def fn_t2p_rt_core_ts_syntaxErrorClassCache_145_39356935db(state):
    "Generated function: fn_t2p_rt_core_ts_syntaxErrorClassCache_145_39356935db"
    global _linked_fn_t2p_rt_core_ts_syntaxErrorClassCache_145_39356935db, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_syntaxErrorClassCache_145_39356935db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_syntaxErrorClassCache_145_39356935db = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_objectGlobalCache_14834___e503cdb571 = False
def fn_t2p_rt_core_ts_objectGlobalCache_14834___e503cdb571(state):
    "Generated function: fn_t2p_rt_core_ts_objectGlobalCache_14834___e503cdb571"
    global _linked_fn_t2p_rt_core_ts_objectGlobalCache_14834___e503cdb571, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectGlobalCache_14834___e503cdb571:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectGlobalCache_14834___e503cdb571 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_objectPrototype_16240___i_4d2c3d680e = False
def fn_t2p_rt_core_ts_objectPrototype_16240___i_4d2c3d680e(state):
    "Generated function: fn_t2p_rt_core_ts_objectPrototype_16240___i_4d2c3d680e"
    global _linked_fn_t2p_rt_core_ts_objectPrototype_16240___i_4d2c3d680e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectPrototype_16240___i_4d2c3d680e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectPrototype_16240___i_4d2c3d680e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_1)
                        with _roots.heap.scope_context:
                            try:
                                value_2 = _Vector([], 0)
                                local_t2p_l1_135d58562b_2 = _roots.bind(_Cell(value_2))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_4 = _roots.keep(local_t2p_l1_135d58562b_2)
                            value_5 = value_4
                        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4549____53cb4a73b9._empty_0
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_8)
                        with _roots.heap.scope_context:
                            try:
                                value_9 = _Vector([], 0)
                                local_t2p_l2_2f5406a576_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_11 = _roots.keep(local_t2p_l2_2f5406a576_9)
                            value_12 = value_11
                        with _roots.heap.scope_context:
                            try:
                                value_13 = _Vector([], 0)
                                local_t2p_l3_4724bf89c3_13 = _roots.bind(_Cell(value_13))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_15 = _roots.keep(local_t2p_l3_4724bf89c3_13)
                            value_16 = value_15
                        value_17 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(value_1, "", "", value_5, value_6, value_7, value_8, "", True, False, "", value_12, value_16))
                        local_t2p_l4_683efe3e44_17 = _roots.bind(_Cell(value_17))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l4_683efe3e44_17)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_jsTypedArrayNames_52972___1f308dc8fa(state):
    "Generated function: fn_t2p_rt_core_ts_jsTypedArrayNames_52972___1f308dc8fa"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("Uint8Array", "Int32Array", "Uint32Array", "Float64Array",)]
                        value_2 = _Vector(value_1, 4)
                        local_t2p_l5_b0cb50bf84_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l5_b0cb50bf84_2)
                    value_5 = value_4
                _roots.operands[0].append(value_5)
                return value_5
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_restrictedFunctionThrower_c417508962 = False
def fn_t2p_rt_core_ts_restrictedFunctionThrower_c417508962(state):
    "Generated function: fn_t2p_rt_core_ts_restrictedFunctionThrower_c417508962"
    global _linked_fn_t2p_rt_core_ts_restrictedFunctionThrower_c417508962, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_restrictedFunctionThrower_c417508962:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_restrictedFunctionThrower_c417508962 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_270628_done___ini_1fed0ada39 = False
def fn_t2p_rt_core_ts_t2p_top_270628_done___ini_1fed0ada39(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270628_done___ini_1fed0ada39"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270628_done___ini_1fed0ada39, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270628_done___ini_1fed0ada39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_270628_done___ini_1fed0ada39 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_270628____61a7784139(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_271518_done___ini_95455d5d25 = False
def fn_t2p_rt_core_ts_t2p_top_271518_done___ini_95455d5d25(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271518_done___ini_95455d5d25"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271518_done___ini_95455d5d25, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271518_done___ini_95455d5d25:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_top_271518_done___ini_95455d5d25 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_271518____c8b8313850(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_271610_done___ini_e9cf7695c5 = False
def fn_t2p_rt_core_ts_t2p_top_271610_done___ini_e9cf7695c5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271610_done___ini_e9cf7695c5"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271610_done___ini_e9cf7695c5, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271610_done___ini_e9cf7695c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_271610_done___ini_e9cf7695c5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_271610____c8587af465(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_271655_done___ini_b275c37729 = False
def fn_t2p_rt_core_ts_t2p_top_271655_done___ini_b275c37729(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271655_done___ini_b275c37729"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271655_done___ini_b275c37729, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271655_done___ini_b275c37729:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_271655_done___ini_b275c37729 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_271655____568895b742(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_272303_done___ini_44bbb561a3 = False
def fn_t2p_rt_core_ts_t2p_top_272303_done___ini_44bbb561a3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272303_done___ini_44bbb561a3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272303_done___ini_44bbb561a3, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272303_done___ini_44bbb561a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_272303_done___ini_44bbb561a3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_272303____fecf5283ca(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_272418_done___ini_d24ebc9da9 = False
def fn_t2p_rt_core_ts_t2p_top_272418_done___ini_d24ebc9da9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272418_done___ini_d24ebc9da9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272418_done___ini_d24ebc9da9, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272418_done___ini_d24ebc9da9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_272418_done___ini_d24ebc9da9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_272418____663706cbc4(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_272633_done___ini_0b334e24da = False
def fn_t2p_rt_core_ts_t2p_top_272633_done___ini_0b334e24da(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272633_done___ini_0b334e24da"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272633_done___ini_0b334e24da, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272633_done___ini_0b334e24da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_272633_done___ini_0b334e24da = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_272633____908f5f3d6a(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984 = False
def fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_273713_done___ini_e72058a6f8 = False
def fn_t2p_rt_core_ts_t2p_top_273713_done___ini_e72058a6f8(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273713_done___ini_e72058a6f8"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273713_done___ini_e72058a6f8, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273713_done___ini_e72058a6f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_273713_done___ini_e72058a6f8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_273713____6c7dc874b6(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_arrayIteratorPrototype_27_3afce1148b = False
def fn_t2p_rt_core_ts_arrayIteratorPrototype_27_3afce1148b(state):
    "Generated function: fn_t2p_rt_core_ts_arrayIteratorPrototype_27_3afce1148b"
    global _linked_fn_t2p_rt_core_ts_arrayIteratorPrototype_27_3afce1148b, unit_232313f05355, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayIteratorPrototype_27_3afce1148b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayIteratorPrototype_27_3afce1148b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_iteratorPrototype_66758___a5fcd53b4b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_realmHostRun_401617___ini_b619e0aabf = False
def fn_t2p_rt_core_ts_realmHostRun_401617___ini_b619e0aabf(state):
    "Generated function: fn_t2p_rt_core_ts_realmHostRun_401617___ini_b619e0aabf"
    global _linked_fn_t2p_rt_core_ts_realmHostRun_401617___ini_b619e0aabf, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_realmHostRun_401617___ini_b619e0aabf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_realmHostRun_401617___ini_b619e0aabf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke(argument0):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_emptyRealmHostRun_401808__4721b1b99a(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_emptyRealmHostRun_401808__4721b1b99a, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_emptyRealmHostRun_401808__4721b1b99a), (state, ))
                value_2 = _roots.keep(value_1())
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_405095_done___ini_8e8f65e575 = False
def fn_t2p_rt_core_ts_t2p_top_405095_done___ini_8e8f65e575(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405095_done___ini_8e8f65e575"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405095_done___ini_8e8f65e575, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405095_done___ini_8e8f65e575:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_405095_done___ini_8e8f65e575 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_405095____461ab1095d(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_405989_done___ini_1ef26b9f34 = False
def fn_t2p_rt_core_ts_t2p_top_405989_done___ini_1ef26b9f34(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405989_done___ini_1ef26b9f34"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405989_done___ini_1ef26b9f34, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405989_done___ini_1ef26b9f34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_405989_done___ini_1ef26b9f34 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_405989____185ca7bad6(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
