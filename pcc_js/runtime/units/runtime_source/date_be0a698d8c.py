# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_date_ts_slots_1153____bc8abb92e6 = False
def fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, local_t2p_l14804_6ee8a19c0b_0, local_t2p_l14805_5557b32585_1, local_t2p_l14806_15d408af50_2):
    "Generated function: fn_t2p_rt_date_ts_slots_1153____bc8abb92e6"
    global _linked_fn_t2p_rt_date_ts_slots_1153____bc8abb92e6, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_slots_1153____bc8abb92e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_slots_1153____bc8abb92e6 = True
    with state._heap.frame(state, (local_t2p_l14804_6ee8a19c0b_0, local_t2p_l14805_5557b32585_1, local_t2p_l14806_15d408af50_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14804_6ee8a19c0b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 == 7
                if value_6:
                    with _roots.heap.scope_context:
                        try:
                            value_7 = local_t2p_l14804_6ee8a19c0b_0.get()
                            if value_7.tag != 7:
                                raise PortableFault(1, None)
                            value_8 = value_7._read(0)
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                            value_11 = _storage._copy_bd2038ed2e069f(value_10, False)
                            local_t2p_l14807_4f7bffc7ea_11 = value_11
                            _roots.scopes[-1].append(local_t2p_l14807_4f7bffc7ea_11)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l14807_4f7bffc7ea_11
                            value_14 = _storage._read_tag_bd2038ed2e069f(value_13, _roots.operands[-1])
                            value_15 = value_14 == 2
                            if value_15:
                                try:
                                    value_16 = local_t2p_l14807_4f7bffc7ea_11
                                    if value_16.tag != 2:
                                        raise PortableFault(1, None)
                                    value_17 = value_16._read(0)
                                    _roots.operands[0].append(value_17)
                                    return value_17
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
                value_18 = local_t2p_l14806_15d408af50_2.get()
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("this is not a Date object.")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19)
                        _stmt_stack[-1].append(value_20)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_21 = _Cell("Date")
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l14805_5557b32585_1.get()
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l14804_6ee8a19c0b_0.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6(state, value_21, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    try:
                        if 0.0 == 0.0:
                            value_28 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_28 = 0.0 / 0.0
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9350____f725904481(value_28)
                        local_t2p_l14808_8b9af89be3_29 = _roots.bind(_Cell(value_29))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l14808_8b9af89be3_29)
                    value_32 = value_31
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

_linked_fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9 = False
def fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9(state, local_t2p_l14809_83049c141b_0, local_t2p_l14810_fd18388bde_1):
    "Generated function: fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9"
    global _linked_fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9 = True
    with state._heap.frame(state, (local_t2p_l14809_83049c141b_0, local_t2p_l14810_fd18388bde_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14809_83049c141b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("valueOf")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
                _stmt_stack[-1].append(value_12)
                state._heap.poll()
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a = False
def fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a(state, local_t2p_l14811_279180dedd_0, local_t2p_l14812_87bd25563a_1):
    "Generated function: fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a"
    global _linked_fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_e9780ac52faa, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a = True
    with state._heap.frame(state, (local_t2p_l14811_279180dedd_0, local_t2p_l14812_87bd25563a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14811_279180dedd_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("setTime")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l14813_6d3739107c_8 = value_8
                _roots.scopes[-1].append(local_t2p_l14813_6d3739107c_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l14812_87bd25563a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(0.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_14)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7(state, value_16)
                local_t2p_l14814_24b282f214_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = None
                try:
                    value_21 = local_t2p_l14813_6d3739107c_8
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = local_t2p_l14814_24b282f214_17
                if value_19 is not None:
                    raise value_19
                value_20._cell(0).value = value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l14814_24b282f214_17
                value_26 = value_25
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
                _stmt_stack[-1].append(value_27)
                state._heap.poll()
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

_linked_fn_t2p_rt_date_ts_localOffset_1815____dceba3e178 = False
def fn_t2p_rt_date_ts_localOffset_1815____dceba3e178(state, local_t2p_l14815_f8f1d84b82_0) -> float:
    "Generated function: fn_t2p_rt_date_ts_localOffset_1815____dceba3e178"
    global _linked_fn_t2p_rt_date_ts_localOffset_1815____dceba3e178, unit_302496467c1c, unit_978244ecfe9e, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_date_ts_localOffset_1815____dceba3e178:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_date_ts_localOffset_1815____dceba3e178 = True
    with state._heap.frame(state, (local_t2p_l14815_f8f1d84b82_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("TZ")
                _stmt_stack[-1].append(value_2)
                value_3 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_b003bb3c2d(state, value_2)
                value_4 = not (value_3)
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("t2p: Date local time after source TZ changes needs a named-zone provider")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_5)
                        _stmt_stack[-1].append(value_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l14815_f8f1d84b82_0.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostLocalUtcOffsetS_d3ee42c4ad(state, value_8)
                local_t2p_l14816_5eba1a1583_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l14816_5eba1a1583_9
                value_12 = -(86400.0)
                value_13 = value_11 < value_12
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l14816_5eba1a1583_9
                    value_16 = value_15 > 86400.0
                    value_14 = value_16
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("t2p: Date local offset exceeds the admitted one-day profile")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_17)
                        _stmt_stack[-1].append(value_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l14816_5eba1a1583_9
                return value_19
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

_linked_fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba = False
def fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba(state, local_t2p_l14817_5957511a07_0, local_t2p_l14818_e61abeab15_1):
    "Generated function: fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba"
    global _linked_fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba:
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba = True
    with state._heap.frame(state, (local_t2p_l14817_5957511a07_0, local_t2p_l14818_e61abeab15_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14818_e61abeab15_1.get()
                value_4 = not (value_3)
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l14817_5957511a07_0.get()
                    value_7 = _Cell(value_6)
                    _stmt_stack[-1].append(value_7)
                    value_8 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_7)
                    value_9 = not (value_8)
                    value_5 = value_9
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l14817_5957511a07_0.get()
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        _roots.operands[0].append(value_12)
                        return value_12
                    except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l14817_5957511a07_0.get()
                value_14 = local_t2p_l14817_5957511a07_0.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_date_ts_localOffset_1815____dceba3e178(state, value_15)
                value_17 = value_16 * 1000.0
                value_18 = value_13 + value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5(state, value_19)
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

_linked_fn_t2p_rt_date_ts_localInstant_2602____68b1b9030f = False
def fn_t2p_rt_date_ts_localInstant_2602____68b1b9030f(state, local_t2p_l14819_b3b52568a6_0) -> float:
    "Generated function: fn_t2p_rt_date_ts_localInstant_2602____68b1b9030f"
    global _linked_fn_t2p_rt_date_ts_localInstant_2602____68b1b9030f, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_localInstant_2602____68b1b9030f:
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_localInstant_2602____68b1b9030f = True
    with state._heap.frame(state, (local_t2p_l14819_b3b52568a6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14819_b3b52568a6_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_3)
                value_5 = not (value_4)
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l14819_b3b52568a6_0.get()
                    value_8 = -(8640000086400000.0)
                    value_9 = value_7 < value_8
                    value_6 = value_9
                value_10 = value_6
                if not value_6:
                    value_11 = local_t2p_l14819_b3b52568a6_0.get()
                    value_12 = value_11 > 8640000086400000.0
                    value_10 = value_12
                if value_10:
                    try:
                        if 0.0 == 0.0:
                            value_13 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_13 = 0.0 / 0.0
                        return value_13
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
                value_14 = local_t2p_l14819_b3b52568a6_0.get()
                value_15 = value_14 - 86400000.0
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_date_ts_localOffset_1815____dceba3e178(state, value_16)
                local_t2p_l14820_1148e2256b_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l14819_b3b52568a6_0.get()
                value_20 = local_t2p_l14820_1148e2256b_17
                value_21 = value_20 * 1000.0
                value_22 = value_19 - value_21
                local_t2p_l14821_42c433e787_22 = value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l14821_42c433e787_22
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_t2p_rt_date_ts_localOffset_1815____dceba3e178(state, value_25)
                value_27 = local_t2p_l14820_1148e2256b_17
                value_28 = value_26 == value_27
                if value_28:
                    try:
                        value_29 = local_t2p_l14821_42c433e787_22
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
                value_30 = local_t2p_l14819_b3b52568a6_0.get()
                value_31 = value_30 + 86400000.0
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = fn_t2p_rt_date_ts_localOffset_1815____dceba3e178(state, value_32)
                local_t2p_l14822_1cb51910b2_33 = value_33
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l14819_b3b52568a6_0.get()
                value_36 = local_t2p_l14822_1cb51910b2_33
                value_37 = value_36 * 1000.0
                value_38 = value_35 - value_37
                local_t2p_l14823_f7dc034405_38 = value_38
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l14823_f7dc034405_38
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = fn_t2p_rt_date_ts_localOffset_1815____dceba3e178(state, value_41)
                value_43 = local_t2p_l14822_1cb51910b2_33
                value_44 = value_42 == value_43
                if value_44:
                    value_46 = local_t2p_l14823_f7dc034405_38
                    value_45 = value_46
                else:
                    value_47 = local_t2p_l14821_42c433e787_22
                    value_45 = value_47
                return value_45
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_date_ts_setClock_3014____2057165acf = False
def fn_t2p_rt_date_ts_setClock_3014____2057165acf(state, local_t2p_l14824_4954a3ffe4_0, local_t2p_l14825_8c7e718c03_1, local_t2p_l14826_4bbd8e008c_2, local_t2p_l14827_3ee01ed4ee_3):
    "Generated function: fn_t2p_rt_date_ts_setClock_3014____2057165acf"
    global _linked_fn_t2p_rt_date_ts_setClock_3014____2057165acf, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_e9780ac52faa, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_date_ts_setClock_3014____2057165acf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_date_ts_setClock_3014____2057165acf = True
    with state._heap.frame(state, (local_t2p_l14824_4954a3ffe4_0, local_t2p_l14825_8c7e718c03_1, local_t2p_l14826_4bbd8e008c_2, local_t2p_l14827_3ee01ed4ee_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l14824_4954a3ffe4_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_7, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l14828_8f7471eed4_10 = value_10
                _roots.scopes[-1].append(local_t2p_l14828_8f7471eed4_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l14828_8f7471eed4_10
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                local_t2p_l14829_8f329a4400_14 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_16 = _Vector([], 0)
                        local_t2p_l14830_445dcd69a0_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l14830_445dcd69a0_16)
                    value_19 = value_18
                local_t2p_l14831_fccf7977e8_19 = value_19
                _roots.scopes[-1].append(local_t2p_l14831_fccf7977e8_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l14832_0b0a1c491d_20 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_22 = local_t2p_l14832_0b0a1c491d_20
                            value_23 = local_t2p_l14826_4bbd8e008c_2.get()
                            value_24 = 4.0 - value_23
                            value_25 = value_22 < value_24
                            value_26 = value_25
                            if value_25:
                                value_27 = local_t2p_l14832_0b0a1c491d_20
                                value_28 = value_27 == 0.0
                                value_29 = value_28
                                if not value_28:
                                    value_30 = local_t2p_l14832_0b0a1c491d_20
                                    value_31 = local_t2p_l14825_8c7e718c03_1.get()
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    value_33 = len(value_32.cells)
                                    value_34 = int(value_33) & ((1 << 64) - 1)
                                    value_35 = float(value_34)
                                    value_36 = value_30 < value_35
                                    value_29 = value_36
                                value_26 = value_29
                            value_37 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_37:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l14831_fccf7977e8_19
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l14825_8c7e718c03_1.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l14832_0b0a1c491d_20
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_41, value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_45)
                                value_47 = value_39.capacity
                                try:
                                    value_39.cells.append(_Cell(value_46))
                                    value_48 = len(value_39.cells)
                                    value_39.capacity = value_47 if value_48 <= value_47 else max(value_48, max(1, value_47 * 2))
                                    if value_39.capacity != value_47:
                                        value_39.owner = object()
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
                                value_49 = local_t2p_l14832_0b0a1c491d_20
                                value_50 = value_49 + 1.0
                                local_t2p_l14832_0b0a1c491d_20 = value_50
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
                value_51 = local_t2p_l14829_8f329a4400_14
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l14827_3ee01ed4ee_3.get()
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba(state, value_52, value_54)
                _stmt_stack[-1].append(value_55)
                local_t2p_l14833_dcebfd6b98_55 = value_55
                _roots.scopes[-1].append(local_t2p_l14833_dcebfd6b98_55)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_57 = local_t2p_l14833_dcebfd6b98_55
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_58 = value_57.get()
                        value_59 = (value_58._fields[4].get() if value_58._addressed & (1 << 4) else value_58._fields[4])
                        value_60 = _Cell(value_59)
                        value_61 = local_t2p_l14833_dcebfd6b98_55
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61.get()
                        value_63 = (value_62._fields[5].get() if value_62._addressed & (1 << 5) else value_62._fields[5])
                        value_64 = _Cell(value_63)
                        value_65 = local_t2p_l14833_dcebfd6b98_55
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_66 = value_65.get()
                        value_67 = (value_66._fields[6].get() if value_66._addressed & (1 << 6) else value_66._fields[6])
                        value_68 = _Cell(value_67)
                        value_69 = local_t2p_l14833_dcebfd6b98_55
                        if value_69 is None:
                            raise PortableFault(1, None)
                        value_70 = value_69.get()
                        value_71 = (value_70._fields[7].get() if value_70._addressed & (1 << 7) else value_70._fields[7])
                        value_72 = _Cell(value_71)
                        value_73 = _Vector([value_60, value_64, value_68, value_72], 4)
                        local_t2p_l14834_123e301eb2_73 = _roots.bind(_Cell(value_73))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = _roots.keep(local_t2p_l14834_123e301eb2_73)
                    value_76 = value_75
                local_t2p_l14835_be67775c20_76 = value_76
                _roots.scopes[-1].append(local_t2p_l14835_be67775c20_76)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l14836_dba946b1ce_77 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_79 = local_t2p_l14836_dba946b1ce_77
                            value_80 = local_t2p_l14831_fccf7977e8_19
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            value_82 = len(value_81.cells)
                            value_83 = int(value_82) & ((1 << 64) - 1)
                            value_84 = float(value_83)
                            value_85 = value_79 < value_84
                            value_86 = value_85
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_86:
                            break
                        try:
                            try:
                                value_87 = None
                                try:
                                    value_89 = local_t2p_l14835_be67775c20_76
                                    if value_89 is None:
                                        raise PortableFault(1, None)
                                    value_90 = value_89.get()
                                    value_88 = value_90
                                except PortableFault as value_91:
                                    value_87 = value_91
                                    value_88 = None
                                value_92 = local_t2p_l14826_4bbd8e008c_2.get()
                                value_93 = local_t2p_l14836_dba946b1ce_77
                                value_94 = value_92 + value_93
                                value_95 = value_94
                                if math.isnan(value_95):
                                    value_95 = 0
                                elif math.isinf(value_95):
                                    value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                                else:
                                    value_95 = int(value_95)
                                value_96 = int(value_95) & ((1 << 64) - 1)
                                value_97 = local_t2p_l14831_fccf7977e8_19
                                if value_97 is None:
                                    raise PortableFault(1, None)
                                value_98 = value_97.get()
                                value_99 = local_t2p_l14836_dba946b1ce_77
                                value_100 = value_99
                                if math.isnan(value_100):
                                    value_100 = 0
                                elif math.isinf(value_100):
                                    value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                                else:
                                    value_100 = int(value_100)
                                value_101 = int(value_100) & ((1 << 64) - 1)
                                if value_101 < 0 or value_101 >= len(value_98.cells):
                                    raise PortableFault(1, None)
                                value_102 = value_98.cells[value_101].get()
                                if value_87 is not None:
                                    raise value_87
                                if value_96 < 0 or value_96 >= len(value_88.cells):
                                    raise PortableFault(1, None)
                                value_88.cells[value_96].value = value_102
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
                                value_103 = local_t2p_l14836_dba946b1ce_77
                                value_104 = value_103 + 1.0
                                local_t2p_l14836_dba946b1ce_77 = value_104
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
                value_105 = local_t2p_l14833_dcebfd6b98_55
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105.get()
                _stmt_stack[-1].append(value_106)
                value_107 = (value_106._fields[0].get() if value_106._addressed & (1 << 0) else value_106._fields[0])
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = local_t2p_l14833_dcebfd6b98_55
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109.get()
                _stmt_stack[-1].append(value_110)
                value_111 = (value_110._fields[1].get() if value_110._addressed & (1 << 1) else value_110._fields[1])
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l14833_dcebfd6b98_55
                if value_113 is None:
                    raise PortableFault(1, None)
                value_114 = value_113.get()
                _stmt_stack[-1].append(value_114)
                value_115 = (value_114._fields[2].get() if value_114._addressed & (1 << 2) else value_114._fields[2])
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686(state, value_108, value_112, value_116)
                value_118 = value_117 * 86400000.0
                value_119 = local_t2p_l14835_be67775c20_76
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119.get()
                _stmt_stack[-1].append(value_120)
                value_121 = 0.0
                if math.isnan(value_121):
                    value_121 = 0
                elif math.isinf(value_121):
                    value_121 = ((1 << 64) - 1) if value_121 > 0 else 0
                else:
                    value_121 = int(value_121)
                value_122 = int(value_121) & ((1 << 64) - 1)
                if value_122 < 0 or value_122 >= len(value_120.cells):
                    raise PortableFault(1, None)
                value_123 = value_120.cells[value_122].get()
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = local_t2p_l14835_be67775c20_76
                if value_125 is None:
                    raise PortableFault(1, None)
                value_126 = value_125.get()
                _stmt_stack[-1].append(value_126)
                value_127 = 1.0
                if math.isnan(value_127):
                    value_127 = 0
                elif math.isinf(value_127):
                    value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
                else:
                    value_127 = int(value_127)
                value_128 = int(value_127) & ((1 << 64) - 1)
                if value_128 < 0 or value_128 >= len(value_126.cells):
                    raise PortableFault(1, None)
                value_129 = value_126.cells[value_128].get()
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = local_t2p_l14835_be67775c20_76
                if value_131 is None:
                    raise PortableFault(1, None)
                value_132 = value_131.get()
                _stmt_stack[-1].append(value_132)
                value_133 = 2.0
                if math.isnan(value_133):
                    value_133 = 0
                elif math.isinf(value_133):
                    value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
                else:
                    value_133 = int(value_133)
                value_134 = int(value_133) & ((1 << 64) - 1)
                if value_134 < 0 or value_134 >= len(value_132.cells):
                    raise PortableFault(1, None)
                value_135 = value_132.cells[value_134].get()
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = local_t2p_l14835_be67775c20_76
                if value_137 is None:
                    raise PortableFault(1, None)
                value_138 = value_137.get()
                _stmt_stack[-1].append(value_138)
                value_139 = 3.0
                if math.isnan(value_139):
                    value_139 = 0
                elif math.isinf(value_139):
                    value_139 = ((1 << 64) - 1) if value_139 > 0 else 0
                else:
                    value_139 = int(value_139)
                value_140 = int(value_139) & ((1 << 64) - 1)
                if value_140 < 0 or value_140 >= len(value_138.cells):
                    raise PortableFault(1, None)
                value_141 = value_138.cells[value_140].get()
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c(state, value_124, value_130, value_136, value_142)
                value_144 = value_118 + value_143
                local_t2p_l14837_13ec620b59_144 = value_144
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_146 = None
                try:
                    value_148 = local_t2p_l14828_8f7471eed4_10
                    if value_148 is None:
                        raise PortableFault(1, None)
                    value_149 = value_148.get()
                    _stmt_stack[-1].append(value_149)
                    value_147 = value_149
                except PortableFault as value_150:
                    value_146 = value_150
                    value_147 = None
                value_151 = local_t2p_l14827_3ee01ed4ee_3.get()
                if value_151:
                    value_153 = local_t2p_l14837_13ec620b59_144
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = fn_t2p_rt_date_ts_localInstant_2602____68b1b9030f(state, value_154)
                    value_152 = value_155
                else:
                    value_156 = local_t2p_l14837_13ec620b59_144
                    value_152 = value_156
                value_157 = _Cell(value_152)
                _stmt_stack[-1].append(value_157)
                value_158 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7(state, value_157)
                if value_146 is not None:
                    raise value_146
                value_147._cell(0).value = value_158
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_159 = local_t2p_l14828_8f7471eed4_10
                if value_159 is None:
                    raise PortableFault(1, None)
                value_160 = value_159.get()
                _stmt_stack[-1].append(value_160)
                value_161 = (value_160._fields[0].get() if value_160._addressed & (1 << 0) else value_160._fields[0])
                value_162 = value_161
                value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_162,))
                _stmt_stack[-1].append(value_163)
                state._heap.poll()
                _roots.operands[0].append(value_163)
                return value_163
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4 = False
def fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4(state, local_t2p_l14838_544640b820_0, local_t2p_l14839_6c848f289d_1):
    "Generated function: fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4"
    global _linked_fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4, unit_192377749bcf, unit_d79bc5f7d0bd, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4 = True
    with state._heap.frame(state, (local_t2p_l14838_544640b820_0, local_t2p_l14839_6c848f289d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14838_544640b820_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                local_t2p_l14840_87e837952e_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l14840_87e837952e_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_13)
                value_15 = not (value_14)
                if value_15:
                    _stmt_stack.append([])
                    try:
                        if 0.0 == 0.0:
                            value_16 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_16 = 0.0 / 0.0
                        value_17 = value_16
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        state._heap.poll()
                        _roots.operands[0].append(value_18)
                        return value_18
                    except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l14840_87e837952e_10
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_date_ts_localOffset_1815____dceba3e178(state, value_20)
                value_22 = -(value_21)
                if 60.0 == 0.0:
                    value_23 = float('nan') if value_22 == 0.0 or math.isnan(value_22) else math.copysign(float('inf'), value_22 * math.copysign(1.0, 60.0))
                else:
                    value_23 = value_22 / 60.0
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_24)
                local_t2p_l14841_fbb52b4563_25 = value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l14841_fbb52b4563_25
                value_28 = value_27 == 0.0
                if value_28:
                    value_29 = 0.0
                else:
                    value_30 = local_t2p_l14841_fbb52b4563_25
                    value_29 = value_30
                value_31 = value_29
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_31,))
                _stmt_stack[-1].append(value_32)
                state._heap.poll()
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

_linked_fn_t2p_rt_date_ts_readField_4007____518ffa331b = False
def fn_t2p_rt_date_ts_readField_4007____518ffa331b(state, local_t2p_l14842_0d795f2b6c_0, local_t2p_l14843_b220fd482c_1, local_t2p_l14844_1e1233658c_2):
    "Generated function: fn_t2p_rt_date_ts_readField_4007____518ffa331b"
    global _linked_fn_t2p_rt_date_ts_readField_4007____518ffa331b, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_readField_4007____518ffa331b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_readField_4007____518ffa331b = True
    with state._heap.frame(state, (local_t2p_l14842_0d795f2b6c_0, local_t2p_l14843_b220fd482c_1, local_t2p_l14844_1e1233658c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14842_0d795f2b6c_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_6, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l14844_1e1233658c_2.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba(state, value_12, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l14845_a6df2a6e66_15 = value_15
                _roots.scopes[-1].append(local_t2p_l14845_a6df2a6e66_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l14843_b220fd482c_1.get()
                value_18 = value_17 == 0.0
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l14845_a6df2a6e66_15
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                        value_22 = value_21
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        state._heap.poll()
                        _roots.operands[0].append(value_23)
                        return value_23
                    except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l14843_b220fd482c_1.get()
                value_25 = value_24 == 1.0
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l14845_a6df2a6e66_15
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                        value_29 = value_28
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        state._heap.poll()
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
                value_31 = local_t2p_l14843_b220fd482c_1.get()
                value_32 = value_31 == 2.0
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l14845_a6df2a6e66_15
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                        value_36 = value_35
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        state._heap.poll()
                        _roots.operands[0].append(value_37)
                        return value_37
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l14843_b220fd482c_1.get()
                value_39 = value_38 == 3.0
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l14845_a6df2a6e66_15
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = (value_41._fields[3].get() if value_41._addressed & (1 << 3) else value_41._fields[3])
                        value_43 = value_42
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        state._heap.poll()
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
                value_45 = local_t2p_l14843_b220fd482c_1.get()
                value_46 = value_45 == 4.0
                if value_46:
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l14845_a6df2a6e66_15
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = (value_48._fields[4].get() if value_48._addressed & (1 << 4) else value_48._fields[4])
                        value_50 = value_49
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        state._heap.poll()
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
                value_52 = local_t2p_l14843_b220fd482c_1.get()
                value_53 = value_52 == 5.0
                if value_53:
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l14845_a6df2a6e66_15
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = (value_55._fields[5].get() if value_55._addressed & (1 << 5) else value_55._fields[5])
                        value_57 = value_56
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_57,))
                        _stmt_stack[-1].append(value_58)
                        state._heap.poll()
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
                value_59 = local_t2p_l14843_b220fd482c_1.get()
                value_60 = value_59 == 6.0
                if value_60:
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l14845_a6df2a6e66_15
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = (value_62._fields[6].get() if value_62._addressed & (1 << 6) else value_62._fields[6])
                        value_64 = value_63
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_64,))
                        _stmt_stack[-1].append(value_65)
                        state._heap.poll()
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
                value_66 = local_t2p_l14845_a6df2a6e66_15
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _stmt_stack[-1].append(value_67)
                value_68 = (value_67._fields[7].get() if value_67._addressed & (1 << 7) else value_67._fields[7])
                value_69 = value_68
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_69,))
                _stmt_stack[-1].append(value_70)
                state._heap.poll()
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

_linked_fn_t2p_rt_date_ts_digits_4485____26a5eec121 = False
def fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, local_t2p_l14846_f6a9fae489_0, local_t2p_l14847_0e57a44fb8_1) -> str:
    "Generated function: fn_t2p_rt_date_ts_digits_4485____26a5eec121"
    global _linked_fn_t2p_rt_date_ts_digits_4485____26a5eec121, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_digits_4485____26a5eec121:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_digits_4485____26a5eec121 = True
    with state._heap.frame(state, (local_t2p_l14846_f6a9fae489_0, local_t2p_l14847_0e57a44fb8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14846_f6a9fae489_0.get()
                value_4 = value_3
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_4,))
                _stmt_stack[-1].append(value_5)
                state._heap.poll()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_6)
                local_t2p_l14848_8cbcb0fc41_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_9 = local_t2p_l14848_8cbcb0fc41_7
                        value_10 = len(value_9.encode('utf-16-le')) // 2
                        value_11 = int(value_10) & ((1 << 64) - 1)
                        value_12 = float(value_11)
                        value_13 = local_t2p_l14847_0e57a44fb8_1.get()
                        value_14 = value_12 < value_13
                        value_15 = value_14
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_15:
                        break
                    try:
                        try:
                            value_16 = local_t2p_l14848_8cbcb0fc41_7
                            value_17 = "0" + value_16
                            local_t2p_l14848_8cbcb0fc41_7 = value_17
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
            try:
                value_18 = local_t2p_l14848_8cbcb0fc41_7
                return value_18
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

_linked_fn_t2p_rt_date_ts_iso_4646____154834105b = False
def fn_t2p_rt_date_ts_iso_4646____154834105b(state, local_t2p_l14849_83dbd47fb8_0, local_t2p_l14850_407b43d680_1):
    "Generated function: fn_t2p_rt_date_ts_iso_4646____154834105b"
    global _linked_fn_t2p_rt_date_ts_iso_4646____154834105b, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_iso_4646____154834105b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_iso_4646____154834105b = True
    with state._heap.frame(state, (local_t2p_l14849_83dbd47fb8_0, local_t2p_l14850_407b43d680_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14849_83dbd47fb8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("toISOString")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                local_t2p_l14851_ba8c135409_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l14851_ba8c135409_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_13)
                value_15 = not (value_14)
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("Invalid time value")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        _roots.operands[0].append(value_21)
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
                value_22 = local_t2p_l14851_ba8c135409_10
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5(state, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l14852_4076172fe5_24 = value_24
                _roots.scopes[-1].append(local_t2p_l14852_4076172fe5_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l14852_4076172fe5_24
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                value_29 = value_28 < 0.0
                if value_29:
                    value_31 = local_t2p_l14852_4076172fe5_24
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                    value_34 = -(value_33)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = _Cell(6.0)
                    _stmt_stack[-1].append(value_36)
                    value_37 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_35, value_36)
                    value_38 = "-" + value_37
                    value_30 = value_38
                else:
                    value_39 = local_t2p_l14852_4076172fe5_24
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _stmt_stack[-1].append(value_40)
                    value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                    value_42 = value_41 > 9999.0
                    if value_42:
                        value_44 = local_t2p_l14852_4076172fe5_24
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(6.0)
                        _stmt_stack[-1].append(value_48)
                        value_49 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_47, value_48)
                        value_50 = "+" + value_49
                        value_43 = value_50
                    else:
                        value_51 = local_t2p_l14852_4076172fe5_24
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(4.0)
                        _stmt_stack[-1].append(value_55)
                        value_56 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_54, value_55)
                        value_43 = value_56
                    value_30 = value_43
                local_t2p_l14853_fcca4400b9_56 = value_30
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l14853_fcca4400b9_56
                value_59 = value_58 + "-"
                value_60 = local_t2p_l14852_4076172fe5_24
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                value_63 = value_62 + 1.0
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(2.0)
                _stmt_stack[-1].append(value_65)
                value_66 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_64, value_65)
                value_67 = value_59 + value_66
                value_68 = value_67 + "-"
                value_69 = local_t2p_l14852_4076172fe5_24
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = (value_70._fields[2].get() if value_70._addressed & (1 << 2) else value_70._fields[2])
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(2.0)
                _stmt_stack[-1].append(value_73)
                value_74 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_72, value_73)
                value_75 = value_68 + value_74
                value_76 = value_75 + "T"
                value_77 = local_t2p_l14852_4076172fe5_24
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = (value_78._fields[4].get() if value_78._addressed & (1 << 4) else value_78._fields[4])
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(2.0)
                _stmt_stack[-1].append(value_81)
                value_82 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_80, value_81)
                value_83 = value_76 + value_82
                value_84 = value_83 + ":"
                value_85 = local_t2p_l14852_4076172fe5_24
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                _stmt_stack[-1].append(value_86)
                value_87 = (value_86._fields[5].get() if value_86._addressed & (1 << 5) else value_86._fields[5])
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(2.0)
                _stmt_stack[-1].append(value_89)
                value_90 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_88, value_89)
                value_91 = value_84 + value_90
                value_92 = value_91 + ":"
                value_93 = local_t2p_l14852_4076172fe5_24
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93.get()
                _stmt_stack[-1].append(value_94)
                value_95 = (value_94._fields[6].get() if value_94._addressed & (1 << 6) else value_94._fields[6])
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(2.0)
                _stmt_stack[-1].append(value_97)
                value_98 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_96, value_97)
                value_99 = value_92 + value_98
                value_100 = value_99 + "."
                value_101 = local_t2p_l14852_4076172fe5_24
                if value_101 is None:
                    raise PortableFault(1, None)
                value_102 = value_101.get()
                _stmt_stack[-1].append(value_102)
                value_103 = (value_102._fields[7].get() if value_102._addressed & (1 << 7) else value_102._fields[7])
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(3.0)
                _stmt_stack[-1].append(value_105)
                value_106 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_104, value_105)
                value_107 = value_100 + value_106
                value_108 = value_107 + "Z"
                value_109 = value_108
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
                _stmt_stack[-1].append(value_110)
                state._heap.poll()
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

_linked_fn_t2p_rt_date_ts_utc_5381____f7124880e6 = False
def fn_t2p_rt_date_ts_utc_5381____f7124880e6(state, local_t2p_l14854_94d520868b_0, local_t2p_l14855_0ec9ae0417_1):
    "Generated function: fn_t2p_rt_date_ts_utc_5381____f7124880e6"
    global _linked_fn_t2p_rt_date_ts_utc_5381____f7124880e6, unit_d79bc5f7d0bd, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_utc_5381____f7124880e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_utc_5381____f7124880e6 = True
    with state._heap.frame(state, (local_t2p_l14854_94d520868b_0, local_t2p_l14855_0ec9ae0417_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14854_94d520868b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("toUTCString")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                local_t2p_l14856_c7a483985e_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l14856_c7a483985e_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_13)
                value_15 = not (value_14)
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = "Invalid Date"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        state._heap.poll()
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
                value_18 = local_t2p_l14856_c7a483985e_10
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5(state, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l14857_66eea0c4b5_20 = value_20
                _roots.scopes[-1].append(local_t2p_l14857_66eea0c4b5_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l14857_66eea0c4b5_20
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                value_25 = value_24 < 0.0
                if value_25:
                    value_27 = local_t2p_l14857_66eea0c4b5_20
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                    value_30 = -(value_29)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell(4.0)
                    _stmt_stack[-1].append(value_32)
                    value_33 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_31, value_32)
                    value_34 = "-" + value_33
                    value_26 = value_34
                else:
                    value_35 = local_t2p_l14857_66eea0c4b5_20
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    _stmt_stack[-1].append(value_36)
                    value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(4.0)
                    _stmt_stack[-1].append(value_39)
                    value_40 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_38, value_39)
                    value_26 = value_40
                local_t2p_l14858_7c7f6fdf6e_40 = value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = state.global_t2p_rt_date_ts_weekdays_5208____91c2a1f733.get()
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l14857_66eea0c4b5_20
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = (value_45._fields[3].get() if value_45._addressed & (1 << 3) else value_45._fields[3])
                value_47 = value_46
                if math.isnan(value_47):
                    value_47 = 0
                elif math.isinf(value_47):
                    value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                else:
                    value_47 = int(value_47)
                value_48 = int(value_47) & ((1 << 64) - 1)
                if value_48 < 0 or value_48 >= len(value_43.cells):
                    raise PortableFault(1, None)
                value_49 = value_43.cells[value_48].get()
                value_50 = value_49 + ", "
                value_51 = local_t2p_l14857_66eea0c4b5_20
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _stmt_stack[-1].append(value_52)
                value_53 = (value_52._fields[2].get() if value_52._addressed & (1 << 2) else value_52._fields[2])
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(2.0)
                _stmt_stack[-1].append(value_55)
                value_56 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_54, value_55)
                value_57 = value_50 + value_56
                value_58 = value_57 + " "
                value_59 = state.global_t2p_rt_date_ts_months_5279____d7548975c8.get()
                _stmt_stack[-1].append(value_59)
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59.get()
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l14857_66eea0c4b5_20
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                _stmt_stack[-1].append(value_62)
                value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                value_64 = value_63
                if math.isnan(value_64):
                    value_64 = 0
                elif math.isinf(value_64):
                    value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                else:
                    value_64 = int(value_64)
                value_65 = int(value_64) & ((1 << 64) - 1)
                if value_65 < 0 or value_65 >= len(value_60.cells):
                    raise PortableFault(1, None)
                value_66 = value_60.cells[value_65].get()
                value_67 = value_58 + value_66
                value_68 = value_67 + " "
                value_69 = local_t2p_l14858_7c7f6fdf6e_40
                value_70 = value_68 + value_69
                value_71 = value_70 + " "
                value_72 = local_t2p_l14857_66eea0c4b5_20
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                _stmt_stack[-1].append(value_73)
                value_74 = (value_73._fields[4].get() if value_73._addressed & (1 << 4) else value_73._fields[4])
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(2.0)
                _stmt_stack[-1].append(value_76)
                value_77 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_75, value_76)
                value_78 = value_71 + value_77
                value_79 = value_78 + ":"
                value_80 = local_t2p_l14857_66eea0c4b5_20
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _stmt_stack[-1].append(value_81)
                value_82 = (value_81._fields[5].get() if value_81._addressed & (1 << 5) else value_81._fields[5])
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(2.0)
                _stmt_stack[-1].append(value_84)
                value_85 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_83, value_84)
                value_86 = value_79 + value_85
                value_87 = value_86 + ":"
                value_88 = local_t2p_l14857_66eea0c4b5_20
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88.get()
                _stmt_stack[-1].append(value_89)
                value_90 = (value_89._fields[6].get() if value_89._addressed & (1 << 6) else value_89._fields[6])
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(2.0)
                _stmt_stack[-1].append(value_92)
                value_93 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_91, value_92)
                value_94 = value_87 + value_93
                value_95 = value_94 + " GMT"
                value_96 = value_95
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                _stmt_stack[-1].append(value_97)
                state._heap.poll()
                _roots.operands[0].append(value_97)
                return value_97
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88 = False
def fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88(state, local_t2p_l14859_8629a292a8_0, local_t2p_l14860_7ca47c6f88_1):
    "Generated function: fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88"
    global _linked_fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88, unit_0a6bd290a948, unit_192377749bcf, unit_51fda80c043a, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88:
        from pcc_js.runtime.units.runtime_source import intl_date_time_format_67e5d5357d as unit_0a6bd290a948
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88 = True
    with state._heap.frame(state, (local_t2p_l14859_8629a292a8_0, local_t2p_l14860_7ca47c6f88_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14859_8629a292a8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("toLocaleDateString")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                local_t2p_l14861_ff96a0a624_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l14860_7ca47c6f88_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l14862_1fc1a5a58a_15 = value_15
                _roots.scopes[-1].append(local_t2p_l14862_1fc1a5a58a_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l14861_ff96a0a624_10
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_18)
                value_20 = not (value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = "Invalid Date"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        state._heap.poll()
                        _roots.operands[0].append(value_22)
                        return value_22
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l14862_1fc1a5a58a_15
                value_24 = _storage._read_tag_722c8d56560652(value_23, _roots.operands[-1])
                value_25 = value_24 != 4
                value_26 = value_25
                if not value_25:
                    value_27 = local_t2p_l14862_1fc1a5a58a_15
                    if value_27.tag != 4:
                        raise PortableFault(1, None)
                    value_28 = value_27._read(0)
                    value_29 = value_28 != "en-US-u-ca-indian"
                    value_26 = value_29
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("t2p: Date.prototype.toLocaleDateString in this locale is not translated yet")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        _roots.operands[0].append(value_31)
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
                value_32 = local_t2p_l14860_7ca47c6f88_1.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(1.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_82fa450d75(state, value_36)
                value_38 = value_37 != "UTC"
                if value_38:
                    _stmt_stack.append([])
                    try:
                        value_39 = _Cell("t2p: Date.prototype.toLocaleDateString outside UTC is not translated yet")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_39)
                        _stmt_stack[-1].append(value_40)
                        _roots.operands[0].append(value_40)
                        return value_40
                    except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l14861_ff96a0a624_10
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5(state, value_42)
                _stmt_stack[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                local_t2p_l14863_289b8cce42_45 = value_45
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l14861_ff96a0a624_10
                if 86400000.0 == 0.0:
                    value_48 = float('nan') if value_47 == 0.0 or math.isnan(value_47) else math.copysign(float('inf'), value_47 * math.copysign(1.0, 86400000.0))
                else:
                    value_48 = value_47 / 86400000.0
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_49)
                value_51 = local_t2p_l14863_289b8cce42_45
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb(state, value_52)
                value_54 = value_50 - value_53
                value_55 = value_54 - 80.0
                local_t2p_l14864_e225ac943b_55 = value_55
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l14864_e225ac943b_55
                value_58 = value_57 < 0.0
                if value_58:
                    try:
                        value_59 = local_t2p_l14863_289b8cce42_45
                        value_60 = value_59 - 1.0
                        local_t2p_l14863_289b8cce42_45 = value_60
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l14864_e225ac943b_55
                        value_62 = local_t2p_l14863_289b8cce42_45
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateLeap_864____c6ed6e7346(state, value_63)
                        if value_64:
                            value_65 = 366.0
                        else:
                            value_65 = 365.0
                        value_66 = value_61 + value_65
                        local_t2p_l14864_e225ac943b_55 = value_66
                    except (_Return, _Thrown) as _stmt_error:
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
                value_67 = local_t2p_l14863_289b8cce42_45
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateLeap_864____c6ed6e7346(state, value_68)
                if value_69:
                    value_70 = 31.0
                else:
                    value_70 = 30.0
                local_t2p_l14865_1e85f27296_70 = value_70
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l14866_bbaaf23009_71 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = local_t2p_l14864_e225ac943b_55
                value_74 = local_t2p_l14865_1e85f27296_70
                value_75 = value_73 >= value_74
                if value_75:
                    try:
                        value_76 = local_t2p_l14864_e225ac943b_55
                        value_77 = local_t2p_l14865_1e85f27296_70
                        value_78 = value_76 - value_77
                        local_t2p_l14864_e225ac943b_55 = value_78
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_79 = local_t2p_l14864_e225ac943b_55
                        value_80 = value_79 < 155.0
                        if value_80:
                            value_82 = local_t2p_l14864_e225ac943b_55
                            if 31.0 == 0.0:
                                value_83 = float('nan') if value_82 == 0.0 or math.isnan(value_82) else math.copysign(float('inf'), value_82 * math.copysign(1.0, 31.0))
                            else:
                                value_83 = value_82 / 31.0
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_84)
                            value_86 = 2.0 + value_85
                            value_81 = value_86
                        else:
                            value_87 = local_t2p_l14864_e225ac943b_55
                            value_88 = value_87 - 155.0
                            if 30.0 == 0.0:
                                value_89 = float('nan') if value_88 == 0.0 or math.isnan(value_88) else math.copysign(float('inf'), value_88 * math.copysign(1.0, 30.0))
                            else:
                                value_89 = value_88 / 30.0
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_90)
                            value_92 = 7.0 + value_91
                            value_81 = value_92
                        local_t2p_l14866_bbaaf23009_71 = value_81
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l14864_e225ac943b_55
                        value_94 = value_93 < 155.0
                        if value_94:
                            value_96 = local_t2p_l14864_e225ac943b_55
                            if 31.0 == 0.0:
                                value_97 = float('nan')
                            else:
                                try:
                                    value_97 = math.fmod(value_96, 31.0)
                                except ValueError:
                                    value_97 = float('nan')
                            value_95 = value_97
                        else:
                            value_98 = local_t2p_l14864_e225ac943b_55
                            value_99 = value_98 - 155.0
                            if 30.0 == 0.0:
                                value_100 = float('nan')
                            else:
                                try:
                                    value_100 = math.fmod(value_99, 30.0)
                                except ValueError:
                                    value_100 = float('nan')
                            value_95 = value_100
                        local_t2p_l14864_e225ac943b_55 = value_95
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_101 = local_t2p_l14866_bbaaf23009_71
                        local_t2p_l14867_5562b4142a_101 = value_101
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_103 = local_t2p_l14867_5562b4142a_101
                    value_104 = value_103 == 0.0
                    if value_104:
                        value_105 = "0"
                    else:
                        value_106 = local_t2p_l14867_5562b4142a_101
                        value_107 = _roots.keep(_t2p_float_text(value_106, 64, "Decimal"))
                        value_105 = value_107
                    value_108 = _roots.keep(value_105)
                value_109 = value_108 + "/"
                with _roots.heap.scope_context:
                    try:
                        value_110 = local_t2p_l14864_e225ac943b_55
                        value_111 = value_110 + 1.0
                        local_t2p_l14868_d42539a048_111 = value_111
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_113 = local_t2p_l14868_d42539a048_111
                    value_114 = value_113 == 0.0
                    if value_114:
                        value_115 = "0"
                    else:
                        value_116 = local_t2p_l14868_d42539a048_111
                        value_117 = _roots.keep(_t2p_float_text(value_116, 64, "Decimal"))
                        value_115 = value_117
                    value_118 = _roots.keep(value_115)
                value_119 = value_109 + value_118
                value_120 = value_119 + "/"
                with _roots.heap.scope_context:
                    try:
                        value_121 = local_t2p_l14863_289b8cce42_45
                        value_122 = value_121 - 78.0
                        local_t2p_l14869_ee6f849e88_122 = value_122
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_124 = local_t2p_l14869_ee6f849e88_122
                    value_125 = value_124 == 0.0
                    if value_125:
                        value_126 = "0"
                    else:
                        value_127 = local_t2p_l14869_ee6f849e88_122
                        value_128 = _roots.keep(_t2p_float_text(value_127, 64, "Decimal"))
                        value_126 = value_128
                    value_129 = _roots.keep(value_126)
                value_130 = value_120 + value_129
                value_131 = value_130 + " Śaka"
                value_132 = value_131
                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                _stmt_stack[-1].append(value_133)
                state._heap.poll()
                _roots.operands[0].append(value_133)
                return value_133
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_date_ts_toJSON_7128____251db4eb76 = False
def fn_t2p_rt_date_ts_toJSON_7128____251db4eb76(state, local_t2p_l14870_12db03c44e_0, local_t2p_l14871_c1005b70e1_1):
    "Generated function: fn_t2p_rt_date_ts_toJSON_7128____251db4eb76"
    global _linked_fn_t2p_rt_date_ts_toJSON_7128____251db4eb76, unit_4d89f1d7a209, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e9780ac52faa, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_date_ts_toJSON_7128____251db4eb76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_date_ts_toJSON_7128____251db4eb76 = True
    with state._heap.frame(state, (local_t2p_l14870_12db03c44e_0, local_t2p_l14871_c1005b70e1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14870_12db03c44e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 1
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l14870_12db03c44e_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                    value_9 = value_8 == 0
                    value_6 = value_9
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("Cannot convert undefined or null to object")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_10)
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
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                state._heap.poll()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = local_t2p_l14870_12db03c44e_0.get()
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        value_18 = _Cell(value_17)
                        value_19 = _Vector([value_18], 1)
                        local_t2p_l14872_bdfc9c3150_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l14872_bdfc9c3150_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_13, value_15, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l14873_8573306e86_24 = value_24
                _roots.scopes[-1].append(local_t2p_l14873_8573306e86_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l14873_8573306e86_24
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("number")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l14874_a337f85bda_30 = value_30
                _roots.scopes[-1].append(local_t2p_l14874_a337f85bda_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l14874_a337f85bda_30
                value_33 = _storage._read_tag_722c8d56560652(value_32, _roots.operands[-1])
                value_34 = value_33 == 3
                value_35 = value_34
                if value_34:
                    value_36 = local_t2p_l14874_a337f85bda_30
                    if value_36.tag != 3:
                        raise PortableFault(1, None)
                    value_37 = value_36._read(0)
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_38)
                    value_40 = not (value_39)
                    value_35 = value_40
                if value_35:
                    try:
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _roots.operands[0].append(value_41)
                        return value_41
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
                value_42 = local_t2p_l14873_8573306e86_24
                value_43 = _storage._copy_722c8d56560652(value_42, False)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("toISOString")
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l14875_f172a36d7e_46 = value_46
                _roots.scopes[-1].append(local_t2p_l14875_f172a36d7e_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l14875_f172a36d7e_46
                value_49 = _storage._copy_722c8d56560652(value_48, False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_50)
                value_52 = not (value_51)
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_53 = _Cell("toISOString is not a function")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_53)
                        _stmt_stack[-1].append(value_54)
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
                value_55 = local_t2p_l14875_f172a36d7e_46
                value_56 = _storage._copy_722c8d56560652(value_55, False)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l14873_8573306e86_24
                value_59 = _storage._copy_722c8d56560652(value_58, False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                with _roots.heap.scope_context:
                    try:
                        value_61 = _Vector([], 0)
                        local_t2p_l14876_66f6de88ac_61 = _roots.bind(_Cell(value_61))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = _roots.keep(local_t2p_l14876_66f6de88ac_61)
                    value_64 = value_63
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_57, value_60, value_65)
                _stmt_stack[-1].append(value_66)
                _roots.operands[0].append(value_66)
                return value_66
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a = False
def fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a(state, local_t2p_l14877_ebfcbbf35f_0, local_t2p_l14878_5caa05dc32_1):
    "Generated function: fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a"
    global _linked_fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a = True
    with state._heap.frame(state, (local_t2p_l14877_ebfcbbf35f_0, local_t2p_l14878_5caa05dc32_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14877_ebfcbbf35f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l14877_ebfcbbf35f_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd(state, value_8)
                        value_10 = "Method Date.prototype [ @@toPrimitive ] called on incompatible receiver " + value_9
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        _roots.operands[0].append(value_12)
                        return value_12
                    except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l14878_5caa05dc32_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l14879_4cfe819a6a_16 = value_16
                _roots.scopes[-1].append(local_t2p_l14879_4cfe819a6a_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l14879_4cfe819a6a_16
                value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                value_20 = value_19 == 4
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l14879_4cfe819a6a_16
                        if value_21.tag != 4:
                            raise PortableFault(1, None)
                        value_22 = value_21._read(0)
                        value_23 = value_22 == "number"
                        if value_23:
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l14877_ebfcbbf35f_0.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = _storage._copy_722c8d56560652(value_24, False)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(False)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_125_c0f3bca4ee(state, value_26, value_27)
                                _stmt_stack[-1].append(value_28)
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
                        value_29 = local_t2p_l14879_4cfe819a6a_16
                        if value_29.tag != 4:
                            raise PortableFault(1, None)
                        value_30 = value_29._read(0)
                        value_31 = value_30 == "string"
                        value_32 = value_31
                        if not value_31:
                            value_33 = local_t2p_l14879_4cfe819a6a_16
                            if value_33.tag != 4:
                                raise PortableFault(1, None)
                            value_34 = value_33._read(0)
                            value_35 = value_34 == "default"
                            value_32 = value_35
                        if value_32:
                            _stmt_stack.append([])
                            try:
                                value_36 = local_t2p_l14877_ebfcbbf35f_0.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = _storage._copy_722c8d56560652(value_36, False)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(True)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_125_c0f3bca4ee(state, value_38, value_39)
                                _stmt_stack[-1].append(value_40)
                                _roots.operands[0].append(value_40)
                                return value_40
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_41 = local_t2p_l14879_4cfe819a6a_16
                        if value_41.tag != 4:
                            raise PortableFault(1, None)
                        value_42 = value_41._read(0)
                        value_43 = "Invalid hint: " + value_42
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_44)
                        _stmt_stack[-1].append(value_45)
                        _roots.operands[0].append(value_45)
                        return value_45
                    except (_Return, _Thrown) as _stmt_error:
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
                value_46 = _Cell("t2p: Date toPrimitive non-string hint diagnostics need native inspection")
                _stmt_stack[-1].append(value_46)
                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_46)
                _stmt_stack[-1].append(value_47)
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

def fn_t2p_rt_date_ts_number_8369____d496368153(state, local_t2p_l14880_d8ccc01fe2_0, local_t2p_l14881_1fd89966ec_1, local_t2p_l14882_e6b9d1369f_2) -> float:
    "Generated function: fn_t2p_rt_date_ts_number_8369____d496368153"
    with state._heap.frame(state, (local_t2p_l14880_d8ccc01fe2_0, local_t2p_l14881_1fd89966ec_1, local_t2p_l14882_e6b9d1369f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14881_1fd89966ec_1.get()
                value_5 = local_t2p_l14882_e6b9d1369f_2.get()
                value_6 = value_4 + value_5
                value_7 = local_t2p_l14880_d8ccc01fe2_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = len(value_8.cells)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_6 > value_11
                if value_12:
                    try:
                        value_13 = -(1.0)
                        return value_13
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
                local_t2p_l14883_2e11a1f434_13 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_15 = local_t2p_l14881_1fd89966ec_1.get()
                    local_t2p_l14884_fe55c5e126_15 = value_15
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l14884_fe55c5e126_15
                            value_18 = local_t2p_l14881_1fd89966ec_1.get()
                            value_19 = local_t2p_l14882_e6b9d1369f_2.get()
                            value_20 = value_18 + value_19
                            value_21 = value_17 < value_20
                            value_22 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l14880_d8ccc01fe2_0.get()
                                _stmt_stack[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l14884_fe55c5e126_15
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
                                value_28 = value_24.cells[value_27].get()
                                value_29 = value_28 < 48.0
                                value_30 = value_29
                                if not value_29:
                                    value_31 = local_t2p_l14880_d8ccc01fe2_0.get()
                                    _stmt_stack[-1].append(value_31)
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l14884_fe55c5e126_15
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
                                    value_37 = value_36 > 57.0
                                    value_30 = value_37
                                if value_30:
                                    try:
                                        value_38 = -(1.0)
                                        return value_38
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
                                value_39 = local_t2p_l14883_2e11a1f434_13
                                value_40 = value_39 * 10.0
                                value_41 = local_t2p_l14880_d8ccc01fe2_0.get()
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                value_43 = local_t2p_l14884_fe55c5e126_15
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
                                value_46 = value_42.cells[value_45].get()
                                value_47 = value_40 + value_46
                                value_48 = value_47 - 48.0
                                local_t2p_l14883_2e11a1f434_13 = value_48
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
                                value_49 = local_t2p_l14884_fe55c5e126_15
                                value_50 = value_49 + 1.0
                                local_t2p_l14884_fe55c5e126_15 = value_50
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
                value_51 = local_t2p_l14883_2e11a1f434_13
                return value_51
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

_linked_fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183 = False
def fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state) -> float:
    "Generated function: fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183"
    global _linked_fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: Date parsing outside the ECMAScript date-time format needs V8's legacy parser")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_1)
                _stmt_stack[-1].append(value_2)
            except (_Return, _Thrown) as _stmt_error:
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
                if 0.0 == 0.0:
                    value_3 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                else:
                    value_3 = 0.0 / 0.0
                return value_3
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

_linked_fn_t2p_rt_date_ts_parse_9105____047421f359 = False
def fn_t2p_rt_date_ts_parse_9105____047421f359(state, local_t2p_l14885_d08678c90e_0) -> float:
    "Generated function: fn_t2p_rt_date_ts_parse_9105____047421f359"
    global _linked_fn_t2p_rt_date_ts_parse_9105____047421f359, unit_978244ecfe9e, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_parse_9105____047421f359:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_parse_9105____047421f359 = True
    with state._heap.frame(state, (local_t2p_l14885_d08678c90e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l14885_d08678c90e_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l14886_1716bfce97_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l14886_1716bfce97_5)
                    value_8 = value_7
                local_t2p_l14887_dbc58be9ac_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l14887_dbc58be9ac_8.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                local_t2p_l14888_f13884b421_14 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l14888_f13884b421_14
                value_17 = value_16 == 0.0
                if value_17:
                    try:
                        if 0.0 == 0.0:
                            value_18 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_18 = 0.0 / 0.0
                        return value_18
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
                local_t2p_l14889_89bc04fbc8_18 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14890_87ca1b1075_19 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14891_b049d85b7f_20 = 4.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l14887_dbc58be9ac_8.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = 0.0
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                if value_25 < 0 or value_25 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_26 = value_23.cells[value_25].get()
                value_27 = value_26 == 43.0
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l14887_dbc58be9ac_8.get()
                    _stmt_stack[-1].append(value_29)
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = 0.0
                    if math.isnan(value_31):
                        value_31 = 0
                    elif math.isinf(value_31):
                        value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                    else:
                        value_31 = int(value_31)
                    value_32 = int(value_31) & ((1 << 64) - 1)
                    if value_32 < 0 or value_32 >= len(value_30.cells):
                        raise PortableFault(1, None)
                    value_33 = value_30.cells[value_32].get()
                    value_34 = value_33 == 45.0
                    value_28 = value_34
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l14887_dbc58be9ac_8.get()
                        _stmt_stack[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = 0.0
                        if math.isnan(value_37):
                            value_37 = 0
                        elif math.isinf(value_37):
                            value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                        else:
                            value_37 = int(value_37)
                        value_38 = int(value_37) & ((1 << 64) - 1)
                        if value_38 < 0 or value_38 >= len(value_36.cells):
                            raise PortableFault(1, None)
                        value_39 = value_36.cells[value_38].get()
                        value_40 = value_39 == 45.0
                        if value_40:
                            value_42 = -(1.0)
                            value_41 = value_42
                        else:
                            value_41 = 1.0
                        local_t2p_l14890_87ca1b1075_19 = value_41
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l14889_89bc04fbc8_18 = 1.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l14891_b049d85b7f_20 = 6.0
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
                value_43 = local_t2p_l14887_dbc58be9ac_8.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l14889_89bc04fbc8_18
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l14891_b049d85b7f_20
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_44, value_46, value_48)
                local_t2p_l14892_fd36f38d39_49 = value_49
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l14892_fd36f38d39_49
                value_52 = value_51 < 0.0
                value_53 = value_52
                if not value_52:
                    value_54 = local_t2p_l14890_87ca1b1075_19
                    value_55 = value_54 < 0.0
                    value_56 = value_55
                    if value_55:
                        value_57 = local_t2p_l14892_fd36f38d39_49
                        value_58 = value_57 == 0.0
                        value_56 = value_58
                    value_53 = value_56
                if value_53:
                    _stmt_stack.append([])
                    try:
                        value_59 = fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state)
                        return value_59
                    except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l14889_89bc04fbc8_18
                value_61 = local_t2p_l14891_b049d85b7f_20
                value_62 = value_60 + value_61
                local_t2p_l14889_89bc04fbc8_18 = value_62
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_63 = _Cell(1.0)
                        value_64 = _Cell(1.0)
                        value_65 = _Vector([value_63, value_64], 2)
                        local_t2p_l14893_3b21077ca8_65 = _roots.bind(_Cell(value_65))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_67 = _roots.keep(local_t2p_l14893_3b21077ca8_65)
                    value_68 = value_67
                local_t2p_l14894_c52344d5f4_68 = value_68
                _roots.scopes[-1].append(local_t2p_l14894_c52344d5f4_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l14895_7a48db730a_69 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_71 = local_t2p_l14895_7a48db730a_69
                            value_72 = value_71 < 2.0
                            value_73 = value_72
                            if value_72:
                                value_74 = local_t2p_l14889_89bc04fbc8_18
                                value_75 = local_t2p_l14888_f13884b421_14
                                value_76 = value_74 < value_75
                                value_73 = value_76
                            value_77 = value_73
                            if value_73:
                                value_78 = local_t2p_l14887_dbc58be9ac_8.get()
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78.get()
                                value_80 = local_t2p_l14889_89bc04fbc8_18
                                value_81 = value_80
                                if math.isnan(value_81):
                                    value_81 = 0
                                elif math.isinf(value_81):
                                    value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                                else:
                                    value_81 = int(value_81)
                                value_82 = int(value_81) & ((1 << 64) - 1)
                                if value_82 < 0 or value_82 >= len(value_79.cells):
                                    raise PortableFault(1, None)
                                value_83 = value_79.cells[value_82].get()
                                value_84 = value_83 == 45.0
                                value_77 = value_84
                            value_85 = value_77
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_85:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_86 = None
                                try:
                                    value_88 = local_t2p_l14894_c52344d5f4_68
                                    if value_88 is None:
                                        raise PortableFault(1, None)
                                    value_89 = value_88.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_87 = value_89
                                except PortableFault as value_90:
                                    value_86 = value_90
                                    value_87 = None
                                value_91 = local_t2p_l14895_7a48db730a_69
                                value_92 = value_91
                                if math.isnan(value_92):
                                    value_92 = 0
                                elif math.isinf(value_92):
                                    value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                else:
                                    value_92 = int(value_92)
                                value_93 = int(value_92) & ((1 << 64) - 1)
                                value_94 = local_t2p_l14887_dbc58be9ac_8.get()
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = local_t2p_l14889_89bc04fbc8_18
                                value_97 = value_96 + 1.0
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell(2.0)
                                _stmt_stack[-1].append(value_99)
                                value_100 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_95, value_98, value_99)
                                if value_86 is not None:
                                    raise value_86
                                if value_93 < 0 or value_93 >= len(value_87.cells):
                                    raise PortableFault(1, None)
                                value_87.cells[value_93].value = value_100
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_101 = local_t2p_l14894_c52344d5f4_68
                                if value_101 is None:
                                    raise PortableFault(1, None)
                                value_102 = value_101.get()
                                _stmt_stack[-1].append(value_102)
                                value_103 = local_t2p_l14895_7a48db730a_69
                                value_104 = value_103
                                if math.isnan(value_104):
                                    value_104 = 0
                                elif math.isinf(value_104):
                                    value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                                else:
                                    value_104 = int(value_104)
                                value_105 = int(value_104) & ((1 << 64) - 1)
                                if value_105 < 0 or value_105 >= len(value_102.cells):
                                    raise PortableFault(1, None)
                                value_106 = value_102.cells[value_105].get()
                                value_107 = value_106 < 0.0
                                if value_107:
                                    with _roots.heap.statement_context:
                                        value_108 = fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state)
                                        return value_108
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
                                value_109 = local_t2p_l14889_89bc04fbc8_18
                                value_110 = value_109 + 3.0
                                local_t2p_l14889_89bc04fbc8_18 = value_110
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
                                value_111 = local_t2p_l14895_7a48db730a_69
                                value_112 = value_111 + 1.0
                                local_t2p_l14895_7a48db730a_69 = value_112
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
                local_t2p_l14896_e46672a55c_112 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14897_5e7c1762a1_113 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_115 = local_t2p_l14894_c52344d5f4_68
                if value_115 is None:
                    raise PortableFault(1, None)
                value_116 = value_115.get()
                value_117 = 0.0
                if math.isnan(value_117):
                    value_117 = 0
                elif math.isinf(value_117):
                    value_117 = ((1 << 64) - 1) if value_117 > 0 else 0
                else:
                    value_117 = int(value_117)
                value_118 = int(value_117) & ((1 << 64) - 1)
                if value_118 < 0 or value_118 >= len(value_116.cells):
                    raise PortableFault(1, None)
                value_119 = value_116.cells[value_118].get()
                value_120 = value_119 >= 1.0
                value_121 = value_120
                if value_120:
                    value_122 = local_t2p_l14894_c52344d5f4_68
                    if value_122 is None:
                        raise PortableFault(1, None)
                    value_123 = value_122.get()
                    value_124 = 0.0
                    if math.isnan(value_124):
                        value_124 = 0
                    elif math.isinf(value_124):
                        value_124 = ((1 << 64) - 1) if value_124 > 0 else 0
                    else:
                        value_124 = int(value_124)
                    value_125 = int(value_124) & ((1 << 64) - 1)
                    if value_125 < 0 or value_125 >= len(value_123.cells):
                        raise PortableFault(1, None)
                    value_126 = value_123.cells[value_125].get()
                    value_127 = value_126 <= 12.0
                    value_121 = value_127
                value_128 = value_121
                if value_121:
                    value_129 = local_t2p_l14894_c52344d5f4_68
                    if value_129 is None:
                        raise PortableFault(1, None)
                    value_130 = value_129.get()
                    value_131 = 1.0
                    if math.isnan(value_131):
                        value_131 = 0
                    elif math.isinf(value_131):
                        value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                    else:
                        value_131 = int(value_131)
                    value_132 = int(value_131) & ((1 << 64) - 1)
                    if value_132 < 0 or value_132 >= len(value_130.cells):
                        raise PortableFault(1, None)
                    value_133 = value_130.cells[value_132].get()
                    value_134 = value_133 >= 1.0
                    value_128 = value_134
                value_135 = value_128
                if value_128:
                    value_136 = local_t2p_l14894_c52344d5f4_68
                    if value_136 is None:
                        raise PortableFault(1, None)
                    value_137 = value_136.get()
                    value_138 = 1.0
                    if math.isnan(value_138):
                        value_138 = 0
                    elif math.isinf(value_138):
                        value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                    else:
                        value_138 = int(value_138)
                    value_139 = int(value_138) & ((1 << 64) - 1)
                    if value_139 < 0 or value_139 >= len(value_137.cells):
                        raise PortableFault(1, None)
                    value_140 = value_137.cells[value_139].get()
                    value_141 = value_140 <= 31.0
                    value_135 = value_141
                local_t2p_l14898_09b0710cb7_141 = value_135
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_143 = local_t2p_l14889_89bc04fbc8_18
                value_144 = local_t2p_l14888_f13884b421_14
                value_145 = value_143 < value_144
                if value_145:
                    _stmt_stack.append([])
                    try:
                        value_146 = local_t2p_l14887_dbc58be9ac_8.get()
                        _stmt_stack[-1].append(value_146)
                        if value_146 is None:
                            raise PortableFault(1, None)
                        value_147 = value_146.get()
                        _stmt_stack[-1].append(value_147)
                        value_148 = local_t2p_l14889_89bc04fbc8_18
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
                        value_152 = value_151 != 84.0
                        if value_152:
                            _stmt_stack.append([])
                            try:
                                value_153 = fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state)
                                return value_153
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_154 = local_t2p_l14887_dbc58be9ac_8.get()
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = local_t2p_l14889_89bc04fbc8_18
                        value_157 = value_156 + 1.0
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(2.0)
                        _stmt_stack[-1].append(value_159)
                        value_160 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_155, value_158, value_159)
                        local_t2p_l14899_56fd17a5a1_160 = value_160
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_162 = local_t2p_l14887_dbc58be9ac_8.get()
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = local_t2p_l14889_89bc04fbc8_18
                        value_165 = value_164 + 4.0
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(2.0)
                        _stmt_stack[-1].append(value_167)
                        value_168 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_163, value_166, value_167)
                        local_t2p_l14900_36e2e8a704_168 = value_168
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_170 = local_t2p_l14899_56fd17a5a1_160
                        value_171 = value_170 < 0.0
                        value_172 = value_171
                        if not value_171:
                            value_173 = local_t2p_l14900_36e2e8a704_168
                            value_174 = value_173 < 0.0
                            value_172 = value_174
                        value_175 = value_172
                        if not value_172:
                            value_176 = local_t2p_l14887_dbc58be9ac_8.get()
                            _stmt_stack[-1].append(value_176)
                            if value_176 is None:
                                raise PortableFault(1, None)
                            value_177 = value_176.get()
                            _stmt_stack[-1].append(value_177)
                            value_178 = local_t2p_l14889_89bc04fbc8_18
                            value_179 = value_178 + 3.0
                            value_180 = value_179
                            if math.isnan(value_180):
                                value_180 = 0
                            elif math.isinf(value_180):
                                value_180 = ((1 << 64) - 1) if value_180 > 0 else 0
                            else:
                                value_180 = int(value_180)
                            value_181 = int(value_180) & ((1 << 64) - 1)
                            if value_181 < 0 or value_181 >= len(value_177.cells):
                                raise PortableFault(1, None)
                            value_182 = value_177.cells[value_181].get()
                            value_183 = value_182 != 58.0
                            value_175 = value_183
                        if value_175:
                            _stmt_stack.append([])
                            try:
                                value_184 = fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state)
                                return value_184
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_185 = local_t2p_l14889_89bc04fbc8_18
                        value_186 = value_185 + 6.0
                        local_t2p_l14889_89bc04fbc8_18 = value_186
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l14901_7a399ded53_186 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l14902_0d27ae1993_187 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_189 = local_t2p_l14889_89bc04fbc8_18
                        value_190 = local_t2p_l14888_f13884b421_14
                        value_191 = value_189 < value_190
                        value_192 = value_191
                        if value_191:
                            value_193 = local_t2p_l14887_dbc58be9ac_8.get()
                            _stmt_stack[-1].append(value_193)
                            if value_193 is None:
                                raise PortableFault(1, None)
                            value_194 = value_193.get()
                            _stmt_stack[-1].append(value_194)
                            value_195 = local_t2p_l14889_89bc04fbc8_18
                            value_196 = value_195
                            if math.isnan(value_196):
                                value_196 = 0
                            elif math.isinf(value_196):
                                value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                            else:
                                value_196 = int(value_196)
                            value_197 = int(value_196) & ((1 << 64) - 1)
                            if value_197 < 0 or value_197 >= len(value_194.cells):
                                raise PortableFault(1, None)
                            value_198 = value_194.cells[value_197].get()
                            value_199 = value_198 == 58.0
                            value_192 = value_199
                        if value_192:
                            _stmt_stack.append([])
                            try:
                                value_200 = local_t2p_l14887_dbc58be9ac_8.get()
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = local_t2p_l14889_89bc04fbc8_18
                                value_203 = value_202 + 1.0
                                value_204 = _Cell(value_203)
                                _stmt_stack[-1].append(value_204)
                                value_205 = _Cell(2.0)
                                _stmt_stack[-1].append(value_205)
                                value_206 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_201, value_204, value_205)
                                local_t2p_l14901_7a399ded53_186 = value_206
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_207 = local_t2p_l14901_7a399ded53_186
                                value_208 = value_207 < 0.0
                                if value_208:
                                    _stmt_stack.append([])
                                    try:
                                        value_209 = fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state)
                                        return value_209
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_210 = local_t2p_l14889_89bc04fbc8_18
                                value_211 = value_210 + 3.0
                                local_t2p_l14889_89bc04fbc8_18 = value_211
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_212 = local_t2p_l14889_89bc04fbc8_18
                                value_213 = local_t2p_l14888_f13884b421_14
                                value_214 = value_212 < value_213
                                value_215 = value_214
                                if value_214:
                                    value_216 = local_t2p_l14887_dbc58be9ac_8.get()
                                    _stmt_stack[-1].append(value_216)
                                    if value_216 is None:
                                        raise PortableFault(1, None)
                                    value_217 = value_216.get()
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = local_t2p_l14889_89bc04fbc8_18
                                    value_219 = value_218
                                    if math.isnan(value_219):
                                        value_219 = 0
                                    elif math.isinf(value_219):
                                        value_219 = ((1 << 64) - 1) if value_219 > 0 else 0
                                    else:
                                        value_219 = int(value_219)
                                    value_220 = int(value_219) & ((1 << 64) - 1)
                                    if value_220 < 0 or value_220 >= len(value_217.cells):
                                        raise PortableFault(1, None)
                                    value_221 = value_217.cells[value_220].get()
                                    value_222 = value_221 == 46.0
                                    value_215 = value_222
                                if value_215:
                                    try:
                                        value_223 = local_t2p_l14889_89bc04fbc8_18
                                        value_224 = value_223 + 1.0
                                        local_t2p_l14889_89bc04fbc8_18 = value_224
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        local_t2p_l14903_62aee2bdb1_224 = 100.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        local_t2p_l14904_9415b47b63_225 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            _stmt_stack.append([])
                                            try:
                                                value_227 = local_t2p_l14887_dbc58be9ac_8.get()
                                                _stmt_stack[-1].append(value_227)
                                                value_228 = _Cell(value_227)
                                                _stmt_stack[-1].append(value_228)
                                                value_229 = local_t2p_l14889_89bc04fbc8_18
                                                value_230 = _Cell(value_229)
                                                _stmt_stack[-1].append(value_230)
                                                value_231 = _Cell(1.0)
                                                _stmt_stack[-1].append(value_231)
                                                value_232 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_228, value_230, value_231)
                                                value_233 = value_232 >= 0.0
                                                value_234 = value_233
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_234:
                                                break
                                            try:
                                                def value_235():
                                                    nonlocal local_t2p_l14888_f13884b421_14, local_t2p_l14889_89bc04fbc8_18, local_t2p_l14890_87ca1b1075_19, local_t2p_l14891_b049d85b7f_20, local_t2p_l14892_fd36f38d39_49, local_t2p_l14896_e46672a55c_112, local_t2p_l14897_5e7c1762a1_113, local_t2p_l14898_09b0710cb7_141, local_t2p_l14899_56fd17a5a1_160, local_t2p_l14900_36e2e8a704_168, local_t2p_l14901_7a399ded53_186, local_t2p_l14902_0d27ae1993_187, local_t2p_l14903_62aee2bdb1_224, local_t2p_l14904_9415b47b63_225
                                                    with _roots.heap.statement_context:
                                                        value_236 = local_t2p_l14902_0d27ae1993_187
                                                        value_237 = local_t2p_l14887_dbc58be9ac_8.get()
                                                        _stmt_stack[-1].append(value_237)
                                                        value_238 = _Cell(value_237)
                                                        _stmt_stack[-1].append(value_238)
                                                        value_239 = local_t2p_l14889_89bc04fbc8_18
                                                        value_240 = _Cell(value_239)
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_241)
                                                        value_242 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_238, value_240, value_241)
                                                        value_243 = local_t2p_l14903_62aee2bdb1_224
                                                        value_244 = value_242 * value_243
                                                        value_245 = value_236 + value_244
                                                        local_t2p_l14902_0d27ae1993_187 = value_245
                                                    with _roots.heap.statement_context:
                                                        value_246 = local_t2p_l14904_9415b47b63_225
                                                        value_247 = value_246 < 2.0
                                                        if value_247:
                                                            value_249 = local_t2p_l14903_62aee2bdb1_224
                                                            if 10.0 == 0.0:
                                                                value_250 = float('nan') if value_249 == 0.0 or math.isnan(value_249) else math.copysign(float('inf'), value_249 * math.copysign(1.0, 10.0))
                                                            else:
                                                                value_250 = value_249 / 10.0
                                                            value_248 = value_250
                                                        else:
                                                            value_248 = 0.0
                                                        local_t2p_l14903_62aee2bdb1_224 = value_248
                                                    try:
                                                        value_251 = local_t2p_l14904_9415b47b63_225
                                                        value_252 = value_251 + 1.0
                                                        local_t2p_l14904_9415b47b63_225 = value_252
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_253 = local_t2p_l14889_89bc04fbc8_18
                                                        value_254 = value_253 + 1.0
                                                        local_t2p_l14889_89bc04fbc8_18 = value_254
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_235()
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
                                    _stmt_stack.append([])
                                    try:
                                        value_255 = local_t2p_l14904_9415b47b63_225
                                        value_256 = value_255 == 0.0
                                        if value_256:
                                            def value_257():
                                                nonlocal local_t2p_l14888_f13884b421_14, local_t2p_l14889_89bc04fbc8_18, local_t2p_l14890_87ca1b1075_19, local_t2p_l14891_b049d85b7f_20, local_t2p_l14892_fd36f38d39_49, local_t2p_l14896_e46672a55c_112, local_t2p_l14897_5e7c1762a1_113, local_t2p_l14898_09b0710cb7_141, local_t2p_l14899_56fd17a5a1_160, local_t2p_l14900_36e2e8a704_168, local_t2p_l14901_7a399ded53_186, local_t2p_l14902_0d27ae1993_187, local_t2p_l14903_62aee2bdb1_224, local_t2p_l14904_9415b47b63_225
                                                _stmt_stack.append([])
                                                try:
                                                    value_258 = fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state)
                                                    return (value_258,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_257()
                                            if _forwarded is not None:
                                                return _forwarded[0]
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
                        else:
                            pass
                    _stmt_stack.append([])
                    try:
                        value_259 = local_t2p_l14889_89bc04fbc8_18
                        value_260 = local_t2p_l14888_f13884b421_14
                        value_261 = value_259 >= value_260
                        if value_261:
                            _stmt_stack.append([])
                            try:
                                value_262 = _Cell("t2p: Date parsing of a local date-time needs local timezone conversion")
                                _stmt_stack[-1].append(value_262)
                                value_263 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_262)
                                _stmt_stack[-1].append(value_263)
                            except (_Return, _Thrown) as _stmt_error:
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
                                if 0.0 == 0.0:
                                    value_264 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                else:
                                    value_264 = 0.0 / 0.0
                                return value_264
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
                        value_265 = local_t2p_l14887_dbc58be9ac_8.get()
                        _stmt_stack[-1].append(value_265)
                        if value_265 is None:
                            raise PortableFault(1, None)
                        value_266 = value_265.get()
                        _stmt_stack[-1].append(value_266)
                        value_267 = local_t2p_l14889_89bc04fbc8_18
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
                        value_270 = value_266.cells[value_269].get()
                        value_271 = value_270 == 90.0
                        if value_271:
                            try:
                                value_272 = local_t2p_l14889_89bc04fbc8_18
                                value_273 = value_272 + 1.0
                                local_t2p_l14889_89bc04fbc8_18 = value_273
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_274 = local_t2p_l14887_dbc58be9ac_8.get()
                                _stmt_stack[-1].append(value_274)
                                value_275 = _Cell(value_274)
                                _stmt_stack[-1].append(value_275)
                                value_276 = local_t2p_l14889_89bc04fbc8_18
                                value_277 = value_276 + 1.0
                                value_278 = _Cell(value_277)
                                _stmt_stack[-1].append(value_278)
                                value_279 = _Cell(2.0)
                                _stmt_stack[-1].append(value_279)
                                value_280 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_275, value_278, value_279)
                                local_t2p_l14905_59d7bd15ae_280 = value_280
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_282 = local_t2p_l14887_dbc58be9ac_8.get()
                                _stmt_stack[-1].append(value_282)
                                value_283 = _Cell(value_282)
                                _stmt_stack[-1].append(value_283)
                                value_284 = local_t2p_l14889_89bc04fbc8_18
                                value_285 = value_284 + 4.0
                                value_286 = _Cell(value_285)
                                _stmt_stack[-1].append(value_286)
                                value_287 = _Cell(2.0)
                                _stmt_stack[-1].append(value_287)
                                value_288 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_283, value_286, value_287)
                                local_t2p_l14906_f8e168564e_288 = value_288
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_290 = local_t2p_l14887_dbc58be9ac_8.get()
                                _stmt_stack[-1].append(value_290)
                                if value_290 is None:
                                    raise PortableFault(1, None)
                                value_291 = value_290.get()
                                _stmt_stack[-1].append(value_291)
                                value_292 = local_t2p_l14889_89bc04fbc8_18
                                value_293 = value_292
                                if math.isnan(value_293):
                                    value_293 = 0
                                elif math.isinf(value_293):
                                    value_293 = ((1 << 64) - 1) if value_293 > 0 else 0
                                else:
                                    value_293 = int(value_293)
                                value_294 = int(value_293) & ((1 << 64) - 1)
                                if value_294 < 0 or value_294 >= len(value_291.cells):
                                    raise PortableFault(1, None)
                                value_295 = value_291.cells[value_294].get()
                                value_296 = value_295 != 43.0
                                value_297 = value_296
                                if value_296:
                                    value_298 = local_t2p_l14887_dbc58be9ac_8.get()
                                    _stmt_stack[-1].append(value_298)
                                    if value_298 is None:
                                        raise PortableFault(1, None)
                                    value_299 = value_298.get()
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = local_t2p_l14889_89bc04fbc8_18
                                    value_301 = value_300
                                    if math.isnan(value_301):
                                        value_301 = 0
                                    elif math.isinf(value_301):
                                        value_301 = ((1 << 64) - 1) if value_301 > 0 else 0
                                    else:
                                        value_301 = int(value_301)
                                    value_302 = int(value_301) & ((1 << 64) - 1)
                                    if value_302 < 0 or value_302 >= len(value_299.cells):
                                        raise PortableFault(1, None)
                                    value_303 = value_299.cells[value_302].get()
                                    value_304 = value_303 != 45.0
                                    value_297 = value_304
                                value_305 = value_297
                                if not value_297:
                                    value_306 = local_t2p_l14905_59d7bd15ae_280
                                    value_307 = value_306 < 0.0
                                    value_305 = value_307
                                value_308 = value_305
                                if not value_305:
                                    value_309 = local_t2p_l14906_f8e168564e_288
                                    value_310 = value_309 < 0.0
                                    value_308 = value_310
                                value_311 = value_308
                                if not value_308:
                                    value_312 = local_t2p_l14887_dbc58be9ac_8.get()
                                    _stmt_stack[-1].append(value_312)
                                    if value_312 is None:
                                        raise PortableFault(1, None)
                                    value_313 = value_312.get()
                                    _stmt_stack[-1].append(value_313)
                                    value_314 = local_t2p_l14889_89bc04fbc8_18
                                    value_315 = value_314 + 3.0
                                    value_316 = value_315
                                    if math.isnan(value_316):
                                        value_316 = 0
                                    elif math.isinf(value_316):
                                        value_316 = ((1 << 64) - 1) if value_316 > 0 else 0
                                    else:
                                        value_316 = int(value_316)
                                    value_317 = int(value_316) & ((1 << 64) - 1)
                                    if value_317 < 0 or value_317 >= len(value_313.cells):
                                        raise PortableFault(1, None)
                                    value_318 = value_313.cells[value_317].get()
                                    value_319 = value_318 != 58.0
                                    value_311 = value_319
                                if value_311:
                                    _stmt_stack.append([])
                                    try:
                                        value_320 = fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state)
                                        return value_320
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_321 = local_t2p_l14887_dbc58be9ac_8.get()
                                _stmt_stack[-1].append(value_321)
                                if value_321 is None:
                                    raise PortableFault(1, None)
                                value_322 = value_321.get()
                                _stmt_stack[-1].append(value_322)
                                value_323 = local_t2p_l14889_89bc04fbc8_18
                                value_324 = value_323
                                if math.isnan(value_324):
                                    value_324 = 0
                                elif math.isinf(value_324):
                                    value_324 = ((1 << 64) - 1) if value_324 > 0 else 0
                                else:
                                    value_324 = int(value_324)
                                value_325 = int(value_324) & ((1 << 64) - 1)
                                if value_325 < 0 or value_325 >= len(value_322.cells):
                                    raise PortableFault(1, None)
                                value_326 = value_322.cells[value_325].get()
                                value_327 = value_326 == 45.0
                                if value_327:
                                    value_329 = -(1.0)
                                    value_328 = value_329
                                else:
                                    value_328 = 1.0
                                value_330 = local_t2p_l14905_59d7bd15ae_280
                                value_331 = value_330 * 60.0
                                value_332 = local_t2p_l14906_f8e168564e_288
                                value_333 = value_331 + value_332
                                value_334 = value_328 * value_333
                                value_335 = value_334 * 60000.0
                                local_t2p_l14897_5e7c1762a1_113 = value_335
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_336 = local_t2p_l14905_59d7bd15ae_280
                                value_337 = value_336 > 23.0
                                value_338 = value_337
                                if not value_337:
                                    value_339 = local_t2p_l14906_f8e168564e_288
                                    value_340 = value_339 > 59.0
                                    value_338 = value_340
                                if value_338:
                                    try:
                                        local_t2p_l14898_09b0710cb7_141 = False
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
                                value_341 = local_t2p_l14889_89bc04fbc8_18
                                value_342 = value_341 + 6.0
                                local_t2p_l14889_89bc04fbc8_18 = value_342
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
                    _stmt_stack.append([])
                    try:
                        value_343 = local_t2p_l14889_89bc04fbc8_18
                        value_344 = local_t2p_l14888_f13884b421_14
                        value_345 = value_343 != value_344
                        if value_345:
                            _stmt_stack.append([])
                            try:
                                value_346 = fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state)
                                return value_346
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_347 = local_t2p_l14899_56fd17a5a1_160
                        value_348 = value_347 > 24.0
                        value_349 = value_348
                        if not value_348:
                            value_350 = local_t2p_l14900_36e2e8a704_168
                            value_351 = value_350 > 59.0
                            value_349 = value_351
                        value_352 = value_349
                        if not value_349:
                            value_353 = local_t2p_l14901_7a399ded53_186
                            value_354 = value_353 > 59.0
                            value_352 = value_354
                        value_355 = value_352
                        if not value_352:
                            value_356 = local_t2p_l14899_56fd17a5a1_160
                            value_357 = value_356 == 24.0
                            value_358 = value_357
                            if value_357:
                                value_359 = local_t2p_l14900_36e2e8a704_168
                                value_360 = value_359 != 0.0
                                value_361 = value_360
                                if not value_360:
                                    value_362 = local_t2p_l14901_7a399ded53_186
                                    value_363 = value_362 != 0.0
                                    value_361 = value_363
                                value_364 = value_361
                                if not value_361:
                                    value_365 = local_t2p_l14902_0d27ae1993_187
                                    value_366 = value_365 != 0.0
                                    value_364 = value_366
                                value_358 = value_364
                            value_355 = value_358
                        if value_355:
                            try:
                                local_t2p_l14898_09b0710cb7_141 = False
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
                        value_367 = local_t2p_l14899_56fd17a5a1_160
                        value_368 = _Cell(value_367)
                        _stmt_stack[-1].append(value_368)
                        value_369 = local_t2p_l14900_36e2e8a704_168
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        value_371 = local_t2p_l14901_7a399ded53_186
                        value_372 = _Cell(value_371)
                        _stmt_stack[-1].append(value_372)
                        value_373 = local_t2p_l14902_0d27ae1993_187
                        value_374 = _Cell(value_373)
                        _stmt_stack[-1].append(value_374)
                        value_375 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c(state, value_368, value_370, value_372, value_374)
                        local_t2p_l14896_e46672a55c_112 = value_375
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_376 = local_t2p_l14898_09b0710cb7_141
                if value_376:
                    value_378 = local_t2p_l14890_87ca1b1075_19
                    value_379 = local_t2p_l14892_fd36f38d39_49
                    value_380 = value_378 * value_379
                    value_381 = _Cell(value_380)
                    _stmt_stack[-1].append(value_381)
                    value_382 = local_t2p_l14894_c52344d5f4_68
                    if value_382 is None:
                        raise PortableFault(1, None)
                    value_383 = value_382.get()
                    _stmt_stack[-1].append(value_383)
                    value_384 = 0.0
                    if math.isnan(value_384):
                        value_384 = 0
                    elif math.isinf(value_384):
                        value_384 = ((1 << 64) - 1) if value_384 > 0 else 0
                    else:
                        value_384 = int(value_384)
                    value_385 = int(value_384) & ((1 << 64) - 1)
                    if value_385 < 0 or value_385 >= len(value_383.cells):
                        raise PortableFault(1, None)
                    value_386 = value_383.cells[value_385].get()
                    value_387 = value_386 - 1.0
                    value_388 = _Cell(value_387)
                    _stmt_stack[-1].append(value_388)
                    value_389 = local_t2p_l14894_c52344d5f4_68
                    if value_389 is None:
                        raise PortableFault(1, None)
                    value_390 = value_389.get()
                    _stmt_stack[-1].append(value_390)
                    value_391 = 1.0
                    if math.isnan(value_391):
                        value_391 = 0
                    elif math.isinf(value_391):
                        value_391 = ((1 << 64) - 1) if value_391 > 0 else 0
                    else:
                        value_391 = int(value_391)
                    value_392 = int(value_391) & ((1 << 64) - 1)
                    if value_392 < 0 or value_392 >= len(value_390.cells):
                        raise PortableFault(1, None)
                    value_393 = value_390.cells[value_392].get()
                    value_394 = _Cell(value_393)
                    _stmt_stack[-1].append(value_394)
                    value_395 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686(state, value_381, value_388, value_394)
                    value_396 = value_395 * 86400000.0
                    value_397 = local_t2p_l14896_e46672a55c_112
                    value_398 = value_396 + value_397
                    value_399 = local_t2p_l14897_5e7c1762a1_113
                    value_400 = value_398 - value_399
                    value_401 = _Cell(value_400)
                    _stmt_stack[-1].append(value_401)
                    value_402 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7(state, value_401)
                    value_377 = value_402
                else:
                    if 0.0 == 0.0:
                        value_403 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                    else:
                        value_403 = 0.0 / 0.0
                    value_377 = value_403
                return value_377
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7 = False
def fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7(state, local_t2p_l14907_a849a6ffc1_0, local_t2p_l14908_dab6690ce1_1):
    "Generated function: fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7"
    global _linked_fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7 = True
    with state._heap.frame(state, (local_t2p_l14907_a849a6ffc1_0, local_t2p_l14908_dab6690ce1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14908_dab6690ce1_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_7)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_date_ts_parse_9105____047421f359(state, value_9)
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
                _stmt_stack[-1].append(value_12)
                state._heap.poll()
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87 = False
def fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87(state, local_t2p_l14909_b53546d260_0, local_t2p_l14910_46ce6abc9b_1):
    "Generated function: fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87"
    global _linked_fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87, unit_192377749bcf, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_e9780ac52faa, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87 = True
    with state._heap.frame(state, (local_t2p_l14909_b53546d260_0, local_t2p_l14910_46ce6abc9b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        if 0.0 == 0.0:
                            value_3 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_3 = 0.0 / 0.0
                        value_4 = _Cell(value_3)
                        value_5 = _Cell(0.0)
                        value_6 = _Cell(1.0)
                        value_7 = _Cell(0.0)
                        value_8 = _Cell(0.0)
                        value_9 = _Cell(0.0)
                        value_10 = _Cell(0.0)
                        value_11 = _Vector([value_4, value_5, value_6, value_7, value_8, value_9, value_10], 7)
                        local_t2p_l14911_93d04d40cf_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l14911_93d04d40cf_11)
                    value_14 = value_13
                local_t2p_l14912_b7c0123ad0_14 = value_14
                _roots.scopes[-1].append(local_t2p_l14912_b7c0123ad0_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l14913_a67102b760_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l14913_a67102b760_15
                            value_18 = local_t2p_l14912_b7c0123ad0_14
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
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
                                value_25 = local_t2p_l14913_a67102b760_15
                                value_26 = local_t2p_l14910_46ce6abc9b_1.get()
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = len(value_27.cells)
                                value_29 = int(value_28) & ((1 << 64) - 1)
                                value_30 = float(value_29)
                                value_31 = value_25 < value_30
                                value_32 = value_31
                                if not value_31:
                                    value_33 = local_t2p_l14913_a67102b760_15
                                    value_34 = value_33 == 0.0
                                    value_32 = value_34
                                if value_32:
                                    with _roots.heap.statement_context:
                                        value_35 = None
                                        try:
                                            value_37 = local_t2p_l14912_b7c0123ad0_14
                                            if value_37 is None:
                                                raise PortableFault(1, None)
                                            value_38 = value_37.get()
                                            _stmt_stack[-1].append(value_38)
                                            value_36 = value_38
                                        except PortableFault as value_39:
                                            value_35 = value_39
                                            value_36 = None
                                        value_40 = local_t2p_l14913_a67102b760_15
                                        value_41 = value_40
                                        if math.isnan(value_41):
                                            value_41 = 0
                                        elif math.isinf(value_41):
                                            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                        else:
                                            value_41 = int(value_41)
                                        value_42 = int(value_41) & ((1 << 64) - 1)
                                        value_43 = local_t2p_l14910_46ce6abc9b_1.get()
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l14913_a67102b760_15
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_44, value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_48)
                                        if value_35 is not None:
                                            raise value_35
                                        if value_42 < 0 or value_42 >= len(value_36.cells):
                                            raise PortableFault(1, None)
                                        value_36.cells[value_42].value = value_49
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
                                value_50 = local_t2p_l14913_a67102b760_15
                                value_51 = value_50 + 1.0
                                local_t2p_l14913_a67102b760_15 = value_51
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
                value_52 = local_t2p_l14912_b7c0123ad0_14
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _stmt_stack[-1].append(value_53)
                value_54 = 0.0
                if math.isnan(value_54):
                    value_54 = 0
                elif math.isinf(value_54):
                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                else:
                    value_54 = int(value_54)
                value_55 = int(value_54) & ((1 << 64) - 1)
                if value_55 < 0 or value_55 >= len(value_53.cells):
                    raise PortableFault(1, None)
                value_56 = value_53.cells[value_55].get()
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_57)
                local_t2p_l14914_fb0d49277d_58 = value_58
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l14914_fb0d49277d_58
                value_61 = value_60 >= 0.0
                value_62 = value_61
                if value_61:
                    value_63 = local_t2p_l14914_fb0d49277d_58
                    value_64 = value_63 <= 99.0
                    value_62 = value_64
                if value_62:
                    value_66 = local_t2p_l14914_fb0d49277d_58
                    value_67 = 1900.0 + value_66
                    value_65 = value_67
                else:
                    value_68 = local_t2p_l14912_b7c0123ad0_14
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68.get()
                    _stmt_stack[-1].append(value_69)
                    value_70 = 0.0
                    if math.isnan(value_70):
                        value_70 = 0
                    elif math.isinf(value_70):
                        value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                    else:
                        value_70 = int(value_70)
                    value_71 = int(value_70) & ((1 << 64) - 1)
                    if value_71 < 0 or value_71 >= len(value_69.cells):
                        raise PortableFault(1, None)
                    value_72 = value_69.cells[value_71].get()
                    value_65 = value_72
                value_73 = _Cell(value_65)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l14912_b7c0123ad0_14
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _stmt_stack[-1].append(value_75)
                value_76 = 1.0
                if math.isnan(value_76):
                    value_76 = 0
                elif math.isinf(value_76):
                    value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                else:
                    value_76 = int(value_76)
                value_77 = int(value_76) & ((1 << 64) - 1)
                if value_77 < 0 or value_77 >= len(value_75.cells):
                    raise PortableFault(1, None)
                value_78 = value_75.cells[value_77].get()
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l14912_b7c0123ad0_14
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _stmt_stack[-1].append(value_81)
                value_82 = 2.0
                if math.isnan(value_82):
                    value_82 = 0
                elif math.isinf(value_82):
                    value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                else:
                    value_82 = int(value_82)
                value_83 = int(value_82) & ((1 << 64) - 1)
                if value_83 < 0 or value_83 >= len(value_81.cells):
                    raise PortableFault(1, None)
                value_84 = value_81.cells[value_83].get()
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686(state, value_73, value_79, value_85)
                local_t2p_l14915_96896c3477_86 = value_86
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l14915_96896c3477_86
                value_89 = value_88 * 86400000.0
                value_90 = local_t2p_l14912_b7c0123ad0_14
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90.get()
                _stmt_stack[-1].append(value_91)
                value_92 = 3.0
                if math.isnan(value_92):
                    value_92 = 0
                elif math.isinf(value_92):
                    value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                else:
                    value_92 = int(value_92)
                value_93 = int(value_92) & ((1 << 64) - 1)
                if value_93 < 0 or value_93 >= len(value_91.cells):
                    raise PortableFault(1, None)
                value_94 = value_91.cells[value_93].get()
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l14912_b7c0123ad0_14
                if value_96 is None:
                    raise PortableFault(1, None)
                value_97 = value_96.get()
                _stmt_stack[-1].append(value_97)
                value_98 = 4.0
                if math.isnan(value_98):
                    value_98 = 0
                elif math.isinf(value_98):
                    value_98 = ((1 << 64) - 1) if value_98 > 0 else 0
                else:
                    value_98 = int(value_98)
                value_99 = int(value_98) & ((1 << 64) - 1)
                if value_99 < 0 or value_99 >= len(value_97.cells):
                    raise PortableFault(1, None)
                value_100 = value_97.cells[value_99].get()
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = local_t2p_l14912_b7c0123ad0_14
                if value_102 is None:
                    raise PortableFault(1, None)
                value_103 = value_102.get()
                _stmt_stack[-1].append(value_103)
                value_104 = 5.0
                if math.isnan(value_104):
                    value_104 = 0
                elif math.isinf(value_104):
                    value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                else:
                    value_104 = int(value_104)
                value_105 = int(value_104) & ((1 << 64) - 1)
                if value_105 < 0 or value_105 >= len(value_103.cells):
                    raise PortableFault(1, None)
                value_106 = value_103.cells[value_105].get()
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l14912_b7c0123ad0_14
                if value_108 is None:
                    raise PortableFault(1, None)
                value_109 = value_108.get()
                _stmt_stack[-1].append(value_109)
                value_110 = 6.0
                if math.isnan(value_110):
                    value_110 = 0
                elif math.isinf(value_110):
                    value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                else:
                    value_110 = int(value_110)
                value_111 = int(value_110) & ((1 << 64) - 1)
                if value_111 < 0 or value_111 >= len(value_109.cells):
                    raise PortableFault(1, None)
                value_112 = value_109.cells[value_111].get()
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c(state, value_95, value_101, value_107, value_113)
                value_115 = value_89 + value_114
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7(state, value_116)
                value_118 = value_117
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_118,))
                _stmt_stack[-1].append(value_119)
                state._heap.poll()
                _roots.operands[0].append(value_119)
                return value_119
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8 = False
def fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8(state, local_t2p_l14916_405f8a9bee_0, local_t2p_l14917_bfa49162ac_1):
    "Generated function: fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8"
    global _linked_fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8 = True
    with state._heap.frame(state, (local_t2p_l14916_405f8a9bee_0, local_t2p_l14917_bfa49162ac_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: Date function calls need the native current-time string profile")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_date_ts_constructDate_12132____549a090af4 = False
def fn_t2p_rt_date_ts_constructDate_12132____549a090af4(state, local_t2p_l14918_1d1a9e1316_0, local_t2p_l14919_b2913f8849_1):
    "Generated function: fn_t2p_rt_date_ts_constructDate_12132____549a090af4"
    global _linked_fn_t2p_rt_date_ts_constructDate_12132____549a090af4, unit_302496467c1c, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_e9780ac52faa, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_date_ts_constructDate_12132____549a090af4:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_date_ts_constructDate_12132____549a090af4 = True
    with state._heap.frame(state, (local_t2p_l14918_1d1a9e1316_0, local_t2p_l14919_b2913f8849_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14919_b2913f8849_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 > 1.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: Date component construction needs local timezone conversion")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_9)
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
                value_11 = local_t2p_l14919_b2913f8849_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l14920_6491b0e325_14 = value_14
                _roots.scopes[-1].append(local_t2p_l14920_6491b0e325_14)
            except (_Return, _Thrown) as _stmt_error:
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
                if 0.0 == 0.0:
                    value_16 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                else:
                    value_16 = 0.0 / 0.0
                local_t2p_l14921_4eb07589d1_16 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l14919_b2913f8849_1.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = len(value_19.cells)
                value_21 = int(value_20) & ((1 << 64) - 1)
                value_22 = float(value_21)
                value_23 = value_22 == 0.0
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostWallMillisecond_833da7671b(state)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7(state, value_25)
                        local_t2p_l14921_4eb07589d1_16 = value_26
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_27 = local_t2p_l14920_6491b0e325_14
                        value_28 = _storage._read_tag_722c8d56560652(value_27, _roots.operands[-1])
                        value_29 = value_28 == 7
                        value_30 = value_29
                        if value_29:
                            value_31 = local_t2p_l14920_6491b0e325_14
                            if value_31.tag != 7:
                                raise PortableFault(1, None)
                            value_32 = value_31._read(0)
                            _stmt_stack[-1].append(value_32)
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = (value_33._fields[6].get() if value_33._addressed & (1 << 6) else value_33._fields[6])
                            _stmt_stack[-1].append(value_34)
                            value_35 = _storage._read_tag_bd2038ed2e069f(value_34, _roots.operands[-1])
                            value_36 = value_35 == 2
                            value_30 = value_36
                        if value_30:
                            with _roots.heap.scope_context:
                                try:
                                    value_37 = local_t2p_l14920_6491b0e325_14
                                    if value_37.tag != 7:
                                        raise PortableFault(1, None)
                                    value_38 = value_37._read(0)
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    value_40 = (value_39._fields[6].get() if value_39._addressed & (1 << 6) else value_39._fields[6])
                                    value_41 = _storage._copy_bd2038ed2e069f(value_40, False)
                                    local_t2p_l14922_539a72a852_41 = _roots.bind(_Cell(value_41))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l14922_539a72a852_41.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _storage._read_tag_bd2038ed2e069f(value_43, _roots.operands[-1])
                                    value_45 = value_44 == 2
                                    if value_45:
                                        def value_46():
                                            nonlocal local_t2p_l14921_4eb07589d1_16
                                            try:
                                                value_47 = local_t2p_l14922_539a72a852_41.get()
                                                if value_47.tag != 2:
                                                    raise PortableFault(1, None)
                                                value_48 = value_47._read(0)
                                                if value_48 is None:
                                                    raise PortableFault(1, None)
                                                value_49 = value_48.get()
                                                value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                                                local_t2p_l14921_4eb07589d1_16 = value_50
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_46()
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l14920_6491b0e325_14
                                    value_52 = _storage._copy_722c8d56560652(value_51, False)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell("default")
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_53, value_54)
                                    _stmt_stack[-1].append(value_55)
                                    local_t2p_l14923_a3484e72d5_55 = value_55
                                    _roots.scopes[-1].append(local_t2p_l14923_a3484e72d5_55)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_57 = local_t2p_l14923_a3484e72d5_55
                                    value_58 = _storage._read_tag_722c8d56560652(value_57, _roots.operands[-1])
                                    value_59 = value_58 == 4
                                    if value_59:
                                        value_61 = local_t2p_l14923_a3484e72d5_55
                                        if value_61.tag != 4:
                                            raise PortableFault(1, None)
                                        value_62 = value_61._read(0)
                                        value_63 = _Cell(value_62)
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = fn_t2p_rt_date_ts_parse_9105____047421f359(state, value_63)
                                        value_60 = value_64
                                    else:
                                        value_65 = local_t2p_l14923_a3484e72d5_55
                                        value_66 = _storage._copy_722c8d56560652(value_65, False)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_67)
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7(state, value_69)
                                        value_60 = value_70
                                    local_t2p_l14921_4eb07589d1_16 = value_60
                                except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l14918_1d1a9e1316_0.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _storage._copy_722c8d56560652(value_71, False)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = fn_t2p_rt_date_ts_jsDateGlobal_13240____4070d58070(state)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("prototype")
                _stmt_stack[-1].append(value_76)
                value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_75, value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_1d5c90aad8(state, value_73, value_78)
                _stmt_stack[-1].append(value_79)
                local_t2p_l14924_36b9c565fe_79 = value_79
                _roots.scopes[-1].append(local_t2p_l14924_36b9c565fe_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l14924_36b9c565fe_79
                value_82 = _storage._read_tag_722c8d56560652(value_81, _roots.operands[-1])
                value_83 = value_82 != 7
                if value_83:
                    _stmt_stack.append([])
                    try:
                        value_84 = _Cell("t2p: Date constructor lost its receiver")
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_84)
                        _stmt_stack[-1].append(value_85)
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
                value_86 = None
                try:
                    value_88 = local_t2p_l14924_36b9c565fe_79
                    if value_88.tag != 7:
                        raise PortableFault(1, None)
                    value_89 = value_88._read(0)
                    _stmt_stack[-1].append(value_89)
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89.get()
                    _stmt_stack[-1].append(value_90)
                    value_87 = value_90
                except PortableFault as value_91:
                    value_86 = value_91
                    value_87 = None
                with _roots.heap.scope_context:
                    try:
                        value_92 = local_t2p_l14921_4eb07589d1_16
                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9350____f725904481(value_92)
                        local_t2p_l14925_99b6d38871_93 = _roots.bind(_Cell(value_93))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_95 = _roots.keep(local_t2p_l14925_99b6d38871_93)
                    value_96 = value_95
                value_97 = value_96
                _stmt_stack[-1].append(value_97)
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(2, (value_97,))
                _stmt_stack[-1].append(value_98)
                if value_86 is not None:
                    raise value_86
                value_87._cell(6).value = _storage._store_bd2038ed2e069f(value_87._cell(6).value, value_98)
            except (_Return, _Thrown) as _stmt_error:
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
                value_99 = local_t2p_l14924_36b9c565fe_79
                value_100 = _storage._copy_722c8d56560652(value_99, False)
                _roots.operands[0].append(value_100)
                return value_100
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

_linked_fn_t2p_rt_date_ts_install_13012____8f7bb0b43c = False
def fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, local_t2p_l14926_1e17d5c25c_0, local_t2p_l14927_69c285eef6_1, local_t2p_l14928_b564bb12c7_2, local_t2p_l14929_712ded1f50_3) -> None:
    "Generated function: fn_t2p_rt_date_ts_install_13012____8f7bb0b43c"
    global _linked_fn_t2p_rt_date_ts_install_13012____8f7bb0b43c, unit_232313f05355, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_date_ts_install_13012____8f7bb0b43c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_date_ts_install_13012____8f7bb0b43c = True
    with state._heap.frame(state, (local_t2p_l14926_1e17d5c25c_0, local_t2p_l14927_69c285eef6_1, local_t2p_l14928_b564bb12c7_2, local_t2p_l14929_712ded1f50_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l14926_1e17d5c25c_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l14927_69c285eef6_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l14927_69c285eef6_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l14928_b564bb12c7_2.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l14929_712ded1f50_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_10, value_12, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_6, value_8, value_16, value_17, value_18, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_date_ts_jsDateGlobal_13240____4070d58070 = False
def fn_t2p_rt_date_ts_jsDateGlobal_13240____4070d58070(state):
    "Generated function: fn_t2p_rt_date_ts_jsDateGlobal_13240____4070d58070"
    global _linked_fn_t2p_rt_date_ts_jsDateGlobal_13240____4070d58070, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_date_ts_jsDateGlobal_13240____4070d58070:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_date_ts_jsDateGlobal_13240____4070d58070 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_date_ts_constructorCache_1096____86bc13c7b7.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_date_ts_constructorCache_1096____86bc13c7b7.get()
                        value_5 = _storage._copy_722c8d56560652(value_4, False)
                        _roots.operands[0].append(value_5)
                        return value_5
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
                value_6 = _Cell("Date")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(7.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8, invoke, clone, state._function_code(fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_constructDate_12132____549a090af4(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_11()
                    return _Function(fn_t2p_rt_date_ts_constructDate_12132____549a090af4, invoke, clone, state._function_code(fn_t2p_rt_date_ts_constructDate_12132____549a090af4), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_5c1e7ab5f6(state, value_6, value_7, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l14930_e41639c863_14 = value_14
                _roots.scopes[-1].append(local_t2p_l14930_e41639c863_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_19, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l14931_8559055740_22 = value_22
                _roots.scopes[-1].append(local_t2p_l14931_8559055740_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l14930_e41639c863_14
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                state.global_t2p_rt_date_ts_constructorCache_1096____86bc13c7b7.value = _storage._store_722c8d56560652(state.global_t2p_rt_date_ts_constructorCache_1096____86bc13c7b7.value, value_25)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l14931_8559055740_22
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("constructor")
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l14930_e41639c863_14
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_27, value_28, value_31, value_32, value_33, value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l14931_8559055740_22
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("valueOf")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(0.0)
                _stmt_stack[-1].append(value_39)
                def value_40():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_40()
                    return _Function(fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9, invoke, clone, state._function_code(fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9), (state, ))
                value_41 = _roots.keep(value_40())
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_37, value_38, value_39, value_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l14931_8559055740_22
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("getTime")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(0.0)
                _stmt_stack[-1].append(value_47)
                def value_48():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_48()
                    return _Function(fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9, invoke, clone, state._function_code(fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9), (state, ))
                value_49 = _roots.keep(value_48())
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_45, value_46, value_47, value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l14931_8559055740_22
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("setTime")
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(1.0)
                _stmt_stack[-1].append(value_55)
                def value_56():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_56()
                    return _Function(fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a, invoke, clone, state._function_code(fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a), (state, ))
                value_57 = _roots.keep(value_56())
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_53, value_54, value_55, value_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_60 = [_Cell(item) for item in ("Hours", "Minutes", "Seconds", "Milliseconds",)]
                        value_61 = _Vector(value_60, 4)
                        local_t2p_l14932_8fef769ee1_61 = _roots.bind(_Cell(value_61))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = _roots.keep(local_t2p_l14932_8fef769ee1_61)
                    value_64 = value_63
                local_t2p_l14933_888db49b26_64 = value_64
                _roots.scopes[-1].append(local_t2p_l14933_888db49b26_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l14934_babe52ac5b_65 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_67 = local_t2p_l14934_babe52ac5b_65
                            value_68 = local_t2p_l14933_888db49b26_64
                            if value_68 is None:
                                raise PortableFault(1, None)
                            value_69 = value_68.get()
                            value_70 = len(value_69.cells)
                            value_71 = int(value_70) & ((1 << 64) - 1)
                            value_72 = float(value_71)
                            value_73 = value_67 < value_72
                            value_74 = value_73
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_74:
                            break
                        try:
                            try:
                                value_75 = local_t2p_l14934_babe52ac5b_65
                                local_t2p_l14935_ed864379b2_75 = value_75
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_77 = local_t2p_l14931_8559055740_22
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = local_t2p_l14933_888db49b26_64
                                if value_79 is None:
                                    raise PortableFault(1, None)
                                value_80 = value_79.get()
                                _stmt_stack[-1].append(value_80)
                                value_81 = local_t2p_l14935_ed864379b2_75
                                value_82 = value_81
                                if math.isnan(value_82):
                                    value_82 = 0
                                elif math.isinf(value_82):
                                    value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                else:
                                    value_82 = int(value_82)
                                value_83 = int(value_82) & ((1 << 64) - 1)
                                if value_83 < 0 or value_83 >= len(value_80.cells):
                                    raise PortableFault(1, None)
                                value_84 = value_80.cells[value_83].get()
                                value_85 = "set" + value_84
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = local_t2p_l14935_ed864379b2_75
                                value_88 = 4.0 - value_87
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = local_t2p_l14935_ed864379b2_75
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                def value_92(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_date_ts_t2p_static_fn_13970____4a0bb01136(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_93 = capture0.get()
                                        value_94 = _Cell(value_93)
                                        return value_92(value_94)
                                    return _Function(fn_t2p_rt_date_ts_t2p_static_fn_13970____4a0bb01136, invoke, clone, state._function_code(fn_t2p_rt_date_ts_t2p_static_fn_13970____4a0bb01136), (state, capture0,))
                                value_95 = _roots.keep(value_92(value_91))
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_78, value_86, value_89, value_96)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_98 = local_t2p_l14931_8559055740_22
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = local_t2p_l14933_888db49b26_64
                                if value_100 is None:
                                    raise PortableFault(1, None)
                                value_101 = value_100.get()
                                _stmt_stack[-1].append(value_101)
                                value_102 = local_t2p_l14935_ed864379b2_75
                                value_103 = value_102
                                if math.isnan(value_103):
                                    value_103 = 0
                                elif math.isinf(value_103):
                                    value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                                else:
                                    value_103 = int(value_103)
                                value_104 = int(value_103) & ((1 << 64) - 1)
                                if value_104 < 0 or value_104 >= len(value_101.cells):
                                    raise PortableFault(1, None)
                                value_105 = value_101.cells[value_104].get()
                                value_106 = "setUTC" + value_105
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = local_t2p_l14935_ed864379b2_75
                                value_109 = 4.0 - value_108
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = local_t2p_l14935_ed864379b2_75
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                def value_113(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_date_ts_t2p_static_fn_14120____2e39a32938(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_114 = capture0.get()
                                        value_115 = _Cell(value_114)
                                        return value_113(value_115)
                                    return _Function(fn_t2p_rt_date_ts_t2p_static_fn_14120____2e39a32938, invoke, clone, state._function_code(fn_t2p_rt_date_ts_t2p_static_fn_14120____2e39a32938), (state, capture0,))
                                value_116 = _roots.keep(value_113(value_112))
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_99, value_107, value_110, value_117)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_119 = local_t2p_l14934_babe52ac5b_65
                                value_120 = value_119 + 1.0
                                local_t2p_l14934_babe52ac5b_65 = value_120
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
                value_121 = local_t2p_l14931_8559055740_22
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell("getTimezoneOffset")
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(0.0)
                _stmt_stack[-1].append(value_124)
                def value_125():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_125()
                    return _Function(fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4, invoke, clone, state._function_code(fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4), (state, ))
                value_126 = _roots.keep(value_125())
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_122, value_123, value_124, value_127)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_129 = local_t2p_l14931_8559055740_22
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell("toISOString")
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(0.0)
                _stmt_stack[-1].append(value_132)
                def value_133():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_iso_4646____154834105b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_133()
                    return _Function(fn_t2p_rt_date_ts_iso_4646____154834105b, invoke, clone, state._function_code(fn_t2p_rt_date_ts_iso_4646____154834105b), (state, ))
                value_134 = _roots.keep(value_133())
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_130, value_131, value_132, value_135)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_137 = local_t2p_l14931_8559055740_22
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell("toUTCString")
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(0.0)
                _stmt_stack[-1].append(value_140)
                def value_141():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_utc_5381____f7124880e6(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_141()
                    return _Function(fn_t2p_rt_date_ts_utc_5381____f7124880e6, invoke, clone, state._function_code(fn_t2p_rt_date_ts_utc_5381____f7124880e6), (state, ))
                value_142 = _roots.keep(value_141())
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_138, value_139, value_140, value_143)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_145 = local_t2p_l14931_8559055740_22
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell("toGMTString")
                _stmt_stack[-1].append(value_147)
                value_148 = local_t2p_l14931_8559055740_22
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell("toUTCString")
                _stmt_stack[-1].append(value_152)
                value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_151, value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(False)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(True)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(True)
                _stmt_stack[-1].append(value_157)
                value_158 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_146, value_147, value_154, value_155, value_156, value_157)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_159 = local_t2p_l14931_8559055740_22
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell("toLocaleDateString")
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(0.0)
                _stmt_stack[-1].append(value_162)
                def value_163():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_163()
                    return _Function(fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88, invoke, clone, state._function_code(fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88), (state, ))
                value_164 = _roots.keep(value_163())
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_160, value_161, value_162, value_165)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_167 = local_t2p_l14931_8559055740_22
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell("toJSON")
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(1.0)
                _stmt_stack[-1].append(value_170)
                def value_171():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_toJSON_7128____251db4eb76(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_171()
                    return _Function(fn_t2p_rt_date_ts_toJSON_7128____251db4eb76, invoke, clone, state._function_code(fn_t2p_rt_date_ts_toJSON_7128____251db4eb76), (state, ))
                value_172 = _roots.keep(value_171())
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_168, value_169, value_170, value_173)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_175 = [_Cell(item) for item in ("getUTCFullYear", "getUTCMonth", "getUTCDate", "getUTCDay", "getUTCHours", "getUTCMinutes", "getUTCSeconds", "getUTCMilliseconds",)]
                        value_176 = _Vector(value_175, 8)
                        local_t2p_l14936_829dae29c4_176 = _roots.bind(_Cell(value_176))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_178 = _roots.keep(local_t2p_l14936_829dae29c4_176)
                    value_179 = value_178
                local_t2p_l14937_94e8b3fa3c_179 = value_179
                _roots.scopes[-1].append(local_t2p_l14937_94e8b3fa3c_179)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l14938_19fcf4a9ff_180 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_182 = local_t2p_l14938_19fcf4a9ff_180
                            value_183 = local_t2p_l14937_94e8b3fa3c_179
                            if value_183 is None:
                                raise PortableFault(1, None)
                            value_184 = value_183.get()
                            value_185 = len(value_184.cells)
                            value_186 = int(value_185) & ((1 << 64) - 1)
                            value_187 = float(value_186)
                            value_188 = value_182 < value_187
                            value_189 = value_188
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_189:
                            break
                        try:
                            try:
                                value_190 = local_t2p_l14938_19fcf4a9ff_180
                                local_t2p_l14939_cbec148aab_190 = value_190
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_192 = local_t2p_l14931_8559055740_22
                                value_193 = _Cell(value_192)
                                _stmt_stack[-1].append(value_193)
                                value_194 = local_t2p_l14937_94e8b3fa3c_179
                                if value_194 is None:
                                    raise PortableFault(1, None)
                                value_195 = value_194.get()
                                _stmt_stack[-1].append(value_195)
                                value_196 = local_t2p_l14938_19fcf4a9ff_180
                                value_197 = value_196
                                if math.isnan(value_197):
                                    value_197 = 0
                                elif math.isinf(value_197):
                                    value_197 = ((1 << 64) - 1) if value_197 > 0 else 0
                                else:
                                    value_197 = int(value_197)
                                value_198 = int(value_197) & ((1 << 64) - 1)
                                if value_198 < 0 or value_198 >= len(value_195.cells):
                                    raise PortableFault(1, None)
                                value_199 = value_195.cells[value_198].get()
                                value_200 = _Cell(value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(0.0)
                                _stmt_stack[-1].append(value_201)
                                value_202 = local_t2p_l14939_cbec148aab_190
                                value_203 = _Cell(value_202)
                                _stmt_stack[-1].append(value_203)
                                def value_204(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_date_ts_t2p_static_fn_14832____fd8c7aa48a(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_205 = capture0.get()
                                        value_206 = _Cell(value_205)
                                        return value_204(value_206)
                                    return _Function(fn_t2p_rt_date_ts_t2p_static_fn_14832____fd8c7aa48a, invoke, clone, state._function_code(fn_t2p_rt_date_ts_t2p_static_fn_14832____fd8c7aa48a), (state, capture0,))
                                value_207 = _roots.keep(value_204(value_203))
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_193, value_200, value_201, value_208)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_210 = local_t2p_l14938_19fcf4a9ff_180
                                value_211 = value_210 + 1.0
                                local_t2p_l14938_19fcf4a9ff_180 = value_211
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
                with _roots.heap.scope_context:
                    try:
                        value_212 = [_Cell(item) for item in ("getFullYear", "getMonth", "getDate", "getDay", "getHours", "getMinutes", "getSeconds", "getMilliseconds",)]
                        value_213 = _Vector(value_212, 8)
                        local_t2p_l14940_36d3e2813d_213 = _roots.bind(_Cell(value_213))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_215 = _roots.keep(local_t2p_l14940_36d3e2813d_213)
                    value_216 = value_215
                local_t2p_l14941_6dbf1fffa5_216 = value_216
                _roots.scopes[-1].append(local_t2p_l14941_6dbf1fffa5_216)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l14942_e699d04e3b_217 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_219 = local_t2p_l14942_e699d04e3b_217
                            value_220 = local_t2p_l14941_6dbf1fffa5_216
                            if value_220 is None:
                                raise PortableFault(1, None)
                            value_221 = value_220.get()
                            value_222 = len(value_221.cells)
                            value_223 = int(value_222) & ((1 << 64) - 1)
                            value_224 = float(value_223)
                            value_225 = value_219 < value_224
                            value_226 = value_225
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_226:
                            break
                        try:
                            try:
                                value_227 = local_t2p_l14942_e699d04e3b_217
                                local_t2p_l14943_1ac526cee7_227 = value_227
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_229 = local_t2p_l14931_8559055740_22
                                value_230 = _Cell(value_229)
                                _stmt_stack[-1].append(value_230)
                                value_231 = local_t2p_l14941_6dbf1fffa5_216
                                if value_231 is None:
                                    raise PortableFault(1, None)
                                value_232 = value_231.get()
                                _stmt_stack[-1].append(value_232)
                                value_233 = local_t2p_l14942_e699d04e3b_217
                                value_234 = value_233
                                if math.isnan(value_234):
                                    value_234 = 0
                                elif math.isinf(value_234):
                                    value_234 = ((1 << 64) - 1) if value_234 > 0 else 0
                                else:
                                    value_234 = int(value_234)
                                value_235 = int(value_234) & ((1 << 64) - 1)
                                if value_235 < 0 or value_235 >= len(value_232.cells):
                                    raise PortableFault(1, None)
                                value_236 = value_232.cells[value_235].get()
                                value_237 = _Cell(value_236)
                                _stmt_stack[-1].append(value_237)
                                value_238 = _Cell(0.0)
                                _stmt_stack[-1].append(value_238)
                                value_239 = local_t2p_l14943_1ac526cee7_227
                                value_240 = _Cell(value_239)
                                _stmt_stack[-1].append(value_240)
                                def value_241(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_date_ts_t2p_static_fn_15174____06e0150252(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_242 = capture0.get()
                                        value_243 = _Cell(value_242)
                                        return value_241(value_243)
                                    return _Function(fn_t2p_rt_date_ts_t2p_static_fn_15174____06e0150252, invoke, clone, state._function_code(fn_t2p_rt_date_ts_t2p_static_fn_15174____06e0150252), (state, capture0,))
                                value_244 = _roots.keep(value_241(value_240))
                                value_245 = _Cell(value_244)
                                _stmt_stack[-1].append(value_245)
                                value_246 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_230, value_237, value_238, value_245)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_247 = local_t2p_l14942_e699d04e3b_217
                                value_248 = value_247 + 1.0
                                local_t2p_l14942_e699d04e3b_217 = value_248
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
                value_249 = local_t2p_l14931_8559055740_22
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = _Cell("toPrimitive")
                _stmt_stack[-1].append(value_251)
                value_252 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = _Cell("[Symbol.toPrimitive]")
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell(1.0)
                _stmt_stack[-1].append(value_255)
                def value_256():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_256()
                    return _Function(fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a, invoke, clone, state._function_code(fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a), (state, ))
                value_257 = _roots.keep(value_256())
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_254, value_255, value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = _Cell(value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell(False)
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell(False)
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell(True)
                _stmt_stack[-1].append(value_263)
                value_264 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_250, value_253, value_260, value_261, value_262, value_263)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_265 = local_t2p_l14931_8559055740_22
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = _Cell("Date.prototype")
                _stmt_stack[-1].append(value_267)
                value_268 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_266, value_267)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_269 = local_t2p_l14930_e41639c863_14
                value_270 = _storage._read_tag_722c8d56560652(value_269, _roots.operands[-1])
                value_271 = value_270 == 7
                if value_271:
                    _stmt_stack.append([])
                    try:
                        value_272 = local_t2p_l14930_e41639c863_14
                        if value_272.tag != 7:
                            raise PortableFault(1, None)
                        value_273 = value_272._read(0)
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell("prototype")
                        _stmt_stack[-1].append(value_275)
                        value_276 = local_t2p_l14931_8559055740_22
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_277)
                        _stmt_stack[-1].append(value_278)
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = _Cell(False)
                        _stmt_stack[-1].append(value_280)
                        value_281 = _Cell(False)
                        _stmt_stack[-1].append(value_281)
                        value_282 = _Cell(False)
                        _stmt_stack[-1].append(value_282)
                        value_283 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_274, value_275, value_279, value_280, value_281, value_282)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_284 = local_t2p_l14930_e41639c863_14
                        if value_284.tag != 7:
                            raise PortableFault(1, None)
                        value_285 = value_284._read(0)
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = _Cell("now")
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(0.0)
                        _stmt_stack[-1].append(value_288)
                        def value_289():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_289()
                            return _Function(fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5, invoke, clone, state._function_code(fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5), (state, ))
                        value_290 = _roots.keep(value_289())
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_286, value_287, value_288, value_291)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_293 = local_t2p_l14930_e41639c863_14
                        if value_293.tag != 7:
                            raise PortableFault(1, None)
                        value_294 = value_293._read(0)
                        _stmt_stack[-1].append(value_294)
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = _Cell("parse")
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell(1.0)
                        _stmt_stack[-1].append(value_297)
                        def value_298():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_298()
                            return _Function(fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7, invoke, clone, state._function_code(fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7), (state, ))
                        value_299 = _roots.keep(value_298())
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        value_301 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_295, value_296, value_297, value_300)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_302 = local_t2p_l14930_e41639c863_14
                        if value_302.tag != 7:
                            raise PortableFault(1, None)
                        value_303 = value_302._read(0)
                        _stmt_stack[-1].append(value_303)
                        value_304 = _Cell(value_303)
                        _stmt_stack[-1].append(value_304)
                        value_305 = _Cell("UTC")
                        _stmt_stack[-1].append(value_305)
                        value_306 = _Cell(7.0)
                        _stmt_stack[-1].append(value_306)
                        def value_307():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_307()
                            return _Function(fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87, invoke, clone, state._function_code(fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87), (state, ))
                        value_308 = _roots.keep(value_307())
                        value_309 = _Cell(value_308)
                        _stmt_stack[-1].append(value_309)
                        value_310 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_304, value_305, value_306, value_309)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_311 = local_t2p_l14930_e41639c863_14
                        if value_311.tag != 7:
                            raise PortableFault(1, None)
                        value_312 = value_311._read(0)
                        _stmt_stack[-1].append(value_312)
                        value_313 = _Cell(value_312)
                        _stmt_stack[-1].append(value_313)
                        value_314 = _Cell("Date")
                        _stmt_stack[-1].append(value_314)
                        value_315 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_313, value_314)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_316 = local_t2p_l14930_e41639c863_14
                value_317 = _storage._copy_722c8d56560652(value_316, False)
                _roots.operands[0].append(value_317)
                return value_317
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

def fn_t2p_rt_date_ts_t2p_static_fn_13970____4a0bb01136(state, local_t2p_l14944_2bc8c783ec_0, local_t2p_l14945_217cdcef85_1, local_t2p_l14946_9f0c43d8f1_2):
    "Generated function: fn_t2p_rt_date_ts_t2p_static_fn_13970____4a0bb01136"
    with state._heap.frame(state, (local_t2p_l14944_2bc8c783ec_0, local_t2p_l14945_217cdcef85_1, local_t2p_l14946_9f0c43d8f1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14945_217cdcef85_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l14946_9f0c43d8f1_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l14944_2bc8c783ec_0.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_date_ts_setClock_3014____2057165acf(state, value_6, value_8, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_date_ts_t2p_static_fn_14120____2e39a32938(state, local_t2p_l14947_52baea413a_0, local_t2p_l14948_c074f964d9_1, local_t2p_l14949_96781ede44_2):
    "Generated function: fn_t2p_rt_date_ts_t2p_static_fn_14120____2e39a32938"
    with state._heap.frame(state, (local_t2p_l14947_52baea413a_0, local_t2p_l14948_c074f964d9_1, local_t2p_l14949_96781ede44_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14948_c074f964d9_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l14949_96781ede44_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l14947_52baea413a_0.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_date_ts_setClock_3014____2057165acf(state, value_6, value_8, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_date_ts_t2p_static_fn_14832____fd8c7aa48a(state, local_t2p_l14950_f14c76aa11_0, local_t2p_l14951_21afdd0a56_1, local_t2p_l14952_6c244f35d6_2):
    "Generated function: fn_t2p_rt_date_ts_t2p_static_fn_14832____fd8c7aa48a"
    with state._heap.frame(state, (local_t2p_l14950_f14c76aa11_0, local_t2p_l14951_21afdd0a56_1, local_t2p_l14952_6c244f35d6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14951_21afdd0a56_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l14950_f14c76aa11_0.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_date_ts_readField_4007____518ffa331b(state, value_6, value_8, value_9)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_date_ts_t2p_static_fn_15174____06e0150252(state, local_t2p_l14953_93aff30551_0, local_t2p_l14954_f793cca34f_1, local_t2p_l14955_5ab7be2417_2):
    "Generated function: fn_t2p_rt_date_ts_t2p_static_fn_15174____06e0150252"
    with state._heap.frame(state, (local_t2p_l14953_93aff30551_0, local_t2p_l14954_f793cca34f_1, local_t2p_l14955_5ab7be2417_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14954_f793cca34f_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l14953_93aff30551_0.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l14953_93aff30551_0.get()
                value_10 = value_9 != 7.0
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_date_ts_readField_4007____518ffa331b(state, value_6, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5 = False
def fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5(state, local_t2p_l14956_c3e76277a6_0, local_t2p_l14957_94b61c9106_1):
    "Generated function: fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5"
    global _linked_fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5, unit_302496467c1c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5 = True
    with state._heap.frame(state, (local_t2p_l14956_c3e76277a6_0, local_t2p_l14957_94b61c9106_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostWallMillisecond_833da7671b(state)
                value_4 = value_3
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_4,))
                _stmt_stack[-1].append(value_5)
                state._heap.poll()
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

_linked_fn_t2p_rt_date_ts_constructorCache_1096___i_c58efd8082 = False
def fn_t2p_rt_date_ts_constructorCache_1096___i_c58efd8082(state):
    "Generated function: fn_t2p_rt_date_ts_constructorCache_1096___i_c58efd8082"
    global _linked_fn_t2p_rt_date_ts_constructorCache_1096___i_c58efd8082, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_constructorCache_1096___i_c58efd8082:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_constructorCache_1096___i_c58efd8082 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_date_ts_weekdays_5208___initializ_35313facf0(state):
    "Generated function: fn_t2p_rt_date_ts_weekdays_5208___initializ_35313facf0"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat",)]
                        value_2 = _Vector(value_1, 7)
                        local_t2p_l71415_a286db0ed0_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l71415_a286db0ed0_2)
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

def fn_t2p_rt_date_ts_months_5279___initializer_893c2e6ccc(state):
    "Generated function: fn_t2p_rt_date_ts_months_5279___initializer_893c2e6ccc"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",)]
                        value_2 = _Vector(value_1, 12)
                        local_t2p_l71416_d9bf73e39d_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l71416_d9bf73e39d_2)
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

_linked_fn_t2p_rt_date_ts_t2p_u7432705f72745f646174_c272205f98 = False
def fn_t2p_rt_date_ts_t2p_u7432705f72745f646174_c272205f98(state):
    "Generated function: fn_t2p_rt_date_ts_t2p_u7432705f72745f646174_c272205f98"
    global _linked_fn_t2p_rt_date_ts_t2p_u7432705f72745f646174_c272205f98, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_t2p_u7432705f72745f646174_c272205f98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_t2p_u7432705f72745f646174_c272205f98 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1)
                state._heap.poll()
                _roots.operands[0].append(value_1)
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

def fn_t2p_rt_date_ts_t2p_u7432705f72745f646174_f4c5926bcd(state):
    "Generated function: fn_t2p_rt_date_ts_t2p_u7432705f72745f646174_f4c5926bcd"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_date_ts_weekdays_5208___initializ_35313facf0(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

def fn_t2p_rt_date_ts_t2p_u7432705f72745f646174_a89b46f10b(state):
    "Generated function: fn_t2p_rt_date_ts_t2p_u7432705f72745f646174_a89b46f10b"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_date_ts_months_5279___initializer_893c2e6ccc(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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
