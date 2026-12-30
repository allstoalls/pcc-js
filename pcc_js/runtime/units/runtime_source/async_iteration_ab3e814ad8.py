# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01(state, local_t2p_l4683_7748107a2a_0, local_t2p_l4684_7840bd5e32_1):
    "Generated function: fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01"
    with state._heap.frame(state, (local_t2p_l4683_7748107a2a_0, local_t2p_l4684_7840bd5e32_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4683_7748107a2a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l4684_7840bd5e32_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l4685_312a307a90_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l4685_312a307a90_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, value_5, value_8, value_13)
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

_linked_fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f = False
def fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, local_t2p_l4686_cc15001dfb_0, local_t2p_l4687_e0f5ec5fff_1, local_t2p_l4688_30ff0cb758_2):
    "Generated function: fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f"
    global _linked_fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f = True
    with state._heap.frame(state, (local_t2p_l4686_cc15001dfb_0, local_t2p_l4687_e0f5ec5fff_1, local_t2p_l4688_30ff0cb758_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4686_cc15001dfb_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l4686_cc15001dfb_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _storage._copy_722c8d56560652(value_8, False)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l4687_e0f5ec5fff_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _storage._copy_722c8d56560652(value_11, False)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l4688_30ff0cb758_2.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_10, value_13, value_15)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l4686_cc15001dfb_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_19)
                local_t2p_l4689_05d5178a46_20 = value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l4686_cc15001dfb_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._read_tag_722c8d56560652(value_22, _roots.operands[-1])
                value_24 = value_23 == 3
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l4686_cc15001dfb_0.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = _storage._read_tag_722c8d56560652(value_26, _roots.operands[-1])
                    value_28 = value_27 == 2
                    value_25 = value_28
                value_29 = value_25
                if not value_25:
                    value_30 = local_t2p_l4686_cc15001dfb_0.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = _storage._read_tag_722c8d56560652(value_30, _roots.operands[-1])
                    value_32 = value_31 == 1
                    value_29 = value_32
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l4689_05d5178a46_20
                        value_34 = local_t2p_l4686_cc15001dfb_0.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _storage._copy_722c8d56560652(value_34, False)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_36)
                        value_38 = " " + value_37
                        value_39 = value_33 + value_38
                        local_t2p_l4689_05d5178a46_20 = value_39
                    except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l4686_cc15001dfb_0.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _storage._read_tag_722c8d56560652(value_40, _roots.operands[-1])
                value_42 = value_41 == 4
                if value_42:
                    try:
                        value_43 = local_t2p_l4689_05d5178a46_20
                        value_44 = local_t2p_l4686_cc15001dfb_0.get()
                        if value_44.tag != 4:
                            raise PortableFault(1, None)
                        value_45 = value_44._read(0)
                        value_46 = " \"" + value_45
                        value_47 = value_46 + "\""
                        value_48 = value_43 + value_47
                        local_t2p_l4689_05d5178a46_20 = value_48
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
                value_49 = local_t2p_l4689_05d5178a46_20
                value_50 = value_49 + " is not a function"
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_51)
                _stmt_stack[-1].append(value_52)
                _roots.operands[0].append(value_52)
                return value_52
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797(state, local_t2p_l4690_aa35c97223_0) -> None:
    "Generated function: fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797"
    global _linked_fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797 = True
    with state._heap.frame(state, (local_t2p_l4690_aa35c97223_0,)) as _roots:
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
                                value_4 = local_t2p_l4690_aa35c97223_0.get()
                                _stmt_stack[-1].append(value_4)
                                value_5 = _storage._copy_722c8d56560652(value_4, False)
                                _stmt_stack[-1].append(value_5)
                                value_6 = _Cell(value_5)
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell("return")
                                _stmt_stack[-1].append(value_7)
                                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, value_7)
                                _stmt_stack[-1].append(value_8)
                                local_t2p_l4691_aa5d9da844_8 = value_8
                                _roots.scopes[-1].append(local_t2p_l4691_aa5d9da844_8)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_10 = local_t2p_l4691_aa5d9da844_8
                                value_11 = _storage._read_tag_722c8d56560652(value_10, _roots.operands[-1])
                                value_12 = value_11 != 1
                                value_13 = value_12
                                if value_12:
                                    value_14 = local_t2p_l4691_aa5d9da844_8
                                    value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                                    value_16 = value_15 != 0
                                    value_13 = value_16
                                if value_13:
                                    _stmt_stack.append([])
                                    try:
                                        value_17 = local_t2p_l4691_aa5d9da844_8
                                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                                        _stmt_stack[-1].append(value_18)
                                        value_19 = _Cell(value_18)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = local_t2p_l4690_aa35c97223_0.get()
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = _Cell(value_21)
                                        _stmt_stack[-1].append(value_22)
                                        value_23 = fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01(state, value_19, value_22)
                                        _stmt_stack[-1].append(value_23)
                                    except (_Return, _Thrown) as _stmt_error:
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
                        if value_3.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l4692_ca8dc15973_23 = _roots.bind(_Cell(value_3.value))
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

def fn_t2p_rt_async_iteration_ts_syncIteratorPr_5a7f44fadb(state, local_t2p_l4693_d3e0c03bff_0, local_t2p_l4694_d436e45889_1, local_t2p_l4695_5ec52fbfb8_2):
    "Generated function: fn_t2p_rt_async_iteration_ts_syncIteratorPr_5a7f44fadb"
    with state._heap.frame(state, (local_t2p_l4693_d3e0c03bff_0, local_t2p_l4694_d436e45889_1, local_t2p_l4695_5ec52fbfb8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4693_d3e0c03bff_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4694_d436e45889_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4695_5ec52fbfb8_2.get()
                if value_10:
                    value_11 = "return"
                else:
                    value_11 = "next"
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l4696_5e28ce37f0_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l4696_5e28ce37f0_13)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0(state, value_6, value_9, value_12, value_17)
                _stmt_stack[-1].append(value_18)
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
def fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0(state, local_t2p_l4697_30586df5a5_0, local_t2p_l4698_c8e15d0a48_1, local_t2p_l4699_f78c92df6b_2, local_t2p_l4700_4670dfb991_3):
    "Generated function: fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0"
    global _linked_fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0, unit_232313f05355, unit_276a81d31fb4, unit_51fda80c043a, unit_73e301235121, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0 = True
    with state._heap.frame(state, (local_t2p_l4697_30586df5a5_0, local_t2p_l4698_c8e15d0a48_1, local_t2p_l4699_f78c92df6b_2, local_t2p_l4700_4670dfb991_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_5)
                local_t2p_l4701_bd20534bf3_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l4702_a2d78a430f_6 = _roots.bind(_Cell(False))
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
                                value_10 = local_t2p_l4698_c8e15d0a48_1.get()
                                value_11 = _storage._copy_722c8d56560652(value_10, False)
                                local_t2p_l4703_66d62d2c65_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_13 = local_t2p_l4699_f78c92df6b_2.get()
                                value_14 = value_13 != "next"
                                if value_14:
                                    _stmt_stack.append([])
                                    try:
                                        value_15 = local_t2p_l4697_30586df5a5_0.get()
                                        _stmt_stack[-1].append(value_15)
                                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                                        _stmt_stack[-1].append(value_16)
                                        value_17 = _Cell(value_16)
                                        _stmt_stack[-1].append(value_17)
                                        value_18 = local_t2p_l4699_f78c92df6b_2.get()
                                        value_19 = _Cell(value_18)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, value_19)
                                        _stmt_stack[-1].append(value_20)
                                        local_t2p_l4703_66d62d2c65_11.value = _storage._store_722c8d56560652(local_t2p_l4703_66d62d2c65_11.value, value_20)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_21 = local_t2p_l4703_66d62d2c65_11.get()
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = _storage._read_tag_722c8d56560652(value_21, _roots.operands[-1])
                                        value_23 = value_22 == 0
                                        value_24 = value_23
                                        if not value_23:
                                            value_25 = local_t2p_l4703_66d62d2c65_11.get()
                                            _stmt_stack[-1].append(value_25)
                                            value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                                            value_27 = value_26 == 1
                                            value_24 = value_27
                                        if value_24:
                                            def value_28():
                                                with _roots.heap.statement_context:
                                                    value_29 = local_t2p_l4699_f78c92df6b_2.get()
                                                    value_30 = value_29 == "throw"
                                                    if value_30:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_31 = local_t2p_l4697_30586df5a5_0.get()
                                                                _stmt_stack[-1].append(value_31)
                                                                value_32 = _storage._copy_722c8d56560652(value_31, False)
                                                                _stmt_stack[-1].append(value_32)
                                                                value_33 = _Cell(value_32)
                                                                _stmt_stack[-1].append(value_33)
                                                                value_34 = _Cell("return")
                                                                _stmt_stack[-1].append(value_34)
                                                                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, value_34)
                                                                _stmt_stack[-1].append(value_35)
                                                                local_t2p_l4704_45787fd018_35 = value_35
                                                                _roots.scopes[-1].append(local_t2p_l4704_45787fd018_35)
                                                            with _roots.heap.statement_context:
                                                                value_37 = local_t2p_l4704_45787fd018_35
                                                                value_38 = _storage._read_tag_722c8d56560652(value_37, _roots.operands[-1])
                                                                value_39 = value_38 != 0
                                                                value_40 = value_39
                                                                if value_39:
                                                                    value_41 = local_t2p_l4704_45787fd018_35
                                                                    value_42 = _storage._read_tag_722c8d56560652(value_41, _roots.operands[-1])
                                                                    value_43 = value_42 != 1
                                                                    value_40 = value_43
                                                                if value_40:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_44 = local_t2p_l4704_45787fd018_35
                                                                            value_45 = _storage._copy_722c8d56560652(value_44, False)
                                                                            _stmt_stack[-1].append(value_45)
                                                                            value_46 = _Cell(value_45)
                                                                            _stmt_stack[-1].append(value_46)
                                                                            value_47 = local_t2p_l4697_30586df5a5_0.get()
                                                                            _stmt_stack[-1].append(value_47)
                                                                            value_48 = _storage._copy_722c8d56560652(value_47, False)
                                                                            _stmt_stack[-1].append(value_48)
                                                                            value_49 = _Cell(value_48)
                                                                            _stmt_stack[-1].append(value_49)
                                                                            value_50 = fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01(state, value_46, value_49)
                                                                            _stmt_stack[-1].append(value_50)
                                                                            local_t2p_l4705_25659c8af0_50 = value_50
                                                                            _roots.scopes[-1].append(local_t2p_l4705_25659c8af0_50)
                                                                        with _roots.heap.statement_context:
                                                                            value_52 = local_t2p_l4705_25659c8af0_50
                                                                            value_53 = _storage._read_tag_722c8d56560652(value_52, _roots.operands[-1])
                                                                            value_54 = value_53 != 7
                                                                            if value_54:
                                                                                with _roots.heap.statement_context:
                                                                                    value_55 = _Cell("return called on non-object")
                                                                                    _stmt_stack[-1].append(value_55)
                                                                                    value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_55)
                                                                                    _stmt_stack[-1].append(value_56)
                                                                            else:
                                                                                pass
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_57 = _Cell("The iterator does not provide a 'throw' method.")
                                                                _stmt_stack[-1].append(value_57)
                                                                value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_57)
                                                                _stmt_stack[-1].append(value_58)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_59 = local_t2p_l4701_bd20534bf3_5.get()
                                                            _stmt_stack[-1].append(value_59)
                                                            if value_59 is None:
                                                                raise PortableFault(1, None)
                                                            value_60 = value_59.get()
                                                            _stmt_stack[-1].append(value_60)
                                                            value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
                                                            _stmt_stack[-1].append(value_61)
                                                            value_62 = _storage._copy_722c8d56560652(value_61, False)
                                                            _stmt_stack[-1].append(value_62)
                                                            value_63 = _Cell(value_62)
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_64)
                                                            state._heap.poll()
                                                            value_65 = _Cell(value_64)
                                                            _stmt_stack[-1].append(value_65)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_66 = local_t2p_l4700_4670dfb991_3.get()
                                                                    _stmt_stack[-1].append(value_66)
                                                                    value_67 = _Cell(value_66)
                                                                    _stmt_stack[-1].append(value_67)
                                                                    value_68 = _Cell(0.0)
                                                                    _stmt_stack[-1].append(value_68)
                                                                    value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_67, value_68)
                                                                    _stmt_stack[-1].append(value_69)
                                                                    value_70 = _Cell(value_69)
                                                                    _stmt_stack[-1].append(value_70)
                                                                    value_71 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_71)
                                                                    value_72 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_70, value_71)
                                                                    _stmt_stack[-1].append(value_72)
                                                                    value_73 = _Cell(value_72)
                                                                    _stmt_stack[-1].append(value_73)
                                                                    value_74 = _roots.keep(_Vector([value_73], 1))
                                                                    local_t2p_l4706_d26c4d80d5_74 = _roots.bind(_Cell(value_74))
                                                                value_76 = _roots.keep(local_t2p_l4706_d26c4d80d5_74)
                                                                value_77 = value_76
                                                            value_78 = _Cell(value_77)
                                                            _stmt_stack[-1].append(value_78)
                                                            value_79 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_63, value_65, value_78)
                                                            _stmt_stack[-1].append(value_79)
                                                with _roots.heap.statement_context:
                                                    value_80 = local_t2p_l4701_bd20534bf3_5.get()
                                                    _stmt_stack[-1].append(value_80)
                                                    if value_80 is None:
                                                        raise PortableFault(1, None)
                                                    value_81 = value_80.get()
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = _storage._copy_722c8d56560652(value_82, False)
                                                    _stmt_stack[-1].append(value_83)
                                                    raise _Return(value_83)
                                            value_28()
                                        else:
                                            pass
                                else:
                                    pass
                            try:
                                value_84 = local_t2p_l4699_f78c92df6b_2.get()
                                value_85 = value_84 != "return"
                                local_t2p_l4702_a2d78a430f_6.value = value_85
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_86 = local_t2p_l4703_66d62d2c65_11.get()
                                _stmt_stack[-1].append(value_86)
                                value_87 = _storage._copy_722c8d56560652(value_86, False)
                                _stmt_stack[-1].append(value_87)
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = local_t2p_l4697_30586df5a5_0.get()
                                _stmt_stack[-1].append(value_89)
                                value_90 = _storage._copy_722c8d56560652(value_89, False)
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = local_t2p_l4700_4670dfb991_3.get()
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, value_88, value_91, value_93)
                                _stmt_stack[-1].append(value_94)
                                local_t2p_l4707_7b5755b1f8_94 = value_94
                                _roots.scopes[-1].append(local_t2p_l4707_7b5755b1f8_94)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_96 = local_t2p_l4707_7b5755b1f8_94
                                value_97 = _storage._read_tag_722c8d56560652(value_96, _roots.operands[-1])
                                value_98 = value_97 != 7
                                if value_98:
                                    _stmt_stack.append([])
                                    try:
                                        value_99 = local_t2p_l4707_7b5755b1f8_94
                                        value_100 = _storage._copy_722c8d56560652(value_99, False)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = _Cell(value_100)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb(state, value_101)
                                        value_103 = "Iterator result " + value_102
                                        value_104 = value_103 + " is not an object"
                                        value_105 = _Cell(value_104)
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_105)
                                        _stmt_stack[-1].append(value_106)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_107 = local_t2p_l4707_7b5755b1f8_94
                                value_108 = _storage._copy_722c8d56560652(value_107, False)
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell("done")
                                _stmt_stack[-1].append(value_110)
                                value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_109, value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_112)
                                local_t2p_l4708_4888775b1f_113 = value_113
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_115 = local_t2p_l4708_4888775b1f_113
                                if value_115:
                                    try:
                                        local_t2p_l4702_a2d78a430f_6.value = False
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
                                value_116 = local_t2p_l4707_7b5755b1f8_94
                                value_117 = _storage._copy_722c8d56560652(value_116, False)
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell("value")
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_118, value_119)
                                _stmt_stack[-1].append(value_120)
                                local_t2p_l4709_03d0440eea_120 = value_120
                                _roots.scopes[-1].append(local_t2p_l4709_03d0440eea_120)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_122 = _Cell("")
                                _stmt_stack[-1].append(value_122)
                                value_123 = _Cell(1.0)
                                _stmt_stack[-1].append(value_123)
                                value_124 = local_t2p_l4701_bd20534bf3_5.get()
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = local_t2p_l4708_4888775b1f_113
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                def value_128(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_129 = capture0.get()
                                        value_130 = _Cell(value_129)
                                        value_131 = capture1.get()
                                        value_132 = _Cell(value_131)
                                        return value_128(value_130, value_132)
                                    return _Function(fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c, invoke, clone, state._function_code(fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c), (state, capture0, capture1,))
                                value_133 = _roots.keep(value_128(value_125, value_127))
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_122, value_123, value_134)
                                _stmt_stack[-1].append(value_135)
                                local_t2p_l4710_fa9a7e8de7_135 = value_135
                                _roots.scopes[-1].append(local_t2p_l4710_fa9a7e8de7_135)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_137 = _Cell("")
                                _stmt_stack[-1].append(value_137)
                                value_138 = _Cell(1.0)
                                _stmt_stack[-1].append(value_138)
                                value_139 = local_t2p_l4697_30586df5a5_0.get()
                                _stmt_stack[-1].append(value_139)
                                value_140 = _storage._copy_722c8d56560652(value_139, False)
                                _stmt_stack[-1].append(value_140)
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = local_t2p_l4701_bd20534bf3_5.get()
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _roots.keep(local_t2p_l4702_a2d78a430f_6)
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                def value_146(capture0, capture1, capture2):
                                    def invoke(argument3, argument4):
                                        return fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                    def clone():
                                        value_147 = capture0.get()
                                        value_148 = _storage._copy_722c8d56560652(value_147, True)
                                        value_149 = _Cell(value_148)
                                        value_150 = capture1.get()
                                        value_151 = _Cell(value_150)
                                        value_152 = capture2.get()
                                        value_153 = _Cell(value_152)
                                        return value_146(value_149, value_151, value_153)
                                    return _Function(fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45, invoke, clone, state._function_code(fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45), (state, capture0, capture1, capture2,))
                                value_154 = _roots.keep(value_146(value_141, value_143, value_145))
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_137, value_138, value_155)
                                _stmt_stack[-1].append(value_156)
                                local_t2p_l4711_05f245f3ff_156 = value_156
                                _roots.scopes[-1].append(local_t2p_l4711_05f245f3ff_156)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_158 = local_t2p_l4709_03d0440eea_120
                                value_159 = _storage._copy_722c8d56560652(value_158, False)
                                _stmt_stack[-1].append(value_159)
                                value_160 = _Cell(value_159)
                                _stmt_stack[-1].append(value_160)
                                value_161 = local_t2p_l4710_fa9a7e8de7_135
                                value_162 = _storage._copy_722c8d56560652(value_161, False)
                                _stmt_stack[-1].append(value_162)
                                value_163 = _Cell(value_162)
                                _stmt_stack[-1].append(value_163)
                                value_164 = local_t2p_l4711_05f245f3ff_156
                                value_165 = _storage._copy_722c8d56560652(value_164, False)
                                _stmt_stack[-1].append(value_165)
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_160, value_163, value_166)
                            except (_Return, _Thrown) as _stmt_error:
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
                        if value_9.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l4712_e52cbd9c50_167 = _roots.bind(_Cell(value_9.value))
                                _stmt_stack.append([])
                                try:
                                    value_169 = local_t2p_l4702_a2d78a430f_6.get()
                                    if value_169:
                                        def value_170():
                                            _stmt_stack.append([])
                                            try:
                                                value_171 = local_t2p_l4697_30586df5a5_0.get()
                                                _stmt_stack[-1].append(value_171)
                                                value_172 = _storage._copy_722c8d56560652(value_171, False)
                                                _stmt_stack[-1].append(value_172)
                                                value_173 = _Cell(value_172)
                                                _stmt_stack[-1].append(value_173)
                                                value_174 = fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797(state, value_173)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_170()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_175 = local_t2p_l4701_bd20534bf3_5.get()
                                    _stmt_stack[-1].append(value_175)
                                    if value_175 is None:
                                        raise PortableFault(1, None)
                                    value_176 = value_175.get()
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = (value_176._fields[2].get() if value_176._addressed & (1 << 2) else value_176._fields[2])
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _storage._copy_722c8d56560652(value_177, False)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = _Cell(value_178)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_180)
                                    state._heap.poll()
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_182 = local_t2p_l4712_e52cbd9c50_167.get()
                                            value_183 = _storage._copy_722c8d56560652(value_182, False)
                                            value_184 = _Cell(value_183)
                                            value_185 = _Vector([value_184], 1)
                                            local_t2p_l4713_ac9138a00d_185 = _roots.bind(_Cell(value_185))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_187 = _roots.keep(local_t2p_l4713_ac9138a00d_185)
                                        value_188 = value_187
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_179, value_181, value_189)
                                    _stmt_stack[-1].append(value_190)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_191 = local_t2p_l4701_bd20534bf3_5.get()
                _stmt_stack[-1].append(value_191)
                if value_191 is None:
                    raise PortableFault(1, None)
                value_192 = value_191.get()
                _stmt_stack[-1].append(value_192)
                value_193 = (value_192._fields[0].get() if value_192._addressed & (1 << 0) else value_192._fields[0])
                _stmt_stack[-1].append(value_193)
                value_194 = _storage._copy_722c8d56560652(value_193, False)
                _stmt_stack[-1].append(value_194)
                raise _Return(value_194)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c(state, local_t2p_l4714_118e3aa40c_0, local_t2p_l4715_7f044388d8_1, local_t2p_l4716_a412701576_2, local_t2p_l4717_0464d5b07e_3):
    "Generated function: fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c"
    global _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c, unit_51fda80c043a, unit_73e301235121, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c = True
    with state._heap.frame(state, (local_t2p_l4714_118e3aa40c_0, local_t2p_l4715_7f044388d8_1, local_t2p_l4716_a412701576_2, local_t2p_l4717_0464d5b07e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4714_118e3aa40c_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                state._heap.poll()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l4717_0464d5b07e_3.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(0.0)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l4715_7f044388d8_1.get()
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _roots.keep(_Vector([value_20], 1))
                        local_t2p_l4718_49d0d1953e_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l4718_49d0d1953e_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_9, value_11, value_25)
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
            _stmt_stack.append([])
            try:
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45 = False
def fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45(state, local_t2p_l4719_5ee586551e_0, local_t2p_l4720_5dd22bb345_1, local_t2p_l4721_dbe72a609c_2, local_t2p_l4722_974aa9fec1_3, local_t2p_l4723_28fc5f3bdc_4):
    "Generated function: fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45"
    global _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45 = True
    with state._heap.frame(state, (local_t2p_l4719_5ee586551e_0, local_t2p_l4720_5dd22bb345_1, local_t2p_l4721_dbe72a609c_2, local_t2p_l4722_974aa9fec1_3, local_t2p_l4723_28fc5f3bdc_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4721_dbe72a609c_2.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l4719_5ee586551e_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _storage._copy_722c8d56560652(value_8, False)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797(state, value_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l4720_5dd22bb345_1.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_17)
                state._heap.poll()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l4723_28fc5f3bdc_4.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(0.0)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _roots.keep(_Vector([value_23], 1))
                        local_t2p_l4724_758725c720_24 = _roots.bind(_Cell(value_24))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l4724_758725c720_24)
                    value_27 = value_26
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_16, value_18, value_28)
                _stmt_stack[-1].append(value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
