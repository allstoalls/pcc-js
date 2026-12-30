# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1):
    "Generated function: fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01"
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1_135d58562b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Vector([], 0)
                        local_t2p_l2_2f5406a576_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l2_2f5406a576_7)
                    value_10 = value_9
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, value_4, value_6, value_11)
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

_linked_fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f = False
def fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, local_t2p_l5_b0cb50bf84_2):
    "Generated function: fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f"
    global _linked_fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f, unit_232313f05355, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f = True
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, local_t2p_l5_b0cb50bf84_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3_4724bf89c3_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l3_4724bf89c3_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l4_683efe3e44_1.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l5_b0cb50bf84_2.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_8, value_10, value_12)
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
                value_14 = local_t2p_l3_4724bf89c3_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_15)
                local_t2p_l6_67104717c4_16 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l3_4724bf89c3_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = value_18.tag
                value_20 = value_19 == 3
                value_21 = value_20
                if not value_20:
                    value_22 = local_t2p_l3_4724bf89c3_0.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = value_22.tag
                    value_24 = value_23 == 2
                    value_21 = value_24
                value_25 = value_21
                if not value_21:
                    value_26 = local_t2p_l3_4724bf89c3_0.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = value_26.tag
                    value_28 = value_27 == 1
                    value_25 = value_28
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l6_67104717c4_16
                        value_30 = local_t2p_l3_4724bf89c3_0.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_31)
                        value_33 = " " + value_32
                        value_34 = value_29 + value_33
                        local_t2p_l6_67104717c4_16 = value_34
                    except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l3_4724bf89c3_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = value_35.tag
                value_37 = value_36 == 4
                if value_37:
                    try:
                        value_38 = local_t2p_l6_67104717c4_16
                        value_39 = local_t2p_l3_4724bf89c3_0.get()
                        if value_39.tag != 4:
                            raise PortableFault(1, None)
                        value_40 = value_39._read(0)
                        value_41 = " \"" + value_40
                        value_42 = value_41 + "\""
                        value_43 = value_38 + value_42
                        local_t2p_l6_67104717c4_16 = value_43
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
                value_44 = local_t2p_l6_67104717c4_16
                value_45 = value_44 + " is not a function"
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_46)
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

_linked_fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797 = False
def fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797(state, local_t2p_l7_cf2c831fd4_0) -> None:
    "Generated function: fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797"
    global _linked_fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797 = True
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_4 = local_t2p_l7_cf2c831fd4_0.get()
                                _stmt_stack[-1].append(value_4)
                                value_5 = _Cell(value_4)
                                _stmt_stack[-1].append(value_5)
                                value_6 = _Cell("return")
                                _stmt_stack[-1].append(value_6)
                                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_5, value_6)
                                _stmt_stack[-1].append(value_7)
                                local_t2p_l8_73d7c64049_7 = value_7
                                _roots.scopes[-1].append(local_t2p_l8_73d7c64049_7)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l8_73d7c64049_7
                                value_10 = value_9.tag
                                value_11 = value_10 != 1
                                value_12 = value_11
                                if value_11:
                                    value_13 = local_t2p_l8_73d7c64049_7
                                    value_14 = value_13.tag
                                    value_15 = value_14 != 0
                                    value_12 = value_15
                                if value_12:
                                    _stmt_stack.append([])
                                    try:
                                        value_16 = local_t2p_l8_73d7c64049_7
                                        value_17 = _Cell(value_16)
                                        _stmt_stack[-1].append(value_17)
                                        value_18 = local_t2p_l7_cf2c831fd4_0.get()
                                        _stmt_stack[-1].append(value_18)
                                        value_19 = _Cell(value_18)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01(state, value_17, value_19)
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
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_3:
                        if value_3.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l9_48b1474cb7_20 = _roots.bind(_Cell(value_3.value))
                        else:
                            raise
                except BaseException as value_3:
                    value_2 = value_3
                if not isinstance(value_2, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_2):
                            pass
                    except BaseException as value_3:
                        value_2 = value_3
                if value_2 is not None:
                    raise value_2
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_iteration_ts_syncIteratorPr_5a7f44fadb(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2):
    "Generated function: fn_t2p_rt_async_iteration_ts_syncIteratorPr_5a7f44fadb"
    with state._heap.frame(state, (local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10_bfb1783f2d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l11_3de17e38ad_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l12_ce5cecb714_2.get()
                if value_8:
                    value_9 = "return"
                else:
                    value_9 = "next"
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l13_7c5e0b83ce_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l13_7c5e0b83ce_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0(state, value_5, value_7, value_10, value_15)
                _stmt_stack[-1].append(value_16)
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

_linked_fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0 = False
def fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3):
    "Generated function: fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0"
    global _linked_fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0, unit_232313f05355, unit_276a81d31fb4, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0 = True
    with state._heap.frame(state, (local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_5)
                local_t2p_l18_8601e4b9fd_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l19_4c1a73dcb3_6 = _roots.bind(_Cell(False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_8 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_10 = local_t2p_l15_c11a0aeb31_1.get()
                                local_t2p_l20_414de710bd_10 = _roots.bind(_Cell(value_10))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_12 = local_t2p_l16_0ee134e0ea_2.get()
                                value_13 = value_12 != "next"
                                if value_13:
                                    _stmt_stack.append([])
                                    try:
                                        value_14 = local_t2p_l14_1e0578a88a_0.get()
                                        _stmt_stack[-1].append(value_14)
                                        value_15 = _Cell(value_14)
                                        _stmt_stack[-1].append(value_15)
                                        value_16 = local_t2p_l16_0ee134e0ea_2.get()
                                        value_17 = _Cell(value_16)
                                        _stmt_stack[-1].append(value_17)
                                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_17)
                                        _stmt_stack[-1].append(value_18)
                                        local_t2p_l20_414de710bd_10.value = value_18
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_19 = local_t2p_l20_414de710bd_10.get()
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = value_19.tag
                                        value_21 = value_20 == 0
                                        value_22 = value_21
                                        if not value_21:
                                            value_23 = local_t2p_l20_414de710bd_10.get()
                                            _stmt_stack[-1].append(value_23)
                                            value_24 = value_23.tag
                                            value_25 = value_24 == 1
                                            value_22 = value_25
                                        if value_22:
                                            def value_26():
                                                with _roots.heap.statement_context:
                                                    value_27 = local_t2p_l16_0ee134e0ea_2.get()
                                                    value_28 = value_27 == "throw"
                                                    if value_28:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_29 = local_t2p_l14_1e0578a88a_0.get()
                                                                _stmt_stack[-1].append(value_29)
                                                                value_30 = _Cell(value_29)
                                                                _stmt_stack[-1].append(value_30)
                                                                value_31 = _Cell("return")
                                                                _stmt_stack[-1].append(value_31)
                                                                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                                                                _stmt_stack[-1].append(value_32)
                                                                local_t2p_l21_5df930dc86_32 = value_32
                                                                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_32)
                                                            with _roots.heap.statement_context:
                                                                value_34 = local_t2p_l21_5df930dc86_32
                                                                value_35 = value_34.tag
                                                                value_36 = value_35 != 0
                                                                value_37 = value_36
                                                                if value_36:
                                                                    value_38 = local_t2p_l21_5df930dc86_32
                                                                    value_39 = value_38.tag
                                                                    value_40 = value_39 != 1
                                                                    value_37 = value_40
                                                                if value_37:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_41 = local_t2p_l21_5df930dc86_32
                                                                            value_42 = _Cell(value_41)
                                                                            _stmt_stack[-1].append(value_42)
                                                                            value_43 = local_t2p_l14_1e0578a88a_0.get()
                                                                            _stmt_stack[-1].append(value_43)
                                                                            value_44 = _Cell(value_43)
                                                                            _stmt_stack[-1].append(value_44)
                                                                            value_45 = fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01(state, value_42, value_44)
                                                                            _stmt_stack[-1].append(value_45)
                                                                            local_t2p_l22_ac72df1520_45 = value_45
                                                                            _roots.scopes[-1].append(local_t2p_l22_ac72df1520_45)
                                                                        with _roots.heap.statement_context:
                                                                            value_47 = local_t2p_l22_ac72df1520_45
                                                                            value_48 = value_47.tag
                                                                            value_49 = value_48 != 7
                                                                            if value_49:
                                                                                with _roots.heap.statement_context:
                                                                                    value_50 = _Cell("return called on non-object")
                                                                                    _stmt_stack[-1].append(value_50)
                                                                                    value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_50)
                                                                                    _stmt_stack[-1].append(value_51)
                                                                            else:
                                                                                pass
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_52 = _Cell("The iterator does not provide a 'throw' method.")
                                                                _stmt_stack[-1].append(value_52)
                                                                value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_52)
                                                                _stmt_stack[-1].append(value_53)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_54 = local_t2p_l18_8601e4b9fd_5.get()
                                                            _stmt_stack[-1].append(value_54)
                                                            if value_54 is None:
                                                                raise PortableFault(1, None)
                                                            value_55 = value_54.get()
                                                            _stmt_stack[-1].append(value_55)
                                                            value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                                                            _stmt_stack[-1].append(value_56)
                                                            value_57 = _Cell(value_56)
                                                            _stmt_stack[-1].append(value_57)
                                                            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_58)
                                                            state._heap.poll()
                                                            value_59 = _Cell(value_58)
                                                            _stmt_stack[-1].append(value_59)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_60 = local_t2p_l17_abcbcd630c_3.get()
                                                                    _stmt_stack[-1].append(value_60)
                                                                    value_61 = _Cell(value_60)
                                                                    _stmt_stack[-1].append(value_61)
                                                                    value_62 = _Cell(0.0)
                                                                    _stmt_stack[-1].append(value_62)
                                                                    value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_61, value_62)
                                                                    _stmt_stack[-1].append(value_63)
                                                                    value_64 = _Cell(value_63)
                                                                    _stmt_stack[-1].append(value_64)
                                                                    value_65 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_65)
                                                                    value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResult_275813____002f85a134(state, value_64, value_65)
                                                                    _stmt_stack[-1].append(value_66)
                                                                    value_67 = _Cell(value_66)
                                                                    _stmt_stack[-1].append(value_67)
                                                                    value_68 = _roots.keep(_Vector([value_67], 1))
                                                                    local_t2p_l23_70c7383ef8_68 = _roots.bind(_Cell(value_68))
                                                                value_70 = _roots.keep(local_t2p_l23_70c7383ef8_68)
                                                                value_71 = value_70
                                                            value_72 = _Cell(value_71)
                                                            _stmt_stack[-1].append(value_72)
                                                            value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_57, value_59, value_72)
                                                            _stmt_stack[-1].append(value_73)
                                                with _roots.heap.statement_context:
                                                    value_74 = local_t2p_l18_8601e4b9fd_5.get()
                                                    _stmt_stack[-1].append(value_74)
                                                    if value_74 is None:
                                                        raise PortableFault(1, None)
                                                    value_75 = value_74.get()
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = (value_75._fields[0].get() if value_75._addressed & (1 << 0) else value_75._fields[0])
                                                    _stmt_stack[-1].append(value_76)
                                                    raise _Return(value_76)
                                            value_26()
                                        else:
                                            pass
                                else:
                                    pass
                            try:
                                value_77 = local_t2p_l16_0ee134e0ea_2.get()
                                value_78 = value_77 != "return"
                                local_t2p_l19_4c1a73dcb3_6.value = value_78
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_79 = local_t2p_l20_414de710bd_10.get()
                                _stmt_stack[-1].append(value_79)
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = local_t2p_l14_1e0578a88a_0.get()
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = local_t2p_l17_abcbcd630c_3.get()
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, value_80, value_82, value_84)
                                _stmt_stack[-1].append(value_85)
                                local_t2p_l24_80c640f929_85 = value_85
                                _roots.scopes[-1].append(local_t2p_l24_80c640f929_85)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_87 = local_t2p_l24_80c640f929_85
                                value_88 = value_87.tag
                                value_89 = value_88 != 7
                                if value_89:
                                    _stmt_stack.append([])
                                    try:
                                        value_90 = local_t2p_l24_80c640f929_85
                                        value_91 = _Cell(value_90)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResultDisplay_284_2ef0bddff7(state, value_91)
                                        value_93 = "Iterator result " + value_92
                                        value_94 = value_93 + " is not an object"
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
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l24_80c640f929_85
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell("done")
                                _stmt_stack[-1].append(value_99)
                                value_100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_98, value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_101)
                                local_t2p_l25_e68f9c066f_102 = value_102
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_104 = local_t2p_l25_e68f9c066f_102
                                if value_104:
                                    try:
                                        local_t2p_l19_4c1a73dcb3_6.value = False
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
                                value_105 = local_t2p_l24_80c640f929_85
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = _Cell("value")
                                _stmt_stack[-1].append(value_107)
                                value_108 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_106, value_107)
                                _stmt_stack[-1].append(value_108)
                                local_t2p_l26_3953cfda15_108 = value_108
                                _roots.scopes[-1].append(local_t2p_l26_3953cfda15_108)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_110 = _Cell("")
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell(1.0)
                                _stmt_stack[-1].append(value_111)
                                value_112 = local_t2p_l18_8601e4b9fd_5.get()
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = local_t2p_l25_e68f9c066f_102
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                def value_116(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_117 = capture0.get()
                                        value_118 = _Cell(value_117)
                                        value_119 = capture1.get()
                                        value_120 = _Cell(value_119)
                                        return value_116(value_118, value_120)
                                    return _Function(fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c, invoke, clone, state._function_code(fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c), (state, capture0, capture1,))
                                value_121 = _roots.keep(value_116(value_113, value_115))
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_110, value_111, value_122)
                                _stmt_stack[-1].append(value_123)
                                local_t2p_l27_bbe1d21ecf_123 = value_123
                                _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_123)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_125 = _Cell("")
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell(1.0)
                                _stmt_stack[-1].append(value_126)
                                value_127 = local_t2p_l14_1e0578a88a_0.get()
                                _stmt_stack[-1].append(value_127)
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = local_t2p_l18_8601e4b9fd_5.get()
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = _roots.keep(local_t2p_l19_4c1a73dcb3_6)
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                def value_133(capture0, capture1, capture2):
                                    def invoke(argument3, argument4):
                                        return fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                    def clone():
                                        value_134 = capture0.get()
                                        value_135 = _storage._copy_e18b50ad06c684(value_134, True)
                                        value_136 = _Cell(value_135)
                                        value_137 = capture1.get()
                                        value_138 = _Cell(value_137)
                                        value_139 = capture2.get()
                                        value_140 = _Cell(value_139)
                                        return value_133(value_136, value_138, value_140)
                                    return _Function(fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45, invoke, clone, state._function_code(fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45), (state, capture0, capture1, capture2,))
                                value_141 = _roots.keep(value_133(value_128, value_130, value_132))
                                value_142 = _Cell(value_141)
                                _stmt_stack[-1].append(value_142)
                                value_143 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_125, value_126, value_142)
                                _stmt_stack[-1].append(value_143)
                                local_t2p_l28_fa5f01525c_143 = value_143
                                _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_143)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_145 = local_t2p_l26_3953cfda15_108
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = local_t2p_l27_bbe1d21ecf_123
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = local_t2p_l28_fa5f01525c_143
                                value_150 = _Cell(value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_146, value_148, value_150)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_9:
                        if value_9.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l29_4c5d1997b2_151 = _roots.bind(_Cell(value_9.value))
                                _stmt_stack.append([])
                                try:
                                    value_153 = local_t2p_l19_4c1a73dcb3_6.get()
                                    if value_153:
                                        def value_154():
                                            _stmt_stack.append([])
                                            try:
                                                value_155 = local_t2p_l14_1e0578a88a_0.get()
                                                _stmt_stack[-1].append(value_155)
                                                value_156 = _Cell(value_155)
                                                _stmt_stack[-1].append(value_156)
                                                value_157 = fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797(state, value_156)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_154()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_158 = local_t2p_l18_8601e4b9fd_5.get()
                                    _stmt_stack[-1].append(value_158)
                                    if value_158 is None:
                                        raise PortableFault(1, None)
                                    value_159 = value_158.get()
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = (value_159._fields[2].get() if value_159._addressed & (1 << 2) else value_159._fields[2])
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_162)
                                    state._heap.poll()
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_164 = local_t2p_l29_4c5d1997b2_151.get()
                                            value_165 = _Cell(value_164)
                                            value_166 = _Vector([value_165], 1)
                                            local_t2p_l30_f4b3324412_166 = _roots.bind(_Cell(value_166))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_168 = _roots.keep(local_t2p_l30_f4b3324412_166)
                                        value_169 = value_168
                                    value_170 = _Cell(value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_161, value_163, value_170)
                                    _stmt_stack[-1].append(value_171)
                                except (_Return, _Thrown) as _stmt_error:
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
                            raise
                except BaseException as value_9:
                    value_8 = value_9
                if not isinstance(value_8, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_8):
                            pass
                    except BaseException as value_9:
                        value_8 = value_9
                if value_8 is not None:
                    raise value_8
            _stmt_stack.append([])
            try:
                value_172 = local_t2p_l18_8601e4b9fd_5.get()
                _stmt_stack[-1].append(value_172)
                if value_172 is None:
                    raise PortableFault(1, None)
                value_173 = value_172.get()
                _stmt_stack[-1].append(value_173)
                value_174 = (value_173._fields[0].get() if value_173._addressed & (1 << 0) else value_173._fields[0])
                _stmt_stack[-1].append(value_174)
                raise _Return(value_174)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c = False
def fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3):
    "Generated function: fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c"
    global _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c = True
    with state._heap.frame(state, (local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31_c45a39a612_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                state._heap.poll()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l34_ff37ecc8ca_3.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(0.0)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l32_adacdc6612_1.get()
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResult_275813____002f85a134(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _roots.keep(_Vector([value_19], 1))
                        local_t2p_l35_b2aa569bbd_20 = _roots.bind(_Cell(value_20))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l35_b2aa569bbd_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_8, value_10, value_24)
                _stmt_stack[-1].append(value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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

_linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45 = False
def fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4):
    "Generated function: fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45"
    global _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45 = True
    with state._heap.frame(state, (local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l38_1ba6fabe56_2.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l36_817f2a98e4_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797(state, value_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l37_91a9f6584d_1.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_15)
                state._heap.poll()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l40_8779ef86a9_4.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(0.0)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _roots.keep(_Vector([value_21], 1))
                        local_t2p_l41_2e65edf862_22 = _roots.bind(_Cell(value_22))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l41_2e65edf862_22)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_14, value_16, value_26)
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
            _stmt_stack.append([])
            try:
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_28)
                state._heap.poll()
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
