# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_date_ts_slots_1153____bc8abb92e6 = False
def fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, local_t2p_l4_683efe3e44_2):
    "Generated function: fn_t2p_rt_date_ts_slots_1153____bc8abb92e6"
    global _linked_fn_t2p_rt_date_ts_slots_1153____bc8abb92e6, unit_232313f05355, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_slots_1153____bc8abb92e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_slots_1153____bc8abb92e6 = True
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, local_t2p_l4_683efe3e44_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2_2f5406a576_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 == 7
                if value_6:
                    with _roots.heap.scope_context:
                        try:
                            value_7 = local_t2p_l2_2f5406a576_0.get()
                            if value_7.tag != 7:
                                raise PortableFault(1, None)
                            value_8 = value_7._read(0)
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                            value_11 = _storage._copy_1ace6f09ebc9cd(value_10, False)
                            local_t2p_l5_b0cb50bf84_11 = value_11
                            _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_11)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l5_b0cb50bf84_11
                            value_14 = _storage._read_tag_1ace6f09ebc9cd(value_13, _roots.operands[-1])
                            value_15 = value_14 == 2
                            if value_15:
                                try:
                                    value_16 = local_t2p_l5_b0cb50bf84_11
                                    if value_16.tag != 2:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.cells[0].get()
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
                value_18 = local_t2p_l4_683efe3e44_2.get()
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("this is not a Date object.")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_19)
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
                        value_22 = local_t2p_l3_4724bf89c3_1.get()
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l2_2f5406a576_0.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNativeReceiverError_291_6c54f1b772(state, value_21, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                    except (_Return, _Thrown) as _stmt_error:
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
                            value_27 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_27 = 0.0 / 0.0
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9325____f45c417a22(value_27)
                        local_t2p_l6_67104717c4_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l6_67104717c4_28)
                    value_31 = value_30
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
def fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1):
    "Generated function: fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9"
    global _linked_fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9 = True
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("valueOf")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_4, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_10,))
                _stmt_stack[-1].append(value_11)
                state._heap.poll()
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

_linked_fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a = False
def fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1):
    "Generated function: fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a"
    global _linked_fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a, unit_3d0c4d3b503e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a = True
    with state._heap.frame(state, (local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("setTime")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_4, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l11_3de17e38ad_7 = value_7
                _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l10_bfb1783f2d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_13)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7(state, value_15)
                local_t2p_l12_ce5cecb714_16 = value_16
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = None
                try:
                    value_20 = local_t2p_l11_3de17e38ad_7
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    value_19 = value_21
                except PortableFault as value_22:
                    value_18 = value_22
                    value_19 = None
                value_23 = local_t2p_l12_ce5cecb714_16
                if value_18 is not None:
                    raise value_18
                value_19._cell(0).value = value_23
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l12_ce5cecb714_16
                value_25 = value_24
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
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
def fn_t2p_rt_date_ts_localOffset_1815____dceba3e178(state, local_t2p_l13_7c5e0b83ce_0) -> float:
    "Generated function: fn_t2p_rt_date_ts_localOffset_1815____dceba3e178"
    global _linked_fn_t2p_rt_date_ts_localOffset_1815____dceba3e178, unit_302496467c1c, unit_ac73ed8aef22, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_date_ts_localOffset_1815____dceba3e178:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_date_ts_localOffset_1815____dceba3e178 = True
    with state._heap.frame(state, (local_t2p_l13_7c5e0b83ce_0,)) as _roots:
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
                        value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_5)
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
                value_7 = local_t2p_l13_7c5e0b83ce_0.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostLocalUtcOffsetS_d3ee42c4ad(state, value_8)
                local_t2p_l14_1e0578a88a_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l14_1e0578a88a_9
                value_12 = -(86400.0)
                value_13 = value_11 < value_12
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l14_1e0578a88a_9
                    value_16 = value_15 > 86400.0
                    value_14 = value_16
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("t2p: Date local offset exceeds the admitted one-day profile")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_17)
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
                value_19 = local_t2p_l14_1e0578a88a_9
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
def fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1):
    "Generated function: fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba"
    global _linked_fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba:
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba = True
    with state._heap.frame(state, (local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l16_0ee134e0ea_1.get()
                value_4 = not (value_3)
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l15_c11a0aeb31_0.get()
                    value_7 = _Cell(value_6)
                    _stmt_stack[-1].append(value_7)
                    value_8 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_7)
                    value_9 = not (value_8)
                    value_5 = value_9
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l15_c11a0aeb31_0.get()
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
                value_13 = local_t2p_l15_c11a0aeb31_0.get()
                value_14 = local_t2p_l15_c11a0aeb31_0.get()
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

_linked_fn_t2p_rt_date_ts_timezoneOffset_2386____d678548ebf = False
def fn_t2p_rt_date_ts_timezoneOffset_2386____d678548ebf(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1):
    "Generated function: fn_t2p_rt_date_ts_timezoneOffset_2386____d678548ebf"
    global _linked_fn_t2p_rt_date_ts_timezoneOffset_2386____d678548ebf, unit_192377749bcf, unit_d79bc5f7d0bd, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_timezoneOffset_2386____d678548ebf:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_timezoneOffset_2386____d678548ebf = True
    with state._heap.frame(state, (local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l17_abcbcd630c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_4, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                local_t2p_l19_4c1a73dcb3_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l19_4c1a73dcb3_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_12)
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        if 0.0 == 0.0:
                            value_15 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_15 = 0.0 / 0.0
                        value_16 = value_15
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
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
                value_18 = local_t2p_l19_4c1a73dcb3_9
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_date_ts_localOffset_1815____dceba3e178(state, value_19)
                value_21 = -(value_20)
                if 60.0 == 0.0:
                    value_22 = float('nan') if value_21 == 0.0 or math.isnan(value_21) else math.copysign(float('inf'), value_21 * math.copysign(1.0, 60.0))
                else:
                    value_22 = value_21 / 60.0
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_23)
                local_t2p_l20_414de710bd_24 = value_24
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l20_414de710bd_24
                value_27 = value_26 == 0.0
                if value_27:
                    value_28 = 0.0
                else:
                    value_29 = local_t2p_l20_414de710bd_24
                    value_28 = value_29
                value_30 = value_28
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_30,))
                _stmt_stack[-1].append(value_31)
                state._heap.poll()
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

_linked_fn_t2p_rt_date_ts_readField_2645____7a1221e320 = False
def fn_t2p_rt_date_ts_readField_2645____7a1221e320(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2):
    "Generated function: fn_t2p_rt_date_ts_readField_2645____7a1221e320"
    global _linked_fn_t2p_rt_date_ts_readField_2645____7a1221e320, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_readField_2645____7a1221e320:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_readField_2645____7a1221e320 = True
    with state._heap.frame(state, (local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21_5df930dc86_0.get()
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
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l23_70c7383ef8_2.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba(state, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l24_80c640f929_14 = value_14
                _roots.scopes[-1].append(local_t2p_l24_80c640f929_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l22_ac72df1520_1.get()
                value_17 = value_16 == 0.0
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l24_80c640f929_14
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                        value_21 = value_20
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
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
                value_23 = local_t2p_l22_ac72df1520_1.get()
                value_24 = value_23 == 1.0
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l24_80c640f929_14
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                        value_28 = value_27
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        state._heap.poll()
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
                value_30 = local_t2p_l22_ac72df1520_1.get()
                value_31 = value_30 == 2.0
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l24_80c640f929_14
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                        value_35 = value_34
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        state._heap.poll()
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
                value_37 = local_t2p_l22_ac72df1520_1.get()
                value_38 = value_37 == 3.0
                if value_38:
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l24_80c640f929_14
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = (value_40._fields[3].get() if value_40._addressed & (1 << 3) else value_40._fields[3])
                        value_42 = value_41
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_42,))
                        _stmt_stack[-1].append(value_43)
                        state._heap.poll()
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
                value_44 = local_t2p_l22_ac72df1520_1.get()
                value_45 = value_44 == 4.0
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l24_80c640f929_14
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = (value_47._fields[4].get() if value_47._addressed & (1 << 4) else value_47._fields[4])
                        value_49 = value_48
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        state._heap.poll()
                        _roots.operands[0].append(value_50)
                        return value_50
                    except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l22_ac72df1520_1.get()
                value_52 = value_51 == 5.0
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l24_80c640f929_14
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = (value_54._fields[5].get() if value_54._addressed & (1 << 5) else value_54._fields[5])
                        value_56 = value_55
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_56,))
                        _stmt_stack[-1].append(value_57)
                        state._heap.poll()
                        _roots.operands[0].append(value_57)
                        return value_57
                    except (_Return, _Thrown) as _stmt_error:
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
                value_58 = local_t2p_l22_ac72df1520_1.get()
                value_59 = value_58 == 6.0
                if value_59:
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l24_80c640f929_14
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = (value_61._fields[6].get() if value_61._addressed & (1 << 6) else value_61._fields[6])
                        value_63 = value_62
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_63,))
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
                value_65 = local_t2p_l24_80c640f929_14
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _stmt_stack[-1].append(value_66)
                value_67 = (value_66._fields[7].get() if value_66._addressed & (1 << 7) else value_66._fields[7])
                value_68 = value_67
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_68,))
                _stmt_stack[-1].append(value_69)
                state._heap.poll()
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_date_ts_digits_3123____277f13da14 = False
def fn_t2p_rt_date_ts_digits_3123____277f13da14(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1) -> str:
    "Generated function: fn_t2p_rt_date_ts_digits_3123____277f13da14"
    global _linked_fn_t2p_rt_date_ts_digits_3123____277f13da14, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_date_ts_digits_3123____277f13da14:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_date_ts_digits_3123____277f13da14 = True
    with state._heap.frame(state, (local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l25_e68f9c066f_0.get()
                value_4 = value_3
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_4,))
                _stmt_stack[-1].append(value_5)
                state._heap.poll()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_6)
                local_t2p_l27_bbe1d21ecf_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_9 = local_t2p_l27_bbe1d21ecf_7
                        value_10 = len(value_9.encode('utf-16-le')) // 2
                        value_11 = int(value_10) & ((1 << 64) - 1)
                        value_12 = float(value_11)
                        value_13 = local_t2p_l26_3953cfda15_1.get()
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
                            value_16 = local_t2p_l27_bbe1d21ecf_7
                            value_17 = "0" + value_16
                            local_t2p_l27_bbe1d21ecf_7 = value_17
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
                value_18 = local_t2p_l27_bbe1d21ecf_7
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

_linked_fn_t2p_rt_date_ts_iso_3284____3648d644c8 = False
def fn_t2p_rt_date_ts_iso_3284____3648d644c8(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1):
    "Generated function: fn_t2p_rt_date_ts_iso_3284____3648d644c8"
    global _linked_fn_t2p_rt_date_ts_iso_3284____3648d644c8, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_iso_3284____3648d644c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_iso_3284____3648d644c8 = True
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l28_fa5f01525c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("toISOString")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_4, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                local_t2p_l30_f4b3324412_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l30_f4b3324412_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_12)
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("Invalid time value")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_19)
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
                value_21 = local_t2p_l30_f4b3324412_9
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5(state, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l31_c45a39a612_23 = value_23
                _roots.scopes[-1].append(local_t2p_l31_c45a39a612_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l31_c45a39a612_23
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                value_28 = value_27 < 0.0
                if value_28:
                    value_30 = local_t2p_l31_c45a39a612_23
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                    value_33 = -(value_32)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(6.0)
                    _stmt_stack[-1].append(value_35)
                    value_36 = fn_t2p_rt_date_ts_digits_3123____277f13da14(state, value_34, value_35)
                    value_37 = "-" + value_36
                    value_29 = value_37
                else:
                    value_38 = local_t2p_l31_c45a39a612_23
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                    value_41 = value_40 > 9999.0
                    if value_41:
                        value_43 = local_t2p_l31_c45a39a612_23
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(6.0)
                        _stmt_stack[-1].append(value_47)
                        value_48 = fn_t2p_rt_date_ts_digits_3123____277f13da14(state, value_46, value_47)
                        value_49 = "+" + value_48
                        value_42 = value_49
                    else:
                        value_50 = local_t2p_l31_c45a39a612_23
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(4.0)
                        _stmt_stack[-1].append(value_54)
                        value_55 = fn_t2p_rt_date_ts_digits_3123____277f13da14(state, value_53, value_54)
                        value_42 = value_55
                    value_29 = value_42
                local_t2p_l32_adacdc6612_55 = value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l32_adacdc6612_55
                value_58 = value_57 + "-"
                value_59 = local_t2p_l31_c45a39a612_23
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59.get()
                _stmt_stack[-1].append(value_60)
                value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
                value_62 = value_61 + 1.0
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(2.0)
                _stmt_stack[-1].append(value_64)
                value_65 = fn_t2p_rt_date_ts_digits_3123____277f13da14(state, value_63, value_64)
                value_66 = value_58 + value_65
                value_67 = value_66 + "-"
                value_68 = local_t2p_l31_c45a39a612_23
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[2].get() if value_69._addressed & (1 << 2) else value_69._fields[2])
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(2.0)
                _stmt_stack[-1].append(value_72)
                value_73 = fn_t2p_rt_date_ts_digits_3123____277f13da14(state, value_71, value_72)
                value_74 = value_67 + value_73
                value_75 = value_74 + "T"
                value_76 = local_t2p_l31_c45a39a612_23
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _stmt_stack[-1].append(value_77)
                value_78 = (value_77._fields[4].get() if value_77._addressed & (1 << 4) else value_77._fields[4])
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(2.0)
                _stmt_stack[-1].append(value_80)
                value_81 = fn_t2p_rt_date_ts_digits_3123____277f13da14(state, value_79, value_80)
                value_82 = value_75 + value_81
                value_83 = value_82 + ":"
                value_84 = local_t2p_l31_c45a39a612_23
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84.get()
                _stmt_stack[-1].append(value_85)
                value_86 = (value_85._fields[5].get() if value_85._addressed & (1 << 5) else value_85._fields[5])
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(2.0)
                _stmt_stack[-1].append(value_88)
                value_89 = fn_t2p_rt_date_ts_digits_3123____277f13da14(state, value_87, value_88)
                value_90 = value_83 + value_89
                value_91 = value_90 + ":"
                value_92 = local_t2p_l31_c45a39a612_23
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                _stmt_stack[-1].append(value_93)
                value_94 = (value_93._fields[6].get() if value_93._addressed & (1 << 6) else value_93._fields[6])
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(2.0)
                _stmt_stack[-1].append(value_96)
                value_97 = fn_t2p_rt_date_ts_digits_3123____277f13da14(state, value_95, value_96)
                value_98 = value_91 + value_97
                value_99 = value_98 + "."
                value_100 = local_t2p_l31_c45a39a612_23
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100.get()
                _stmt_stack[-1].append(value_101)
                value_102 = (value_101._fields[7].get() if value_101._addressed & (1 << 7) else value_101._fields[7])
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(3.0)
                _stmt_stack[-1].append(value_104)
                value_105 = fn_t2p_rt_date_ts_digits_3123____277f13da14(state, value_103, value_104)
                value_106 = value_99 + value_105
                value_107 = value_106 + "Z"
                value_108 = value_107
                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
                _stmt_stack[-1].append(value_109)
                state._heap.poll()
                _roots.operands[0].append(value_109)
                return value_109
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_date_ts_utc_4019____82121b6c7f = False
def fn_t2p_rt_date_ts_utc_4019____82121b6c7f(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1):
    "Generated function: fn_t2p_rt_date_ts_utc_4019____82121b6c7f"
    global _linked_fn_t2p_rt_date_ts_utc_4019____82121b6c7f, unit_d79bc5f7d0bd, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_utc_4019____82121b6c7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_utc_4019____82121b6c7f = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l33_2273933e52_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("toUTCString")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_4, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                local_t2p_l35_b2aa569bbd_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l35_b2aa569bbd_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_12)
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = "Invalid Date"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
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
                value_17 = local_t2p_l35_b2aa569bbd_9
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5(state, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l36_817f2a98e4_19 = value_19
                _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l36_817f2a98e4_19
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                value_24 = value_23 < 0.0
                if value_24:
                    value_26 = local_t2p_l36_817f2a98e4_19
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    _stmt_stack[-1].append(value_27)
                    value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                    value_29 = -(value_28)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(4.0)
                    _stmt_stack[-1].append(value_31)
                    value_32 = fn_t2p_rt_date_ts_digits_3123____277f13da14(state, value_30, value_31)
                    value_33 = "-" + value_32
                    value_25 = value_33
                else:
                    value_34 = local_t2p_l36_817f2a98e4_19
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(4.0)
                    _stmt_stack[-1].append(value_38)
                    value_39 = fn_t2p_rt_date_ts_digits_3123____277f13da14(state, value_37, value_38)
                    value_25 = value_39
                local_t2p_l37_91a9f6584d_39 = value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = state.global_t2p_rt_date_ts_weekdays_3846____948304dacc.get()
                _stmt_stack[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l36_817f2a98e4_19
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[3].get() if value_44._addressed & (1 << 3) else value_44._fields[3])
                value_46 = value_45
                if math.isnan(value_46):
                    value_46 = 0
                elif math.isinf(value_46):
                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                else:
                    value_46 = int(value_46)
                value_47 = int(value_46) & ((1 << 64) - 1)
                if value_47 < 0 or value_47 >= len(value_42.cells):
                    raise PortableFault(1, None)
                value_48 = value_42.cells[value_47].get()
                value_49 = value_48 + ", "
                value_50 = local_t2p_l36_817f2a98e4_19
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = (value_51._fields[2].get() if value_51._addressed & (1 << 2) else value_51._fields[2])
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(2.0)
                _stmt_stack[-1].append(value_54)
                value_55 = fn_t2p_rt_date_ts_digits_3123____277f13da14(state, value_53, value_54)
                value_56 = value_49 + value_55
                value_57 = value_56 + " "
                value_58 = state.global_t2p_rt_date_ts_months_3917____2c11a4df4e.get()
                _stmt_stack[-1].append(value_58)
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l36_817f2a98e4_19
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                value_63 = value_62
                if math.isnan(value_63):
                    value_63 = 0
                elif math.isinf(value_63):
                    value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                else:
                    value_63 = int(value_63)
                value_64 = int(value_63) & ((1 << 64) - 1)
                if value_64 < 0 or value_64 >= len(value_59.cells):
                    raise PortableFault(1, None)
                value_65 = value_59.cells[value_64].get()
                value_66 = value_57 + value_65
                value_67 = value_66 + " "
                value_68 = local_t2p_l37_91a9f6584d_39
                value_69 = value_67 + value_68
                value_70 = value_69 + " "
                value_71 = local_t2p_l36_817f2a98e4_19
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                _stmt_stack[-1].append(value_72)
                value_73 = (value_72._fields[4].get() if value_72._addressed & (1 << 4) else value_72._fields[4])
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(2.0)
                _stmt_stack[-1].append(value_75)
                value_76 = fn_t2p_rt_date_ts_digits_3123____277f13da14(state, value_74, value_75)
                value_77 = value_70 + value_76
                value_78 = value_77 + ":"
                value_79 = local_t2p_l36_817f2a98e4_19
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79.get()
                _stmt_stack[-1].append(value_80)
                value_81 = (value_80._fields[5].get() if value_80._addressed & (1 << 5) else value_80._fields[5])
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(2.0)
                _stmt_stack[-1].append(value_83)
                value_84 = fn_t2p_rt_date_ts_digits_3123____277f13da14(state, value_82, value_83)
                value_85 = value_78 + value_84
                value_86 = value_85 + ":"
                value_87 = local_t2p_l36_817f2a98e4_19
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87.get()
                _stmt_stack[-1].append(value_88)
                value_89 = (value_88._fields[6].get() if value_88._addressed & (1 << 6) else value_88._fields[6])
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(2.0)
                _stmt_stack[-1].append(value_91)
                value_92 = fn_t2p_rt_date_ts_digits_3123____277f13da14(state, value_90, value_91)
                value_93 = value_86 + value_92
                value_94 = value_93 + " GMT"
                value_95 = value_94
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                _stmt_stack[-1].append(value_96)
                state._heap.poll()
                _roots.operands[0].append(value_96)
                return value_96
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_date_ts_localeDate_4781____ecbb00bf49 = False
def fn_t2p_rt_date_ts_localeDate_4781____ecbb00bf49(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1):
    "Generated function: fn_t2p_rt_date_ts_localeDate_4781____ecbb00bf49"
    global _linked_fn_t2p_rt_date_ts_localeDate_4781____ecbb00bf49, unit_0a6bd290a948, unit_192377749bcf, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_localeDate_4781____ecbb00bf49:
        from pcc_js.runtime.units.runtime_source import intl_date_time_format_67e5d5357d as unit_0a6bd290a948
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_localeDate_4781____ecbb00bf49 = True
    with state._heap.frame(state, (local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l38_1ba6fabe56_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("toLocaleDateString")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_4, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                local_t2p_l40_8779ef86a9_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l39_f5e4bdac94_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l41_2e65edf862_14 = value_14
                _roots.scopes[-1].append(local_t2p_l41_2e65edf862_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l40_8779ef86a9_9
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_17)
                value_19 = not (value_18)
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = "Invalid Date"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        state._heap.poll()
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
                value_22 = local_t2p_l41_2e65edf862_14
                value_23 = value_22.tag
                value_24 = value_23 != 4
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l41_2e65edf862_14
                    if value_26.tag != 4:
                        raise PortableFault(1, None)
                    value_27 = value_26._read(0)
                    value_28 = value_27 != "en-US-u-ca-indian"
                    value_25 = value_28
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_29 = _Cell("t2p: Date.prototype.toLocaleDateString in this locale is not translated yet")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_29)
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
                value_31 = local_t2p_l39_f5e4bdac94_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(1.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_0f8aba8d5d(state, value_35)
                value_37 = value_36 != "UTC"
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_38 = _Cell("t2p: Date.prototype.toLocaleDateString outside UTC is not translated yet")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_38)
                        _stmt_stack[-1].append(value_39)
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
                value_40 = local_t2p_l40_8779ef86a9_9
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5(state, value_41)
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                local_t2p_l42_cf6373f4d7_44 = value_44
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l40_8779ef86a9_9
                if 86400000.0 == 0.0:
                    value_47 = float('nan') if value_46 == 0.0 or math.isnan(value_46) else math.copysign(float('inf'), value_46 * math.copysign(1.0, 86400000.0))
                else:
                    value_47 = value_46 / 86400000.0
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_48)
                value_50 = local_t2p_l42_cf6373f4d7_44
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb(state, value_51)
                value_53 = value_49 - value_52
                value_54 = value_53 - 80.0
                local_t2p_l43_afdf41e8b9_54 = value_54
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l43_afdf41e8b9_54
                value_57 = value_56 < 0.0
                if value_57:
                    try:
                        value_58 = local_t2p_l42_cf6373f4d7_44
                        value_59 = value_58 - 1.0
                        local_t2p_l42_cf6373f4d7_44 = value_59
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l43_afdf41e8b9_54
                        value_61 = local_t2p_l42_cf6373f4d7_44
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateLeap_864____c6ed6e7346(state, value_62)
                        if value_63:
                            value_64 = 366.0
                        else:
                            value_64 = 365.0
                        value_65 = value_60 + value_64
                        local_t2p_l43_afdf41e8b9_54 = value_65
                    except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l42_cf6373f4d7_44
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateLeap_864____c6ed6e7346(state, value_67)
                if value_68:
                    value_69 = 31.0
                else:
                    value_69 = 30.0
                local_t2p_l44_98e87f3811_69 = value_69
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l45_43479e4ff3_70 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_72 = local_t2p_l43_afdf41e8b9_54
                value_73 = local_t2p_l44_98e87f3811_69
                value_74 = value_72 >= value_73
                if value_74:
                    try:
                        value_75 = local_t2p_l43_afdf41e8b9_54
                        value_76 = local_t2p_l44_98e87f3811_69
                        value_77 = value_75 - value_76
                        local_t2p_l43_afdf41e8b9_54 = value_77
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l43_afdf41e8b9_54
                        value_79 = value_78 < 155.0
                        if value_79:
                            value_81 = local_t2p_l43_afdf41e8b9_54
                            if 31.0 == 0.0:
                                value_82 = float('nan') if value_81 == 0.0 or math.isnan(value_81) else math.copysign(float('inf'), value_81 * math.copysign(1.0, 31.0))
                            else:
                                value_82 = value_81 / 31.0
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_83)
                            value_85 = 2.0 + value_84
                            value_80 = value_85
                        else:
                            value_86 = local_t2p_l43_afdf41e8b9_54
                            value_87 = value_86 - 155.0
                            if 30.0 == 0.0:
                                value_88 = float('nan') if value_87 == 0.0 or math.isnan(value_87) else math.copysign(float('inf'), value_87 * math.copysign(1.0, 30.0))
                            else:
                                value_88 = value_87 / 30.0
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_89)
                            value_91 = 7.0 + value_90
                            value_80 = value_91
                        local_t2p_l45_43479e4ff3_70 = value_80
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l43_afdf41e8b9_54
                        value_93 = value_92 < 155.0
                        if value_93:
                            value_95 = local_t2p_l43_afdf41e8b9_54
                            if 31.0 == 0.0:
                                value_96 = float('nan')
                            else:
                                try:
                                    value_96 = math.fmod(value_95, 31.0)
                                except ValueError:
                                    value_96 = float('nan')
                            value_94 = value_96
                        else:
                            value_97 = local_t2p_l43_afdf41e8b9_54
                            value_98 = value_97 - 155.0
                            if 30.0 == 0.0:
                                value_99 = float('nan')
                            else:
                                try:
                                    value_99 = math.fmod(value_98, 30.0)
                                except ValueError:
                                    value_99 = float('nan')
                            value_94 = value_99
                        local_t2p_l43_afdf41e8b9_54 = value_94
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_100 = local_t2p_l45_43479e4ff3_70
                        local_t2p_l46_1d7e83e9bb_100 = value_100
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = local_t2p_l46_1d7e83e9bb_100
                    value_103 = value_102 == 0.0
                    if value_103:
                        value_104 = "0"
                    else:
                        value_105 = local_t2p_l46_1d7e83e9bb_100
                        value_106 = _roots.keep(_t2p_float_text(value_105, 64, "Decimal"))
                        value_104 = value_106
                    value_107 = _roots.keep(value_104)
                value_108 = value_107 + "/"
                with _roots.heap.scope_context:
                    try:
                        value_109 = local_t2p_l43_afdf41e8b9_54
                        value_110 = value_109 + 1.0
                        local_t2p_l47_e24738c294_110 = value_110
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_112 = local_t2p_l47_e24738c294_110
                    value_113 = value_112 == 0.0
                    if value_113:
                        value_114 = "0"
                    else:
                        value_115 = local_t2p_l47_e24738c294_110
                        value_116 = _roots.keep(_t2p_float_text(value_115, 64, "Decimal"))
                        value_114 = value_116
                    value_117 = _roots.keep(value_114)
                value_118 = value_108 + value_117
                value_119 = value_118 + "/"
                with _roots.heap.scope_context:
                    try:
                        value_120 = local_t2p_l42_cf6373f4d7_44
                        value_121 = value_120 - 78.0
                        local_t2p_l48_6e13c3f6c3_121 = value_121
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_123 = local_t2p_l48_6e13c3f6c3_121
                    value_124 = value_123 == 0.0
                    if value_124:
                        value_125 = "0"
                    else:
                        value_126 = local_t2p_l48_6e13c3f6c3_121
                        value_127 = _roots.keep(_t2p_float_text(value_126, 64, "Decimal"))
                        value_125 = value_127
                    value_128 = _roots.keep(value_125)
                value_129 = value_119 + value_128
                value_130 = value_129 + " Śaka"
                value_131 = value_130
                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                _stmt_stack[-1].append(value_132)
                state._heap.poll()
                _roots.operands[0].append(value_132)
                return value_132
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_date_ts_toJSON_5766____880b8c7367 = False
def fn_t2p_rt_date_ts_toJSON_5766____880b8c7367(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1):
    "Generated function: fn_t2p_rt_date_ts_toJSON_5766____880b8c7367"
    global _linked_fn_t2p_rt_date_ts_toJSON_5766____880b8c7367, unit_232313f05355, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e9780ac52faa, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_date_ts_toJSON_5766____880b8c7367:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_date_ts_toJSON_5766____880b8c7367 = True
    with state._heap.frame(state, (local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l49_dfa465f779_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 1
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l49_dfa465f779_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 == 0
                    value_6 = value_9
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("Cannot convert undefined or null to object")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_10)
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
                value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005(state)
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
                        value_16 = local_t2p_l49_dfa465f779_0.get()
                        value_17 = _Cell(value_16)
                        value_18 = _Vector([value_17], 1)
                        local_t2p_l51_495981ac44_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l51_495981ac44_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_13, value_15, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l52_4223434bf1_23 = value_23
                _roots.scopes[-1].append(local_t2p_l52_4223434bf1_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l52_4223434bf1_23
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("number")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l53_5fc9cb59f5_28 = value_28
                _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l53_5fc9cb59f5_28
                value_31 = value_30.tag
                value_32 = value_31 == 3
                value_33 = value_32
                if value_32:
                    value_34 = local_t2p_l53_5fc9cb59f5_28
                    if value_34.tag != 3:
                        raise PortableFault(1, None)
                    value_35 = value_34._read(0)
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_36)
                    value_38 = not (value_37)
                    value_33 = value_38
                if value_33:
                    try:
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _roots.operands[0].append(value_39)
                        return value_39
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
                value_40 = local_t2p_l52_4223434bf1_23
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("toISOString")
                _stmt_stack[-1].append(value_42)
                value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l54_0591951947_43 = value_43
                _roots.scopes[-1].append(local_t2p_l54_0591951947_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l54_0591951947_43
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_46)
                value_48 = not (value_47)
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_49 = _Cell("toISOString is not a function")
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_49)
                        _stmt_stack[-1].append(value_50)
                        _roots.operands[0].append(value_50)
                        return value_50
                    except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l54_0591951947_43
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l52_4223434bf1_23
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                with _roots.heap.scope_context:
                    try:
                        value_55 = _Vector([], 0)
                        local_t2p_l55_88de113ff7_55 = _roots.bind(_Cell(value_55))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l55_88de113ff7_55)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_52, value_54, value_59)
                _stmt_stack[-1].append(value_60)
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

_linked_fn_t2p_rt_date_ts_toPrimitive_6327____809f2bc2e6 = False
def fn_t2p_rt_date_ts_toPrimitive_6327____809f2bc2e6(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1):
    "Generated function: fn_t2p_rt_date_ts_toPrimitive_6327____809f2bc2e6"
    global _linked_fn_t2p_rt_date_ts_toPrimitive_6327____809f2bc2e6, unit_232313f05355, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_date_ts_toPrimitive_6327____809f2bc2e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_date_ts_toPrimitive_6327____809f2bc2e6 = True
    with state._heap.frame(state, (local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l56_3eec12e389_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsNativeReceiverLabel_292_f2c1dde707(state, value_7)
                        value_9 = "Method Date.prototype [ @@toPrimitive ] called on incompatible receiver " + value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_10)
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
                value_12 = local_t2p_l57_b6d032597d_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l58_6c79e4146d_15 = value_15
                _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l58_6c79e4146d_15
                value_18 = value_17.tag
                value_19 = value_18 == 4
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l58_6c79e4146d_15
                        if value_20.tag != 4:
                            raise PortableFault(1, None)
                        value_21 = value_20._read(0)
                        value_22 = value_21 == "number"
                        if value_22:
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l56_3eec12e389_0.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(False)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_124_533d1bf8f1(state, value_24, value_25)
                                _stmt_stack[-1].append(value_26)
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
                        value_27 = local_t2p_l58_6c79e4146d_15
                        if value_27.tag != 4:
                            raise PortableFault(1, None)
                        value_28 = value_27._read(0)
                        value_29 = value_28 == "string"
                        value_30 = value_29
                        if not value_29:
                            value_31 = local_t2p_l58_6c79e4146d_15
                            if value_31.tag != 4:
                                raise PortableFault(1, None)
                            value_32 = value_31._read(0)
                            value_33 = value_32 == "default"
                            value_30 = value_33
                        if value_30:
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l56_3eec12e389_0.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(True)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_124_533d1bf8f1(state, value_35, value_36)
                                _stmt_stack[-1].append(value_37)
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
                        value_38 = local_t2p_l58_6c79e4146d_15
                        if value_38.tag != 4:
                            raise PortableFault(1, None)
                        value_39 = value_38._read(0)
                        value_40 = "Invalid hint: " + value_39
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
            _stmt_stack.append([])
            try:
                value_43 = _Cell("t2p: Date toPrimitive non-string hint diagnostics need native inspection")
                _stmt_stack[-1].append(value_43)
                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_43)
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

def fn_t2p_rt_date_ts_number_7007____fde41ebddb(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2) -> float:
    "Generated function: fn_t2p_rt_date_ts_number_7007____fde41ebddb"
    with state._heap.frame(state, (local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l60_9f8a8b22eb_1.get()
                value_5 = local_t2p_l61_2f58a2b6a6_2.get()
                value_6 = value_4 + value_5
                value_7 = local_t2p_l59_1390630493_0.get()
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
                local_t2p_l62_b3013a9588_13 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_15 = local_t2p_l60_9f8a8b22eb_1.get()
                    local_t2p_l63_db453540ac_15 = value_15
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l63_db453540ac_15
                            value_18 = local_t2p_l60_9f8a8b22eb_1.get()
                            value_19 = local_t2p_l61_2f58a2b6a6_2.get()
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
                                value_23 = local_t2p_l59_1390630493_0.get()
                                _stmt_stack[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l63_db453540ac_15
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
                                    value_31 = local_t2p_l59_1390630493_0.get()
                                    _stmt_stack[-1].append(value_31)
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l63_db453540ac_15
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
                                value_39 = local_t2p_l62_b3013a9588_13
                                value_40 = value_39 * 10.0
                                value_41 = local_t2p_l59_1390630493_0.get()
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                value_43 = local_t2p_l63_db453540ac_15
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
                                local_t2p_l62_b3013a9588_13 = value_48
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
                                value_49 = local_t2p_l63_db453540ac_15
                                value_50 = value_49 + 1.0
                                local_t2p_l63_db453540ac_15 = value_50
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
                value_51 = local_t2p_l62_b3013a9588_13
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

_linked_fn_t2p_rt_date_ts_outsideIso_7288____b731529784 = False
def fn_t2p_rt_date_ts_outsideIso_7288____b731529784(state) -> float:
    "Generated function: fn_t2p_rt_date_ts_outsideIso_7288____b731529784"
    global _linked_fn_t2p_rt_date_ts_outsideIso_7288____b731529784, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_date_ts_outsideIso_7288____b731529784:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_date_ts_outsideIso_7288____b731529784 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: Date parsing outside the ECMAScript date-time format needs V8's legacy parser")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_1)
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

_linked_fn_t2p_rt_date_ts_parse_7743____d234525706 = False
def fn_t2p_rt_date_ts_parse_7743____d234525706(state, local_t2p_l64_adcd6ff785_0) -> float:
    "Generated function: fn_t2p_rt_date_ts_parse_7743____d234525706"
    global _linked_fn_t2p_rt_date_ts_parse_7743____d234525706, unit_ac73ed8aef22, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_parse_7743____d234525706:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_parse_7743____d234525706 = True
    with state._heap.frame(state, (local_t2p_l64_adcd6ff785_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l64_adcd6ff785_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l65_f9c133897b_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l65_f9c133897b_5)
                    value_8 = value_7
                local_t2p_l66_5e235f308e_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l66_5e235f308e_8.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                local_t2p_l67_c324e1f797_14 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l67_c324e1f797_14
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
                local_t2p_l68_7c1e8a52bd_18 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l69_b7c6e616fa_19 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l70_df915044d4_20 = 4.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l66_5e235f308e_8.get()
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
                    value_29 = local_t2p_l66_5e235f308e_8.get()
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
                        value_35 = local_t2p_l66_5e235f308e_8.get()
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
                        local_t2p_l69_b7c6e616fa_19 = value_41
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l68_7c1e8a52bd_18 = 1.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l70_df915044d4_20 = 6.0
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
                value_43 = local_t2p_l66_5e235f308e_8.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l68_7c1e8a52bd_18
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l70_df915044d4_20
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = fn_t2p_rt_date_ts_number_7007____fde41ebddb(state, value_44, value_46, value_48)
                local_t2p_l71_410ee583b3_49 = value_49
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l71_410ee583b3_49
                value_52 = value_51 < 0.0
                value_53 = value_52
                if not value_52:
                    value_54 = local_t2p_l69_b7c6e616fa_19
                    value_55 = value_54 < 0.0
                    value_56 = value_55
                    if value_55:
                        value_57 = local_t2p_l71_410ee583b3_49
                        value_58 = value_57 == 0.0
                        value_56 = value_58
                    value_53 = value_56
                if value_53:
                    _stmt_stack.append([])
                    try:
                        value_59 = fn_t2p_rt_date_ts_outsideIso_7288____b731529784(state)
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
                value_60 = local_t2p_l68_7c1e8a52bd_18
                value_61 = local_t2p_l70_df915044d4_20
                value_62 = value_60 + value_61
                local_t2p_l68_7c1e8a52bd_18 = value_62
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
                        local_t2p_l72_8a8b358134_65 = _roots.bind(_Cell(value_65))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_67 = _roots.keep(local_t2p_l72_8a8b358134_65)
                    value_68 = value_67
                local_t2p_l73_0c46b7f83c_68 = value_68
                _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l74_dfd2936577_69 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_71 = local_t2p_l74_dfd2936577_69
                            value_72 = value_71 < 2.0
                            value_73 = value_72
                            if value_72:
                                value_74 = local_t2p_l68_7c1e8a52bd_18
                                value_75 = local_t2p_l67_c324e1f797_14
                                value_76 = value_74 < value_75
                                value_73 = value_76
                            value_77 = value_73
                            if value_73:
                                value_78 = local_t2p_l66_5e235f308e_8.get()
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78.get()
                                value_80 = local_t2p_l68_7c1e8a52bd_18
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
                                    value_88 = local_t2p_l73_0c46b7f83c_68
                                    if value_88 is None:
                                        raise PortableFault(1, None)
                                    value_89 = value_88.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_87 = value_89
                                except PortableFault as value_90:
                                    value_86 = value_90
                                    value_87 = None
                                value_91 = local_t2p_l74_dfd2936577_69
                                value_92 = value_91
                                if math.isnan(value_92):
                                    value_92 = 0
                                elif math.isinf(value_92):
                                    value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                else:
                                    value_92 = int(value_92)
                                value_93 = int(value_92) & ((1 << 64) - 1)
                                value_94 = local_t2p_l66_5e235f308e_8.get()
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = local_t2p_l68_7c1e8a52bd_18
                                value_97 = value_96 + 1.0
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell(2.0)
                                _stmt_stack[-1].append(value_99)
                                value_100 = fn_t2p_rt_date_ts_number_7007____fde41ebddb(state, value_95, value_98, value_99)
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
                                value_101 = local_t2p_l73_0c46b7f83c_68
                                if value_101 is None:
                                    raise PortableFault(1, None)
                                value_102 = value_101.get()
                                _stmt_stack[-1].append(value_102)
                                value_103 = local_t2p_l74_dfd2936577_69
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
                                        value_108 = fn_t2p_rt_date_ts_outsideIso_7288____b731529784(state)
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
                                value_109 = local_t2p_l68_7c1e8a52bd_18
                                value_110 = value_109 + 3.0
                                local_t2p_l68_7c1e8a52bd_18 = value_110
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
                                value_111 = local_t2p_l74_dfd2936577_69
                                value_112 = value_111 + 1.0
                                local_t2p_l74_dfd2936577_69 = value_112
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
                local_t2p_l75_8904cfc5f1_112 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l76_7abea40ec6_113 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_115 = local_t2p_l73_0c46b7f83c_68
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
                    value_122 = local_t2p_l73_0c46b7f83c_68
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
                    value_129 = local_t2p_l73_0c46b7f83c_68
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
                    value_136 = local_t2p_l73_0c46b7f83c_68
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
                local_t2p_l77_93acd82ba8_141 = value_135
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_143 = local_t2p_l68_7c1e8a52bd_18
                value_144 = local_t2p_l67_c324e1f797_14
                value_145 = value_143 < value_144
                if value_145:
                    _stmt_stack.append([])
                    try:
                        value_146 = local_t2p_l66_5e235f308e_8.get()
                        _stmt_stack[-1].append(value_146)
                        if value_146 is None:
                            raise PortableFault(1, None)
                        value_147 = value_146.get()
                        _stmt_stack[-1].append(value_147)
                        value_148 = local_t2p_l68_7c1e8a52bd_18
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
                                value_153 = fn_t2p_rt_date_ts_outsideIso_7288____b731529784(state)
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
                        value_154 = local_t2p_l66_5e235f308e_8.get()
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = local_t2p_l68_7c1e8a52bd_18
                        value_157 = value_156 + 1.0
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(2.0)
                        _stmt_stack[-1].append(value_159)
                        value_160 = fn_t2p_rt_date_ts_number_7007____fde41ebddb(state, value_155, value_158, value_159)
                        local_t2p_l78_74f2c69a00_160 = value_160
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_162 = local_t2p_l66_5e235f308e_8.get()
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = local_t2p_l68_7c1e8a52bd_18
                        value_165 = value_164 + 4.0
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(2.0)
                        _stmt_stack[-1].append(value_167)
                        value_168 = fn_t2p_rt_date_ts_number_7007____fde41ebddb(state, value_163, value_166, value_167)
                        local_t2p_l79_e582939d8a_168 = value_168
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_170 = local_t2p_l78_74f2c69a00_160
                        value_171 = value_170 < 0.0
                        value_172 = value_171
                        if not value_171:
                            value_173 = local_t2p_l79_e582939d8a_168
                            value_174 = value_173 < 0.0
                            value_172 = value_174
                        value_175 = value_172
                        if not value_172:
                            value_176 = local_t2p_l66_5e235f308e_8.get()
                            _stmt_stack[-1].append(value_176)
                            if value_176 is None:
                                raise PortableFault(1, None)
                            value_177 = value_176.get()
                            _stmt_stack[-1].append(value_177)
                            value_178 = local_t2p_l68_7c1e8a52bd_18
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
                                value_184 = fn_t2p_rt_date_ts_outsideIso_7288____b731529784(state)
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
                        value_185 = local_t2p_l68_7c1e8a52bd_18
                        value_186 = value_185 + 6.0
                        local_t2p_l68_7c1e8a52bd_18 = value_186
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l80_57d75c6e32_186 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l81_ac80d6242e_187 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_189 = local_t2p_l68_7c1e8a52bd_18
                        value_190 = local_t2p_l67_c324e1f797_14
                        value_191 = value_189 < value_190
                        value_192 = value_191
                        if value_191:
                            value_193 = local_t2p_l66_5e235f308e_8.get()
                            _stmt_stack[-1].append(value_193)
                            if value_193 is None:
                                raise PortableFault(1, None)
                            value_194 = value_193.get()
                            _stmt_stack[-1].append(value_194)
                            value_195 = local_t2p_l68_7c1e8a52bd_18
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
                                value_200 = local_t2p_l66_5e235f308e_8.get()
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = local_t2p_l68_7c1e8a52bd_18
                                value_203 = value_202 + 1.0
                                value_204 = _Cell(value_203)
                                _stmt_stack[-1].append(value_204)
                                value_205 = _Cell(2.0)
                                _stmt_stack[-1].append(value_205)
                                value_206 = fn_t2p_rt_date_ts_number_7007____fde41ebddb(state, value_201, value_204, value_205)
                                local_t2p_l80_57d75c6e32_186 = value_206
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_207 = local_t2p_l80_57d75c6e32_186
                                value_208 = value_207 < 0.0
                                if value_208:
                                    _stmt_stack.append([])
                                    try:
                                        value_209 = fn_t2p_rt_date_ts_outsideIso_7288____b731529784(state)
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
                                value_210 = local_t2p_l68_7c1e8a52bd_18
                                value_211 = value_210 + 3.0
                                local_t2p_l68_7c1e8a52bd_18 = value_211
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_212 = local_t2p_l68_7c1e8a52bd_18
                                value_213 = local_t2p_l67_c324e1f797_14
                                value_214 = value_212 < value_213
                                value_215 = value_214
                                if value_214:
                                    value_216 = local_t2p_l66_5e235f308e_8.get()
                                    _stmt_stack[-1].append(value_216)
                                    if value_216 is None:
                                        raise PortableFault(1, None)
                                    value_217 = value_216.get()
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = local_t2p_l68_7c1e8a52bd_18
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
                                        value_223 = local_t2p_l68_7c1e8a52bd_18
                                        value_224 = value_223 + 1.0
                                        local_t2p_l68_7c1e8a52bd_18 = value_224
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        local_t2p_l82_620cd159b2_224 = 100.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        local_t2p_l83_8862fa430a_225 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            _stmt_stack.append([])
                                            try:
                                                value_227 = local_t2p_l66_5e235f308e_8.get()
                                                _stmt_stack[-1].append(value_227)
                                                value_228 = _Cell(value_227)
                                                _stmt_stack[-1].append(value_228)
                                                value_229 = local_t2p_l68_7c1e8a52bd_18
                                                value_230 = _Cell(value_229)
                                                _stmt_stack[-1].append(value_230)
                                                value_231 = _Cell(1.0)
                                                _stmt_stack[-1].append(value_231)
                                                value_232 = fn_t2p_rt_date_ts_number_7007____fde41ebddb(state, value_228, value_230, value_231)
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
                                                    nonlocal local_t2p_l67_c324e1f797_14, local_t2p_l68_7c1e8a52bd_18, local_t2p_l69_b7c6e616fa_19, local_t2p_l70_df915044d4_20, local_t2p_l71_410ee583b3_49, local_t2p_l75_8904cfc5f1_112, local_t2p_l76_7abea40ec6_113, local_t2p_l77_93acd82ba8_141, local_t2p_l78_74f2c69a00_160, local_t2p_l79_e582939d8a_168, local_t2p_l80_57d75c6e32_186, local_t2p_l81_ac80d6242e_187, local_t2p_l82_620cd159b2_224, local_t2p_l83_8862fa430a_225
                                                    with _roots.heap.statement_context:
                                                        value_236 = local_t2p_l81_ac80d6242e_187
                                                        value_237 = local_t2p_l66_5e235f308e_8.get()
                                                        _stmt_stack[-1].append(value_237)
                                                        value_238 = _Cell(value_237)
                                                        _stmt_stack[-1].append(value_238)
                                                        value_239 = local_t2p_l68_7c1e8a52bd_18
                                                        value_240 = _Cell(value_239)
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_241)
                                                        value_242 = fn_t2p_rt_date_ts_number_7007____fde41ebddb(state, value_238, value_240, value_241)
                                                        value_243 = local_t2p_l82_620cd159b2_224
                                                        value_244 = value_242 * value_243
                                                        value_245 = value_236 + value_244
                                                        local_t2p_l81_ac80d6242e_187 = value_245
                                                    with _roots.heap.statement_context:
                                                        value_246 = local_t2p_l83_8862fa430a_225
                                                        value_247 = value_246 < 2.0
                                                        if value_247:
                                                            value_249 = local_t2p_l82_620cd159b2_224
                                                            if 10.0 == 0.0:
                                                                value_250 = float('nan') if value_249 == 0.0 or math.isnan(value_249) else math.copysign(float('inf'), value_249 * math.copysign(1.0, 10.0))
                                                            else:
                                                                value_250 = value_249 / 10.0
                                                            value_248 = value_250
                                                        else:
                                                            value_248 = 0.0
                                                        local_t2p_l82_620cd159b2_224 = value_248
                                                    try:
                                                        value_251 = local_t2p_l83_8862fa430a_225
                                                        value_252 = value_251 + 1.0
                                                        local_t2p_l83_8862fa430a_225 = value_252
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_253 = local_t2p_l68_7c1e8a52bd_18
                                                        value_254 = value_253 + 1.0
                                                        local_t2p_l68_7c1e8a52bd_18 = value_254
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
                                        value_255 = local_t2p_l83_8862fa430a_225
                                        value_256 = value_255 == 0.0
                                        if value_256:
                                            def value_257():
                                                nonlocal local_t2p_l67_c324e1f797_14, local_t2p_l68_7c1e8a52bd_18, local_t2p_l69_b7c6e616fa_19, local_t2p_l70_df915044d4_20, local_t2p_l71_410ee583b3_49, local_t2p_l75_8904cfc5f1_112, local_t2p_l76_7abea40ec6_113, local_t2p_l77_93acd82ba8_141, local_t2p_l78_74f2c69a00_160, local_t2p_l79_e582939d8a_168, local_t2p_l80_57d75c6e32_186, local_t2p_l81_ac80d6242e_187, local_t2p_l82_620cd159b2_224, local_t2p_l83_8862fa430a_225
                                                _stmt_stack.append([])
                                                try:
                                                    value_258 = fn_t2p_rt_date_ts_outsideIso_7288____b731529784(state)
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
                        value_259 = local_t2p_l68_7c1e8a52bd_18
                        value_260 = local_t2p_l67_c324e1f797_14
                        value_261 = value_259 >= value_260
                        if value_261:
                            _stmt_stack.append([])
                            try:
                                value_262 = _Cell("t2p: Date parsing of a local date-time needs local timezone conversion")
                                _stmt_stack[-1].append(value_262)
                                value_263 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_262)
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
                        value_265 = local_t2p_l66_5e235f308e_8.get()
                        _stmt_stack[-1].append(value_265)
                        if value_265 is None:
                            raise PortableFault(1, None)
                        value_266 = value_265.get()
                        _stmt_stack[-1].append(value_266)
                        value_267 = local_t2p_l68_7c1e8a52bd_18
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
                                value_272 = local_t2p_l68_7c1e8a52bd_18
                                value_273 = value_272 + 1.0
                                local_t2p_l68_7c1e8a52bd_18 = value_273
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_274 = local_t2p_l66_5e235f308e_8.get()
                                _stmt_stack[-1].append(value_274)
                                value_275 = _Cell(value_274)
                                _stmt_stack[-1].append(value_275)
                                value_276 = local_t2p_l68_7c1e8a52bd_18
                                value_277 = value_276 + 1.0
                                value_278 = _Cell(value_277)
                                _stmt_stack[-1].append(value_278)
                                value_279 = _Cell(2.0)
                                _stmt_stack[-1].append(value_279)
                                value_280 = fn_t2p_rt_date_ts_number_7007____fde41ebddb(state, value_275, value_278, value_279)
                                local_t2p_l84_b80febd6a6_280 = value_280
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_282 = local_t2p_l66_5e235f308e_8.get()
                                _stmt_stack[-1].append(value_282)
                                value_283 = _Cell(value_282)
                                _stmt_stack[-1].append(value_283)
                                value_284 = local_t2p_l68_7c1e8a52bd_18
                                value_285 = value_284 + 4.0
                                value_286 = _Cell(value_285)
                                _stmt_stack[-1].append(value_286)
                                value_287 = _Cell(2.0)
                                _stmt_stack[-1].append(value_287)
                                value_288 = fn_t2p_rt_date_ts_number_7007____fde41ebddb(state, value_283, value_286, value_287)
                                local_t2p_l85_d19e62c43f_288 = value_288
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_290 = local_t2p_l66_5e235f308e_8.get()
                                _stmt_stack[-1].append(value_290)
                                if value_290 is None:
                                    raise PortableFault(1, None)
                                value_291 = value_290.get()
                                _stmt_stack[-1].append(value_291)
                                value_292 = local_t2p_l68_7c1e8a52bd_18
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
                                    value_298 = local_t2p_l66_5e235f308e_8.get()
                                    _stmt_stack[-1].append(value_298)
                                    if value_298 is None:
                                        raise PortableFault(1, None)
                                    value_299 = value_298.get()
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = local_t2p_l68_7c1e8a52bd_18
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
                                    value_306 = local_t2p_l84_b80febd6a6_280
                                    value_307 = value_306 < 0.0
                                    value_305 = value_307
                                value_308 = value_305
                                if not value_305:
                                    value_309 = local_t2p_l85_d19e62c43f_288
                                    value_310 = value_309 < 0.0
                                    value_308 = value_310
                                value_311 = value_308
                                if not value_308:
                                    value_312 = local_t2p_l66_5e235f308e_8.get()
                                    _stmt_stack[-1].append(value_312)
                                    if value_312 is None:
                                        raise PortableFault(1, None)
                                    value_313 = value_312.get()
                                    _stmt_stack[-1].append(value_313)
                                    value_314 = local_t2p_l68_7c1e8a52bd_18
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
                                        value_320 = fn_t2p_rt_date_ts_outsideIso_7288____b731529784(state)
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
                                value_321 = local_t2p_l66_5e235f308e_8.get()
                                _stmt_stack[-1].append(value_321)
                                if value_321 is None:
                                    raise PortableFault(1, None)
                                value_322 = value_321.get()
                                _stmt_stack[-1].append(value_322)
                                value_323 = local_t2p_l68_7c1e8a52bd_18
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
                                value_330 = local_t2p_l84_b80febd6a6_280
                                value_331 = value_330 * 60.0
                                value_332 = local_t2p_l85_d19e62c43f_288
                                value_333 = value_331 + value_332
                                value_334 = value_328 * value_333
                                value_335 = value_334 * 60000.0
                                local_t2p_l76_7abea40ec6_113 = value_335
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_336 = local_t2p_l84_b80febd6a6_280
                                value_337 = value_336 > 23.0
                                value_338 = value_337
                                if not value_337:
                                    value_339 = local_t2p_l85_d19e62c43f_288
                                    value_340 = value_339 > 59.0
                                    value_338 = value_340
                                if value_338:
                                    try:
                                        local_t2p_l77_93acd82ba8_141 = False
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
                                value_341 = local_t2p_l68_7c1e8a52bd_18
                                value_342 = value_341 + 6.0
                                local_t2p_l68_7c1e8a52bd_18 = value_342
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
                        value_343 = local_t2p_l68_7c1e8a52bd_18
                        value_344 = local_t2p_l67_c324e1f797_14
                        value_345 = value_343 != value_344
                        if value_345:
                            _stmt_stack.append([])
                            try:
                                value_346 = fn_t2p_rt_date_ts_outsideIso_7288____b731529784(state)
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
                        value_347 = local_t2p_l78_74f2c69a00_160
                        value_348 = value_347 > 24.0
                        value_349 = value_348
                        if not value_348:
                            value_350 = local_t2p_l79_e582939d8a_168
                            value_351 = value_350 > 59.0
                            value_349 = value_351
                        value_352 = value_349
                        if not value_349:
                            value_353 = local_t2p_l80_57d75c6e32_186
                            value_354 = value_353 > 59.0
                            value_352 = value_354
                        value_355 = value_352
                        if not value_352:
                            value_356 = local_t2p_l78_74f2c69a00_160
                            value_357 = value_356 == 24.0
                            value_358 = value_357
                            if value_357:
                                value_359 = local_t2p_l79_e582939d8a_168
                                value_360 = value_359 != 0.0
                                value_361 = value_360
                                if not value_360:
                                    value_362 = local_t2p_l80_57d75c6e32_186
                                    value_363 = value_362 != 0.0
                                    value_361 = value_363
                                value_364 = value_361
                                if not value_361:
                                    value_365 = local_t2p_l81_ac80d6242e_187
                                    value_366 = value_365 != 0.0
                                    value_364 = value_366
                                value_358 = value_364
                            value_355 = value_358
                        if value_355:
                            try:
                                local_t2p_l77_93acd82ba8_141 = False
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
                        value_367 = local_t2p_l78_74f2c69a00_160
                        value_368 = _Cell(value_367)
                        _stmt_stack[-1].append(value_368)
                        value_369 = local_t2p_l79_e582939d8a_168
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        value_371 = local_t2p_l80_57d75c6e32_186
                        value_372 = _Cell(value_371)
                        _stmt_stack[-1].append(value_372)
                        value_373 = local_t2p_l81_ac80d6242e_187
                        value_374 = _Cell(value_373)
                        _stmt_stack[-1].append(value_374)
                        value_375 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c(state, value_368, value_370, value_372, value_374)
                        local_t2p_l75_8904cfc5f1_112 = value_375
                    except (_Return, _Thrown) as _stmt_error:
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
                value_376 = local_t2p_l77_93acd82ba8_141
                if value_376:
                    value_378 = local_t2p_l69_b7c6e616fa_19
                    value_379 = local_t2p_l71_410ee583b3_49
                    value_380 = value_378 * value_379
                    value_381 = _Cell(value_380)
                    _stmt_stack[-1].append(value_381)
                    value_382 = local_t2p_l73_0c46b7f83c_68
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
                    value_389 = local_t2p_l73_0c46b7f83c_68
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
                    value_397 = local_t2p_l75_8904cfc5f1_112
                    value_398 = value_396 + value_397
                    value_399 = local_t2p_l76_7abea40ec6_113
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

_linked_fn_t2p_rt_date_ts_dateParse_9969____c1bb7e47e4 = False
def fn_t2p_rt_date_ts_dateParse_9969____c1bb7e47e4(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1):
    "Generated function: fn_t2p_rt_date_ts_dateParse_9969____c1bb7e47e4"
    global _linked_fn_t2p_rt_date_ts_dateParse_9969____c1bb7e47e4, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_date_ts_dateParse_9969____c1bb7e47e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_date_ts_dateParse_9969____c1bb7e47e4 = True
    with state._heap.frame(state, (local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l87_b8501ed3b0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_7)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_date_ts_parse_7743____d234525706(state, value_9)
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

_linked_fn_t2p_rt_date_ts_dateUtc_10150____6c0c451d21 = False
def fn_t2p_rt_date_ts_dateUtc_10150____6c0c451d21(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1):
    "Generated function: fn_t2p_rt_date_ts_dateUtc_10150____6c0c451d21"
    global _linked_fn_t2p_rt_date_ts_dateUtc_10150____6c0c451d21, unit_192377749bcf, unit_3d0c4d3b503e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_dateUtc_10150____6c0c451d21:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_dateUtc_10150____6c0c451d21 = True
    with state._heap.frame(state, (local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1,)) as _roots:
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
                        local_t2p_l90_7eadb0def4_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l90_7eadb0def4_11)
                    value_14 = value_13
                local_t2p_l91_73f9084c56_14 = value_14
                _roots.scopes[-1].append(local_t2p_l91_73f9084c56_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l92_887e886a3b_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l92_887e886a3b_15
                            value_18 = local_t2p_l91_73f9084c56_14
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
                                value_25 = local_t2p_l92_887e886a3b_15
                                value_26 = local_t2p_l89_8ab40717a2_1.get()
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
                                    value_33 = local_t2p_l92_887e886a3b_15
                                    value_34 = value_33 == 0.0
                                    value_32 = value_34
                                if value_32:
                                    with _roots.heap.statement_context:
                                        value_35 = None
                                        try:
                                            value_37 = local_t2p_l91_73f9084c56_14
                                            if value_37 is None:
                                                raise PortableFault(1, None)
                                            value_38 = value_37.get()
                                            _stmt_stack[-1].append(value_38)
                                            value_36 = value_38
                                        except PortableFault as value_39:
                                            value_35 = value_39
                                            value_36 = None
                                        value_40 = local_t2p_l92_887e886a3b_15
                                        value_41 = value_40
                                        if math.isnan(value_41):
                                            value_41 = 0
                                        elif math.isinf(value_41):
                                            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                        else:
                                            value_41 = int(value_41)
                                        value_42 = int(value_41) & ((1 << 64) - 1)
                                        value_43 = local_t2p_l89_8ab40717a2_1.get()
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l92_887e886a3b_15
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_44, value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_48)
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
                                value_50 = local_t2p_l92_887e886a3b_15
                                value_51 = value_50 + 1.0
                                local_t2p_l92_887e886a3b_15 = value_51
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
                value_52 = local_t2p_l91_73f9084c56_14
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
                local_t2p_l93_bae8f70828_58 = value_58
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l93_bae8f70828_58
                value_61 = value_60 >= 0.0
                value_62 = value_61
                if value_61:
                    value_63 = local_t2p_l93_bae8f70828_58
                    value_64 = value_63 <= 99.0
                    value_62 = value_64
                if value_62:
                    value_66 = local_t2p_l93_bae8f70828_58
                    value_67 = 1900.0 + value_66
                    value_65 = value_67
                else:
                    value_68 = local_t2p_l91_73f9084c56_14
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
                value_74 = local_t2p_l91_73f9084c56_14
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
                value_80 = local_t2p_l91_73f9084c56_14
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
                local_t2p_l94_457d2acd90_86 = value_86
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l94_457d2acd90_86
                value_89 = value_88 * 86400000.0
                value_90 = local_t2p_l91_73f9084c56_14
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
                value_96 = local_t2p_l91_73f9084c56_14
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
                value_102 = local_t2p_l91_73f9084c56_14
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
                value_108 = local_t2p_l91_73f9084c56_14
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

_linked_fn_t2p_rt_date_ts_callDate_10618____294fffe429 = False
def fn_t2p_rt_date_ts_callDate_10618____294fffe429(state, local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1):
    "Generated function: fn_t2p_rt_date_ts_callDate_10618____294fffe429"
    global _linked_fn_t2p_rt_date_ts_callDate_10618____294fffe429, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_date_ts_callDate_10618____294fffe429:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_date_ts_callDate_10618____294fffe429 = True
    with state._heap.frame(state, (local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: Date function calls need the native current-time string profile")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_3)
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

_linked_fn_t2p_rt_date_ts_constructDate_10770____7ddc117b7a = False
def fn_t2p_rt_date_ts_constructDate_10770____7ddc117b7a(state, local_t2p_l97_710aa6b62f_0, local_t2p_l98_fb80d8a83a_1):
    "Generated function: fn_t2p_rt_date_ts_constructDate_10770____7ddc117b7a"
    global _linked_fn_t2p_rt_date_ts_constructDate_10770____7ddc117b7a, unit_302496467c1c, unit_3d0c4d3b503e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e9780ac52faa, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_date_ts_constructDate_10770____7ddc117b7a:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_date_ts_constructDate_10770____7ddc117b7a = True
    with state._heap.frame(state, (local_t2p_l97_710aa6b62f_0, local_t2p_l98_fb80d8a83a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l98_fb80d8a83a_1.get()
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
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_9)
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
                value_11 = local_t2p_l98_fb80d8a83a_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l99_92f082e013_14 = value_14
                _roots.scopes[-1].append(local_t2p_l99_92f082e013_14)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l100_b145b592de_16 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l98_fb80d8a83a_1.get()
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
                        local_t2p_l100_b145b592de_16 = value_26
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_27 = local_t2p_l99_92f082e013_14
                        value_28 = value_27.tag
                        value_29 = value_28 == 7
                        value_30 = value_29
                        if value_29:
                            value_31 = local_t2p_l99_92f082e013_14
                            if value_31.tag != 7:
                                raise PortableFault(1, None)
                            value_32 = value_31._read(0)
                            _stmt_stack[-1].append(value_32)
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = (value_33._fields[5].get() if value_33._addressed & (1 << 5) else value_33._fields[5])
                            _stmt_stack[-1].append(value_34)
                            value_35 = _storage._read_tag_1ace6f09ebc9cd(value_34, _roots.operands[-1])
                            value_36 = value_35 == 2
                            value_30 = value_36
                        if value_30:
                            with _roots.heap.scope_context:
                                try:
                                    value_37 = local_t2p_l99_92f082e013_14
                                    if value_37.tag != 7:
                                        raise PortableFault(1, None)
                                    value_38 = value_37._read(0)
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    value_40 = (value_39._fields[5].get() if value_39._addressed & (1 << 5) else value_39._fields[5])
                                    value_41 = _storage._copy_1ace6f09ebc9cd(value_40, False)
                                    local_t2p_l101_11840e347f_41 = _roots.bind(_Cell(value_41))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l101_11840e347f_41.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _storage._read_tag_1ace6f09ebc9cd(value_43, _roots.operands[-1])
                                    value_45 = value_44 == 2
                                    if value_45:
                                        def value_46():
                                            nonlocal local_t2p_l100_b145b592de_16
                                            try:
                                                value_47 = local_t2p_l101_11840e347f_41.get()
                                                if value_47.tag != 2:
                                                    raise PortableFault(1, None)
                                                value_48 = value_47.cells[0].get()
                                                if value_48 is None:
                                                    raise PortableFault(1, None)
                                                value_49 = value_48.get()
                                                value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                                                local_t2p_l100_b145b592de_16 = value_50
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
                                    value_51 = local_t2p_l99_92f082e013_14
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell("default")
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_52, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    local_t2p_l102_cfdbf1cea5_54 = value_54
                                    _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_54)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_56 = local_t2p_l102_cfdbf1cea5_54
                                    value_57 = value_56.tag
                                    value_58 = value_57 == 4
                                    if value_58:
                                        value_60 = local_t2p_l102_cfdbf1cea5_54
                                        if value_60.tag != 4:
                                            raise PortableFault(1, None)
                                        value_61 = value_60._read(0)
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = fn_t2p_rt_date_ts_parse_7743____d234525706(state, value_62)
                                        value_59 = value_63
                                    else:
                                        value_64 = local_t2p_l102_cfdbf1cea5_54
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_65)
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7(state, value_67)
                                        value_59 = value_68
                                    local_t2p_l100_b145b592de_16 = value_59
                                except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l97_710aa6b62f_0.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = fn_t2p_rt_date_ts_jsDateGlobal_11878____052da29fc8(state)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("prototype")
                _stmt_stack[-1].append(value_73)
                value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_72, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_ed68a2bfde(state, value_70, value_75)
                _stmt_stack[-1].append(value_76)
                local_t2p_l103_c6600a5705_76 = value_76
                _roots.scopes[-1].append(local_t2p_l103_c6600a5705_76)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_78 = local_t2p_l103_c6600a5705_76
                value_79 = value_78.tag
                value_80 = value_79 != 7
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_81 = _Cell("t2p: Date constructor lost its receiver")
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_81)
                        _stmt_stack[-1].append(value_82)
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
                value_83 = None
                try:
                    value_85 = local_t2p_l103_c6600a5705_76
                    if value_85.tag != 7:
                        raise PortableFault(1, None)
                    value_86 = value_85._read(0)
                    _stmt_stack[-1].append(value_86)
                    if value_86 is None:
                        raise PortableFault(1, None)
                    value_87 = value_86.get()
                    _stmt_stack[-1].append(value_87)
                    value_84 = value_87
                except PortableFault as value_88:
                    value_83 = value_88
                    value_84 = None
                with _roots.heap.scope_context:
                    try:
                        value_89 = local_t2p_l100_b145b592de_16
                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9325____f45c417a22(value_89)
                        local_t2p_l104_7e36effbcb_90 = _roots.bind(_Cell(value_90))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = _roots.keep(local_t2p_l104_7e36effbcb_90)
                    value_93 = value_92
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(2, [value_94])
                _stmt_stack[-1].append(value_95)
                if value_83 is not None:
                    raise value_83
                value_84._cell(5).value = _storage._store_1ace6f09ebc9cd(value_84._cell(5).value, value_95)
            except (_Return, _Thrown) as _stmt_error:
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
                value_96 = local_t2p_l103_c6600a5705_76
                _roots.operands[0].append(value_96)
                return value_96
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

_linked_fn_t2p_rt_date_ts_install_11650____53af1dca8d = False
def fn_t2p_rt_date_ts_install_11650____53af1dca8d(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3) -> None:
    "Generated function: fn_t2p_rt_date_ts_install_11650____53af1dca8d"
    global _linked_fn_t2p_rt_date_ts_install_11650____53af1dca8d, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_date_ts_install_11650____53af1dca8d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_date_ts_install_11650____53af1dca8d = True
    with state._heap.frame(state, (local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l105_94afa48e74_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l106_ce297db04e_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l106_ce297db04e_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l107_4e12ac27c8_2.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l108_d9cd7b3475_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_10, value_12, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_6, value_8, value_16, value_17, value_18, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_date_ts_jsDateGlobal_11878____052da29fc8 = False
def fn_t2p_rt_date_ts_jsDateGlobal_11878____052da29fc8(state):
    "Generated function: fn_t2p_rt_date_ts_jsDateGlobal_11878____052da29fc8"
    global _linked_fn_t2p_rt_date_ts_jsDateGlobal_11878____052da29fc8, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_date_ts_jsDateGlobal_11878____052da29fc8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_date_ts_jsDateGlobal_11878____052da29fc8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_date_ts_constructorCache_1096____86bc13c7b7.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_date_ts_constructorCache_1096____86bc13c7b7.get()
                        _roots.operands[0].append(value_4)
                        return value_4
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
                value_5 = _Cell("Date")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(7.0)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_callDate_10618____294fffe429(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_7()
                    return _Function(fn_t2p_rt_date_ts_callDate_10618____294fffe429, invoke, clone, state._function_code(fn_t2p_rt_date_ts_callDate_10618____294fffe429), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_constructDate_10770____7ddc117b7a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_10()
                    return _Function(fn_t2p_rt_date_ts_constructDate_10770____7ddc117b7a, invoke, clone, state._function_code(fn_t2p_rt_date_ts_constructDate_10770____7ddc117b7a), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_ea334484b7(state, value_5, value_6, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l109_9cb708f1bd_13 = value_13
                _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_18, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l110_ea352cdc7a_21 = value_21
                _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l109_9cb708f1bd_13
                state.global_t2p_rt_date_ts_constructorCache_1096____86bc13c7b7.value = value_23
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l110_ea352cdc7a_21
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("constructor")
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l109_9cb708f1bd_13
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_25, value_26, value_28, value_29, value_30, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l110_ea352cdc7a_21
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("valueOf")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(0.0)
                _stmt_stack[-1].append(value_36)
                def value_37():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_37()
                    return _Function(fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9, invoke, clone, state._function_code(fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9), (state, ))
                value_38 = _roots.keep(value_37())
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = fn_t2p_rt_date_ts_install_11650____53af1dca8d(state, value_34, value_35, value_36, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l110_ea352cdc7a_21
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("getTime")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(0.0)
                _stmt_stack[-1].append(value_44)
                def value_45():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_45()
                    return _Function(fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9, invoke, clone, state._function_code(fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9), (state, ))
                value_46 = _roots.keep(value_45())
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = fn_t2p_rt_date_ts_install_11650____53af1dca8d(state, value_42, value_43, value_44, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l110_ea352cdc7a_21
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("setTime")
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(1.0)
                _stmt_stack[-1].append(value_52)
                def value_53():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_53()
                    return _Function(fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a, invoke, clone, state._function_code(fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a), (state, ))
                value_54 = _roots.keep(value_53())
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = fn_t2p_rt_date_ts_install_11650____53af1dca8d(state, value_50, value_51, value_52, value_55)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l110_ea352cdc7a_21
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("getTimezoneOffset")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(0.0)
                _stmt_stack[-1].append(value_60)
                def value_61():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_timezoneOffset_2386____d678548ebf(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_61()
                    return _Function(fn_t2p_rt_date_ts_timezoneOffset_2386____d678548ebf, invoke, clone, state._function_code(fn_t2p_rt_date_ts_timezoneOffset_2386____d678548ebf), (state, ))
                value_62 = _roots.keep(value_61())
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = fn_t2p_rt_date_ts_install_11650____53af1dca8d(state, value_58, value_59, value_60, value_63)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l110_ea352cdc7a_21
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("toISOString")
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(0.0)
                _stmt_stack[-1].append(value_68)
                def value_69():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_iso_3284____3648d644c8(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_69()
                    return _Function(fn_t2p_rt_date_ts_iso_3284____3648d644c8, invoke, clone, state._function_code(fn_t2p_rt_date_ts_iso_3284____3648d644c8), (state, ))
                value_70 = _roots.keep(value_69())
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = fn_t2p_rt_date_ts_install_11650____53af1dca8d(state, value_66, value_67, value_68, value_71)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = local_t2p_l110_ea352cdc7a_21
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("toUTCString")
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(0.0)
                _stmt_stack[-1].append(value_76)
                def value_77():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_utc_4019____82121b6c7f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_77()
                    return _Function(fn_t2p_rt_date_ts_utc_4019____82121b6c7f, invoke, clone, state._function_code(fn_t2p_rt_date_ts_utc_4019____82121b6c7f), (state, ))
                value_78 = _roots.keep(value_77())
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = fn_t2p_rt_date_ts_install_11650____53af1dca8d(state, value_74, value_75, value_76, value_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l110_ea352cdc7a_21
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell("toGMTString")
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l110_ea352cdc7a_21
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell("toUTCString")
                _stmt_stack[-1].append(value_88)
                value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_87, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(False)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(True)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(True)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_82, value_83, value_90, value_91, value_92, value_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = local_t2p_l110_ea352cdc7a_21
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell("toLocaleDateString")
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(0.0)
                _stmt_stack[-1].append(value_98)
                def value_99():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_localeDate_4781____ecbb00bf49(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_99()
                    return _Function(fn_t2p_rt_date_ts_localeDate_4781____ecbb00bf49, invoke, clone, state._function_code(fn_t2p_rt_date_ts_localeDate_4781____ecbb00bf49), (state, ))
                value_100 = _roots.keep(value_99())
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = fn_t2p_rt_date_ts_install_11650____53af1dca8d(state, value_96, value_97, value_98, value_101)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = local_t2p_l110_ea352cdc7a_21
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell("toJSON")
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(1.0)
                _stmt_stack[-1].append(value_106)
                def value_107():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_toJSON_5766____880b8c7367(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_107()
                    return _Function(fn_t2p_rt_date_ts_toJSON_5766____880b8c7367, invoke, clone, state._function_code(fn_t2p_rt_date_ts_toJSON_5766____880b8c7367), (state, ))
                value_108 = _roots.keep(value_107())
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = fn_t2p_rt_date_ts_install_11650____53af1dca8d(state, value_104, value_105, value_106, value_109)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_111 = [_Cell(item) for item in ("getUTCFullYear", "getUTCMonth", "getUTCDate", "getUTCDay", "getUTCHours", "getUTCMinutes", "getUTCSeconds", "getUTCMilliseconds",)]
                        value_112 = _Vector(value_111, 8)
                        local_t2p_l111_90fcc95819_112 = _roots.bind(_Cell(value_112))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_114 = _roots.keep(local_t2p_l111_90fcc95819_112)
                    value_115 = value_114
                local_t2p_l112_d2555c70f0_115 = value_115
                _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_115)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l113_2af19f2002_116 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_118 = local_t2p_l113_2af19f2002_116
                            value_119 = local_t2p_l112_d2555c70f0_115
                            if value_119 is None:
                                raise PortableFault(1, None)
                            value_120 = value_119.get()
                            value_121 = len(value_120.cells)
                            value_122 = int(value_121) & ((1 << 64) - 1)
                            value_123 = float(value_122)
                            value_124 = value_118 < value_123
                            value_125 = value_124
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_125:
                            break
                        try:
                            try:
                                value_126 = local_t2p_l113_2af19f2002_116
                                local_t2p_l114_c1b047f1d0_126 = value_126
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_128 = local_t2p_l110_ea352cdc7a_21
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = local_t2p_l112_d2555c70f0_115
                                if value_130 is None:
                                    raise PortableFault(1, None)
                                value_131 = value_130.get()
                                _stmt_stack[-1].append(value_131)
                                value_132 = local_t2p_l113_2af19f2002_116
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
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell(0.0)
                                _stmt_stack[-1].append(value_137)
                                value_138 = local_t2p_l114_c1b047f1d0_126
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                def value_140(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_date_ts_t2p_static_fn_13005____dc92266357(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_141 = capture0.get()
                                        value_142 = _Cell(value_141)
                                        return value_140(value_142)
                                    return _Function(fn_t2p_rt_date_ts_t2p_static_fn_13005____dc92266357, invoke, clone, state._function_code(fn_t2p_rt_date_ts_t2p_static_fn_13005____dc92266357), (state, capture0,))
                                value_143 = _roots.keep(value_140(value_139))
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = fn_t2p_rt_date_ts_install_11650____53af1dca8d(state, value_129, value_136, value_137, value_144)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_146 = local_t2p_l113_2af19f2002_116
                                value_147 = value_146 + 1.0
                                local_t2p_l113_2af19f2002_116 = value_147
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
                        value_148 = [_Cell(item) for item in ("getFullYear", "getMonth", "getDate", "getDay", "getHours", "getMinutes", "getSeconds", "getMilliseconds",)]
                        value_149 = _Vector(value_148, 8)
                        local_t2p_l115_7d3eede67d_149 = _roots.bind(_Cell(value_149))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_151 = _roots.keep(local_t2p_l115_7d3eede67d_149)
                    value_152 = value_151
                local_t2p_l116_1b5eaeac14_152 = value_152
                _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_152)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l117_eddef7ff3e_153 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_155 = local_t2p_l117_eddef7ff3e_153
                            value_156 = local_t2p_l116_1b5eaeac14_152
                            if value_156 is None:
                                raise PortableFault(1, None)
                            value_157 = value_156.get()
                            value_158 = len(value_157.cells)
                            value_159 = int(value_158) & ((1 << 64) - 1)
                            value_160 = float(value_159)
                            value_161 = value_155 < value_160
                            value_162 = value_161
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_162:
                            break
                        try:
                            try:
                                value_163 = local_t2p_l117_eddef7ff3e_153
                                local_t2p_l118_0f6ac37989_163 = value_163
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_165 = local_t2p_l110_ea352cdc7a_21
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = local_t2p_l116_1b5eaeac14_152
                                if value_167 is None:
                                    raise PortableFault(1, None)
                                value_168 = value_167.get()
                                _stmt_stack[-1].append(value_168)
                                value_169 = local_t2p_l117_eddef7ff3e_153
                                value_170 = value_169
                                if math.isnan(value_170):
                                    value_170 = 0
                                elif math.isinf(value_170):
                                    value_170 = ((1 << 64) - 1) if value_170 > 0 else 0
                                else:
                                    value_170 = int(value_170)
                                value_171 = int(value_170) & ((1 << 64) - 1)
                                if value_171 < 0 or value_171 >= len(value_168.cells):
                                    raise PortableFault(1, None)
                                value_172 = value_168.cells[value_171].get()
                                value_173 = _Cell(value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(0.0)
                                _stmt_stack[-1].append(value_174)
                                value_175 = local_t2p_l118_0f6ac37989_163
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                def value_177(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_date_ts_t2p_static_fn_13347____879cc69dc2(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_178 = capture0.get()
                                        value_179 = _Cell(value_178)
                                        return value_177(value_179)
                                    return _Function(fn_t2p_rt_date_ts_t2p_static_fn_13347____879cc69dc2, invoke, clone, state._function_code(fn_t2p_rt_date_ts_t2p_static_fn_13347____879cc69dc2), (state, capture0,))
                                value_180 = _roots.keep(value_177(value_176))
                                value_181 = _Cell(value_180)
                                _stmt_stack[-1].append(value_181)
                                value_182 = fn_t2p_rt_date_ts_install_11650____53af1dca8d(state, value_166, value_173, value_174, value_181)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_183 = local_t2p_l117_eddef7ff3e_153
                                value_184 = value_183 + 1.0
                                local_t2p_l117_eddef7ff3e_153 = value_184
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
                value_185 = local_t2p_l110_ea352cdc7a_21
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell("toPrimitive")
                _stmt_stack[-1].append(value_187)
                value_188 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell("[Symbol.toPrimitive]")
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(1.0)
                _stmt_stack[-1].append(value_191)
                def value_192():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_date_ts_toPrimitive_6327____809f2bc2e6(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_192()
                    return _Function(fn_t2p_rt_date_ts_toPrimitive_6327____809f2bc2e6, invoke, clone, state._function_code(fn_t2p_rt_date_ts_toPrimitive_6327____809f2bc2e6), (state, ))
                value_193 = _roots.keep(value_192())
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_190, value_191, value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(False)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(False)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(True)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_186, value_189, value_196, value_197, value_198, value_199)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_201 = local_t2p_l110_ea352cdc7a_21
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell("Date.prototype")
                _stmt_stack[-1].append(value_203)
                value_204 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_202, value_203)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_205 = local_t2p_l109_9cb708f1bd_13
                value_206 = value_205.tag
                value_207 = value_206 == 7
                if value_207:
                    _stmt_stack.append([])
                    try:
                        value_208 = local_t2p_l109_9cb708f1bd_13
                        if value_208.tag != 7:
                            raise PortableFault(1, None)
                        value_209 = value_208._read(0)
                        _stmt_stack[-1].append(value_209)
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell("prototype")
                        _stmt_stack[-1].append(value_211)
                        value_212 = local_t2p_l110_ea352cdc7a_21
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(False)
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell(False)
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(False)
                        _stmt_stack[-1].append(value_218)
                        value_219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_210, value_211, value_215, value_216, value_217, value_218)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_220 = local_t2p_l109_9cb708f1bd_13
                        if value_220.tag != 7:
                            raise PortableFault(1, None)
                        value_221 = value_220._read(0)
                        _stmt_stack[-1].append(value_221)
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell("now")
                        _stmt_stack[-1].append(value_223)
                        value_224 = _Cell(0.0)
                        _stmt_stack[-1].append(value_224)
                        def value_225():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_date_ts_t2p_static_fn_13804____e69bd2bd51(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_225()
                            return _Function(fn_t2p_rt_date_ts_t2p_static_fn_13804____e69bd2bd51, invoke, clone, state._function_code(fn_t2p_rt_date_ts_t2p_static_fn_13804____e69bd2bd51), (state, ))
                        value_226 = _roots.keep(value_225())
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = fn_t2p_rt_date_ts_install_11650____53af1dca8d(state, value_222, value_223, value_224, value_227)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_229 = local_t2p_l109_9cb708f1bd_13
                        if value_229.tag != 7:
                            raise PortableFault(1, None)
                        value_230 = value_229._read(0)
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell(value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = _Cell("parse")
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(1.0)
                        _stmt_stack[-1].append(value_233)
                        def value_234():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_date_ts_dateParse_9969____c1bb7e47e4(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_234()
                            return _Function(fn_t2p_rt_date_ts_dateParse_9969____c1bb7e47e4, invoke, clone, state._function_code(fn_t2p_rt_date_ts_dateParse_9969____c1bb7e47e4), (state, ))
                        value_235 = _roots.keep(value_234())
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = fn_t2p_rt_date_ts_install_11650____53af1dca8d(state, value_231, value_232, value_233, value_236)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_238 = local_t2p_l109_9cb708f1bd_13
                        if value_238.tag != 7:
                            raise PortableFault(1, None)
                        value_239 = value_238._read(0)
                        _stmt_stack[-1].append(value_239)
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell("UTC")
                        _stmt_stack[-1].append(value_241)
                        value_242 = _Cell(7.0)
                        _stmt_stack[-1].append(value_242)
                        def value_243():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_date_ts_dateUtc_10150____6c0c451d21(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_243()
                            return _Function(fn_t2p_rt_date_ts_dateUtc_10150____6c0c451d21, invoke, clone, state._function_code(fn_t2p_rt_date_ts_dateUtc_10150____6c0c451d21), (state, ))
                        value_244 = _roots.keep(value_243())
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = fn_t2p_rt_date_ts_install_11650____53af1dca8d(state, value_240, value_241, value_242, value_245)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_247 = local_t2p_l109_9cb708f1bd_13
                        if value_247.tag != 7:
                            raise PortableFault(1, None)
                        value_248 = value_247._read(0)
                        _stmt_stack[-1].append(value_248)
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = _Cell("Date")
                        _stmt_stack[-1].append(value_250)
                        value_251 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_249, value_250)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_252 = local_t2p_l109_9cb708f1bd_13
                _roots.operands[0].append(value_252)
                return value_252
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

def fn_t2p_rt_date_ts_t2p_static_fn_13005____dc92266357(state, local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1, local_t2p_l121_e79894b9e9_2):
    "Generated function: fn_t2p_rt_date_ts_t2p_static_fn_13005____dc92266357"
    with state._heap.frame(state, (local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1, local_t2p_l121_e79894b9e9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l120_83e9545801_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l119_ee62bc8e3f_0.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_date_ts_readField_2645____7a1221e320(state, value_5, value_7, value_8)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_date_ts_t2p_static_fn_13347____879cc69dc2(state, local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2):
    "Generated function: fn_t2p_rt_date_ts_t2p_static_fn_13347____879cc69dc2"
    with state._heap.frame(state, (local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l123_b768544202_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l122_6062ad4e09_0.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l122_6062ad4e09_0.get()
                value_9 = value_8 != 7.0
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_date_ts_readField_2645____7a1221e320(state, value_5, value_7, value_10)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_date_ts_t2p_static_fn_13804____e69bd2bd51 = False
def fn_t2p_rt_date_ts_t2p_static_fn_13804____e69bd2bd51(state, local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1):
    "Generated function: fn_t2p_rt_date_ts_t2p_static_fn_13804____e69bd2bd51"
    global _linked_fn_t2p_rt_date_ts_t2p_static_fn_13804____e69bd2bd51, unit_302496467c1c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_t2p_static_fn_13804____e69bd2bd51:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_t2p_static_fn_13804____e69bd2bd51 = True
    with state._heap.frame(state, (local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1,)) as _roots:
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

def fn_t2p_rt_date_ts_weekdays_3846___initializ_3f630cc6a6(state):
    "Generated function: fn_t2p_rt_date_ts_weekdays_3846___initializ_3f630cc6a6"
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
                        local_t2p_l0_f2d30b3280_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l0_f2d30b3280_2)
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

def fn_t2p_rt_date_ts_months_3917___initializer_57bfd0e40e(state):
    "Generated function: fn_t2p_rt_date_ts_months_3917___initializer_57bfd0e40e"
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
                        local_t2p_l1_135d58562b_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l1_135d58562b_2)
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
