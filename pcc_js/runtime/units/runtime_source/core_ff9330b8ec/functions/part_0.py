# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys
from pcc_js.runtime import _descriptor_index

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68 = False
def fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state):
    "Generated function: fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68"
    global _linked_fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_jsLiteralPrototype_17543__cb485b5f36(state, local_t2p_l697_7c5a81d2ed_0, local_t2p_l698_842daee19c_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsLiteralPrototype_17543__cb485b5f36"
    with state._heap.frame(state, (local_t2p_l697_7c5a81d2ed_0, local_t2p_l698_842daee19c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l697_7c5a81d2ed_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l698_842daee19c_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                    value_9 = value_8 == 6
                    value_10 = value_9
                    if not value_9:
                        value_11 = local_t2p_l698_842daee19c_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                        value_13 = value_12 == 1
                        value_10 = value_13
                    value_6 = value_10
                if value_6:
                    try:
                        value_14 = None
                        try:
                            value_16 = local_t2p_l697_7c5a81d2ed_0.get()
                            if value_16.tag != 6:
                                raise PortableFault(1, None)
                            value_17 = value_16._read(0)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_15 = value_18
                        except PortableFault as value_19:
                            value_14 = value_19
                            value_15 = None
                        value_20 = local_t2p_l698_842daee19c_1.get()
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        if value_14 is not None:
                            raise value_14
                        value_15._cell(0).value = _storage._store_37f69ecb266d05(value_15._cell(0).value, value_21)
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

_linked_fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c = False
def fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, local_t2p_l699_7be156771c_0, local_t2p_l700_7aaa304b72_1, local_t2p_l701_5f794eb7c4_2, local_t2p_l702_aeca9e656a_3):
    "Generated function: fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c"
    global _linked_fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c = True
    with state._heap.frame(state, (local_t2p_l699_7be156771c_0, local_t2p_l700_7aaa304b72_1, local_t2p_l701_5f794eb7c4_2, local_t2p_l702_aeca9e656a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l699_7be156771c_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l700_7aaa304b72_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l701_5f794eb7c4_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l702_aeca9e656a_3.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    try:
                        value_15 = _Vector([], 0)
                        local_t2p_l703_80f3c30de0_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l703_80f3c30de0_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    try:
                        value_20 = _Vector([], 0)
                        local_t2p_l704_98633b8250_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l704_98633b8250_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(32, [value_9, value_11, value_13, value_14, value_19, value_24])
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_7, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = value_27
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_28,))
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

_linked_fn_t2p_rt_core_ts_appendWritableProperty_27_477d140f2a = False
def fn_t2p_rt_core_ts_appendWritableProperty_27_477d140f2a(state, local_t2p_l795_04ea3e215e_0, local_t2p_l796_5bc983b448_1, local_t2p_l797_4bfa0013d6_2, local_t2p_l798_4cfe301086_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_appendWritableProperty_27_477d140f2a"
    global _linked_fn_t2p_rt_core_ts_appendWritableProperty_27_477d140f2a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_appendWritableProperty_27_477d140f2a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_appendWritableProperty_27_477d140f2a = True
    with state._heap.frame(state, (local_t2p_l795_04ea3e215e_0, local_t2p_l796_5bc983b448_1, local_t2p_l797_4bfa0013d6_2, local_t2p_l798_4cfe301086_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l795_04ea3e215e_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l796_5bc983b448_1.get()
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        value_11 = local_t2p_l797_4bfa0013d6_2.get()
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        value_15 = local_t2p_l798_4cfe301086_3.get()
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_10, value_12, value_13, value_14, False, value_15, True, True, "")
                        local_t2p_l799_63244c57b8_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l799_63244c57b8_16)
                    value_19 = value_18
                value_20 = value_8.capacity
                try:
                    value_8.cells.append(_Cell(value_19))
                    value_21 = len(value_8.cells)
                    value_8.capacity = value_20 if value_21 <= value_20 else max(value_21, max(1, value_20 * 2))
                    if value_8.capacity != value_20:
                        value_8.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07 = False
def fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, local_t2p_l831_ccd751c3fb_0, local_t2p_l832_11000a4a39_1, local_t2p_l833_1647a4a6e9_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07"
    global _linked_fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07 = True
    with state._heap.frame(state, (local_t2p_l831_ccd751c3fb_0, local_t2p_l832_11000a4a39_1, local_t2p_l833_1647a4a6e9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        if not _stmt_heap.force_collection:
            if _descriptor_index.define_string(local_t2p_l831_ccd751c3fb_0, local_t2p_l832_11000a4a39_1, local_t2p_l833_1647a4a6e9_2):
                _stmt_heap.poll()
                return None
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l831_ccd751c3fb_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 6
                if value_6:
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
            try:
                value_7 = local_t2p_l831_ccd751c3fb_0.get()
                if value_7.tag != 6:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                value_11 = _storage._copy_798546d244897c(value_10, False)
                local_t2p_l834_20f6b72b5c_11 = value_11
                _roots.scopes[-1].append(local_t2p_l834_20f6b72b5c_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l834_20f6b72b5c_11
                value_15 = _storage._read_tag_798546d244897c(value_13, _stmt_stack[-1])
                value_16 = value_15 == 3
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l832_11000a4a39_1.get()
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_18)
                        local_t2p_l835_11a38ffe53_19 = value_19
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l835_11a38ffe53_19
                        value_22 = value_21 >= 0.0
                        if value_22:
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l831_ccd751c3fb_0.get()
                                _stmt_stack[-1].append(value_23)
                                if value_23.tag != 6:
                                    raise PortableFault(1, None)
                                value_24 = value_23._read(0)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l835_11a38ffe53_19
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l833_1647a4a6e9_2.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayDefineData_45973____017dd32c7e(state, value_25, value_27, value_30)
                            except (_Return, _Thrown) as _stmt_error:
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l831_ccd751c3fb_0.get()
                _stmt_stack[-1].append(value_32)
                if value_32.tag != 6:
                    raise PortableFault(1, None)
                value_33 = value_32._read(0)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l832_11000a4a39_1.get()
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l833_1647a4a6e9_2.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(True)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_34, value_36, value_39, value_40, value_41, value_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsSet_38872____e4c881573f = False
def fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, local_t2p_l882_9d551eadc5_0, local_t2p_l883_04753322ef_1, local_t2p_l884_c044311f5f_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSet_38872____e4c881573f"
    global _linked_fn_t2p_rt_core_ts_jsSet_38872____e4c881573f, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsSet_38872____e4c881573f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsSet_38872____e4c881573f = True
    with state._heap.frame(state, (local_t2p_l882_9d551eadc5_0, local_t2p_l883_04753322ef_1, local_t2p_l884_c044311f5f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l882_9d551eadc5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l883_04753322ef_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l884_c044311f5f_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetMode_38981____5adff4e9d6(state, value_6, value_8, value_11, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_symbolDescription_94044___d6dd54b26c = False
def fn_t2p_rt_core_ts_symbolDescription_94044___d6dd54b26c(state, local_t2p_l1280_d765974cf1_0, local_t2p_l1281_1d37910f04_1):
    "Generated function: fn_t2p_rt_core_ts_symbolDescription_94044___d6dd54b26c"
    global _linked_fn_t2p_rt_core_ts_symbolDescription_94044___d6dd54b26c, unit_8bbb157562b1, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_symbolDescription_94044___d6dd54b26c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_symbolDescription_94044___d6dd54b26c = True
    with state._heap.frame(state, (local_t2p_l1280_d765974cf1_0, local_t2p_l1281_1d37910f04_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1280_d765974cf1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("description")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_symbolValue_93133____e69a985e86(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1282_a3c76ab328_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1282_a3c76ab328_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1282_a3c76ab328_7
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 5
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l1282_a3c76ab328_7
                    if value_13.tag != 5:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    value_12 = value_16
                if value_12:
                    value_18 = local_t2p_l1282_a3c76ab328_7
                    if value_18.tag != 5:
                        raise PortableFault(1, None)
                    value_19 = value_18._read(0)
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_17 = value_23
                else:
                    value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _stmt_stack[-1].append(value_24)
                    value_17 = value_24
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

def fn_t2p_rt_core_ts_jsStringLength_109855____6f4086ee43(state, local_t2p_l1394_5457be2611_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsStringLength_109855____6f4086ee43"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l1394_5457be2611_0.get()
            value_3 = len(value_2.encode('utf-16-le')) // 2
            value_4 = int(value_3) & ((1 << 64) - 1)
            value_5 = float(value_4)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1394_5457be2611_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_stringSlice_116660____b48c3a036d = False
def fn_t2p_rt_core_ts_stringSlice_116660____b48c3a036d(state, local_t2p_l1487_b1015d86fd_0, local_t2p_l1488_22110936e9_1):
    "Generated function: fn_t2p_rt_core_ts_stringSlice_116660____b48c3a036d"
    global _linked_fn_t2p_rt_core_ts_stringSlice_116660____b48c3a036d, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringSlice_116660____b48c3a036d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringSlice_116660____b48c3a036d = True
    with state._heap.frame(state, (local_t2p_l1487_b1015d86fd_0, local_t2p_l1488_22110936e9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1487_b1015d86fd_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("slice")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1489_0387b22330_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1489_0387b22330_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1488_22110936e9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1489_0387b22330_7
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = len(value_15.cells)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = float(value_17)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(0.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_relativeIndex_137593____522f99143a(state, value_13, value_19, value_20)
                local_t2p_l1490_39ba8a5477_21 = value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l1488_22110936e9_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(1.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1489_0387b22330_7
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = len(value_29.cells)
                value_31 = int(value_30) & ((1 << 64) - 1)
                value_32 = float(value_31)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l1489_0387b22330_7
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = len(value_35.cells)
                value_37 = int(value_36) & ((1 << 64) - 1)
                value_38 = float(value_37)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_relativeIndex_137593____522f99143a(state, value_27, value_33, value_39)
                local_t2p_l1491_dd7adf9f24_40 = value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l1490_39ba8a5477_21
                value_43 = local_t2p_l1491_dd7adf9f24_40
                value_44 = value_42 >= value_43
                if value_44:
                    try:
                        value_45 = ""
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_45,))
                        _roots.operands[0].append(value_46)
                        return value_46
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
                value_47 = local_t2p_l1489_0387b22330_7
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l1490_39ba8a5477_21
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l1491_dd7adf9f24_40
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, value_48, value_50, value_52)
                _stmt_stack[-1].append(value_53)
                _roots.operands[0].append(value_53)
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

_linked_fn_t2p_rt_core_ts_stringTrimStart_118630____533dbc69dd = False
def fn_t2p_rt_core_ts_stringTrimStart_118630____533dbc69dd(state, local_t2p_l1515_03dadc0f6a_0, local_t2p_l1516_06f61a9aa2_1):
    "Generated function: fn_t2p_rt_core_ts_stringTrimStart_118630____533dbc69dd"
    global _linked_fn_t2p_rt_core_ts_stringTrimStart_118630____533dbc69dd, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_stringTrimStart_118630____533dbc69dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_stringTrimStart_118630____533dbc69dd = True
    with state._heap.frame(state, (local_t2p_l1515_03dadc0f6a_0, local_t2p_l1516_06f61a9aa2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1515_03dadc0f6a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("trimStart")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_trimUnits_118170____58182d8be4(state, value_5, value_6, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_padUnits_118870____8cedc3dda1 = False
def fn_t2p_rt_core_ts_padUnits_118870____8cedc3dda1(state, local_t2p_l1519_3a6d5b8c39_0, local_t2p_l1520_c39725d8eb_1, local_t2p_l1521_01997123cb_2, local_t2p_l1522_212f692a1a_3):
    "Generated function: fn_t2p_rt_core_ts_padUnits_118870____8cedc3dda1"
    global _linked_fn_t2p_rt_core_ts_padUnits_118870____8cedc3dda1, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_padUnits_118870____8cedc3dda1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_padUnits_118870____8cedc3dda1 = True
    with state._heap.frame(state, (local_t2p_l1519_3a6d5b8c39_0, local_t2p_l1520_c39725d8eb_1, local_t2p_l1521_01997123cb_2, local_t2p_l1522_212f692a1a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1519_3a6d5b8c39_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1521_01997123cb_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a(state, value_7, value_9)
                local_t2p_l1523_60ece38d42_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_12 = local_t2p_l1523_60ece38d42_10
                        value_13 = value_12.encode('utf-16-le')
                        def value_14(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_15 = value_14(value_13)
                        local_t2p_l1524_0d5aecad37_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l1524_0d5aecad37_15)
                    value_18 = value_17
                local_t2p_l1525_6ce5f32d6a_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1525_6ce5f32d6a_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1520_c39725d8eb_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_24)
                local_t2p_l1526_ae5860fdbb_25 = value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l1526_ae5860fdbb_25
                value_28 = local_t2p_l1525_6ce5f32d6a_18
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = len(value_29.cells)
                value_31 = int(value_30) & ((1 << 64) - 1)
                value_32 = float(value_31)
                value_33 = value_27 <= value_32
                if value_33:
                    try:
                        value_34 = local_t2p_l1523_60ece38d42_10
                        value_35 = value_34
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_35,))
                        _roots.operands[0].append(value_36)
                        return value_36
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
                value_37 = local_t2p_l1520_c39725d8eb_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(1.0)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l1527_b5c3df7bb0_40 = value_40
                _roots.scopes[-1].append(local_t2p_l1527_b5c3df7bb0_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l1527_b5c3df7bb0_40
                value_43 = _storage._read_tag_37f69ecb266d05(value_42, _roots.operands[-1])
                value_44 = value_43 == 0
                if value_44:
                    with _roots.heap.scope_context:
                        try:
                            value_46 = _Cell(32.0)
                            value_47 = _Vector([value_46], 1)
                            local_t2p_l1528_573427bb05_47 = _roots.bind(_Cell(value_47))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = _roots.keep(local_t2p_l1528_573427bb05_47)
                        value_50 = value_49
                    value_45 = value_50
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_51 = local_t2p_l1527_b5c3df7bb0_40
                            value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_53)
                            value_55 = value_54.encode('utf-16-le')
                            def value_56(raw):
                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                            value_57 = _roots.keep(value_56(value_55))
                            local_t2p_l1529_2cdfe32e2a_57 = _roots.bind(_Cell(value_57))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_59 = _roots.keep(local_t2p_l1529_2cdfe32e2a_57)
                        value_60 = value_59
                    value_45 = value_60
                local_t2p_l1530_bff00b1b89_60 = value_45
                _roots.scopes[-1].append(local_t2p_l1530_bff00b1b89_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l1530_bff00b1b89_60
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = len(value_63.cells)
                value_65 = int(value_64) & ((1 << 64) - 1)
                value_66 = float(value_65)
                value_67 = value_66 == 0.0
                if value_67:
                    try:
                        value_68 = local_t2p_l1523_60ece38d42_10
                        value_69 = value_68
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_69,))
                        _roots.operands[0].append(value_70)
                        return value_70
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
                value_71 = local_t2p_l1526_ae5860fdbb_25
                value_72 = value_71 > 536870888.0
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("Invalid string length")
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_74, value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_77)
                        _stmt_stack[-1].append(value_78)
                        _roots.operands[0].append(value_78)
                        return value_78
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_79 = _Vector([], 0)
                        local_t2p_l1531_b5bcb4915c_79 = _roots.bind(_Cell(value_79))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_81 = _roots.keep(local_t2p_l1531_b5bcb4915c_79)
                    value_82 = value_81
                local_t2p_l1532_3de3f6f628_82 = value_82
                _roots.scopes[-1].append(local_t2p_l1532_3de3f6f628_82)
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = local_t2p_l1526_ae5860fdbb_25
                value_85 = local_t2p_l1525_6ce5f32d6a_18
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                value_87 = len(value_86.cells)
                value_88 = int(value_87) & ((1 << 64) - 1)
                value_89 = float(value_88)
                value_90 = value_84 - value_89
                local_t2p_l1533_4e7cc570f9_90 = value_90
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_92 = local_t2p_l1522_212f692a1a_3.get()
                value_93 = not (value_92)
                if value_93:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l1534_2f0126af09_93 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_95 = local_t2p_l1534_2f0126af09_93
                                    value_96 = local_t2p_l1525_6ce5f32d6a_18
                                    if value_96 is None:
                                        raise PortableFault(1, None)
                                    value_97 = value_96.get()
                                    value_98 = len(value_97.cells)
                                    value_99 = int(value_98) & ((1 << 64) - 1)
                                    value_100 = float(value_99)
                                    value_101 = value_95 < value_100
                                    value_102 = value_101
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_102:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_103 = local_t2p_l1532_3de3f6f628_82
                                        if value_103 is None:
                                            raise PortableFault(1, None)
                                        value_104 = value_103.get()
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l1525_6ce5f32d6a_18
                                        if value_105 is None:
                                            raise PortableFault(1, None)
                                        value_106 = value_105.get()
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = local_t2p_l1534_2f0126af09_93
                                        value_108 = value_107
                                        if math.isnan(value_108):
                                            value_108 = 0
                                        elif math.isinf(value_108):
                                            value_108 = ((1 << 64) - 1) if value_108 > 0 else 0
                                        else:
                                            value_108 = int(value_108)
                                        value_109 = int(value_108) & ((1 << 64) - 1)
                                        if value_109 < 0 or value_109 >= len(value_106.cells):
                                            raise PortableFault(1, None)
                                        value_110 = value_106.cells[value_109].get()
                                        value_111 = value_104.capacity
                                        try:
                                            value_104.cells.append(_Cell(value_110))
                                            value_112 = len(value_104.cells)
                                            value_104.capacity = value_111 if value_112 <= value_111 else max(value_112, max(1, value_111 * 2))
                                            if value_104.capacity != value_111:
                                                value_104.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_113 = local_t2p_l1534_2f0126af09_93
                                        value_114 = value_113 + 1.0
                                        local_t2p_l1534_2f0126af09_93 = value_114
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1535_5856fc5108_114 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_116 = local_t2p_l1535_5856fc5108_114
                            value_117 = local_t2p_l1533_4e7cc570f9_90
                            value_118 = value_116 < value_117
                            value_119 = value_118
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_119:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_120 = local_t2p_l1532_3de3f6f628_82
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l1530_bff00b1b89_60
                                if value_122 is None:
                                    raise PortableFault(1, None)
                                value_123 = value_122.get()
                                _stmt_stack[-1].append(value_123)
                                value_124 = local_t2p_l1535_5856fc5108_114
                                value_125 = local_t2p_l1530_bff00b1b89_60
                                if value_125 is None:
                                    raise PortableFault(1, None)
                                value_126 = value_125.get()
                                _stmt_stack[-1].append(value_126)
                                value_127 = len(value_126.cells)
                                value_128 = int(value_127) & ((1 << 64) - 1)
                                value_129 = float(value_128)
                                if value_129 == 0.0:
                                    value_130 = float('nan')
                                else:
                                    try:
                                        value_130 = math.fmod(value_124, value_129)
                                    except ValueError:
                                        value_130 = float('nan')
                                value_131 = value_130
                                if math.isnan(value_131):
                                    value_131 = 0
                                elif math.isinf(value_131):
                                    value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                                else:
                                    value_131 = int(value_131)
                                value_132 = int(value_131) & ((1 << 64) - 1)
                                if value_132 < 0 or value_132 >= len(value_123.cells):
                                    raise PortableFault(1, None)
                                value_133 = value_123.cells[value_132].get()
                                value_134 = value_121.capacity
                                try:
                                    value_121.cells.append(_Cell(value_133))
                                    value_135 = len(value_121.cells)
                                    value_121.capacity = value_134 if value_135 <= value_134 else max(value_135, max(1, value_134 * 2))
                                    if value_121.capacity != value_134:
                                        value_121.owner = object()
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
                                value_136 = local_t2p_l1535_5856fc5108_114
                                value_137 = value_136 + 1.0
                                local_t2p_l1535_5856fc5108_114 = value_137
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
                value_138 = local_t2p_l1522_212f692a1a_3.get()
                if value_138:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l1536_d8bb7059b9_138 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_140 = local_t2p_l1536_d8bb7059b9_138
                                    value_141 = local_t2p_l1525_6ce5f32d6a_18
                                    if value_141 is None:
                                        raise PortableFault(1, None)
                                    value_142 = value_141.get()
                                    value_143 = len(value_142.cells)
                                    value_144 = int(value_143) & ((1 << 64) - 1)
                                    value_145 = float(value_144)
                                    value_146 = value_140 < value_145
                                    value_147 = value_146
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_147:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_148 = local_t2p_l1532_3de3f6f628_82
                                        if value_148 is None:
                                            raise PortableFault(1, None)
                                        value_149 = value_148.get()
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = local_t2p_l1525_6ce5f32d6a_18
                                        if value_150 is None:
                                            raise PortableFault(1, None)
                                        value_151 = value_150.get()
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = local_t2p_l1536_d8bb7059b9_138
                                        value_153 = value_152
                                        if math.isnan(value_153):
                                            value_153 = 0
                                        elif math.isinf(value_153):
                                            value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                                        else:
                                            value_153 = int(value_153)
                                        value_154 = int(value_153) & ((1 << 64) - 1)
                                        if value_154 < 0 or value_154 >= len(value_151.cells):
                                            raise PortableFault(1, None)
                                        value_155 = value_151.cells[value_154].get()
                                        value_156 = value_149.capacity
                                        try:
                                            value_149.cells.append(_Cell(value_155))
                                            value_157 = len(value_149.cells)
                                            value_149.capacity = value_156 if value_157 <= value_156 else max(value_157, max(1, value_156 * 2))
                                            if value_149.capacity != value_156:
                                                value_149.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_158 = local_t2p_l1536_d8bb7059b9_138
                                        value_159 = value_158 + 1.0
                                        local_t2p_l1536_d8bb7059b9_138 = value_159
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_160 = local_t2p_l1532_3de3f6f628_82
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(0.0)
                _stmt_stack[-1].append(value_162)
                value_163 = local_t2p_l1532_3de3f6f628_82
                if value_163 is None:
                    raise PortableFault(1, None)
                value_164 = value_163.get()
                _stmt_stack[-1].append(value_164)
                value_165 = len(value_164.cells)
                value_166 = int(value_165) & ((1 << 64) - 1)
                value_167 = float(value_166)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, value_161, value_162, value_168)
                _stmt_stack[-1].append(value_169)
                _roots.operands[0].append(value_169)
                return value_169
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_stringReplaceAll_125204___a8d12d44f1 = False
def fn_t2p_rt_core_ts_stringReplaceAll_125204___a8d12d44f1(state, local_t2p_l1622_fa4d1e5576_0, local_t2p_l1623_8aa01d5e3c_1):
    "Generated function: fn_t2p_rt_core_ts_stringReplaceAll_125204___a8d12d44f1"
    global _linked_fn_t2p_rt_core_ts_stringReplaceAll_125204___a8d12d44f1, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringReplaceAll_125204___a8d12d44f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringReplaceAll_125204___a8d12d44f1 = True
    with state._heap.frame(state, (local_t2p_l1622_fa4d1e5576_0, local_t2p_l1623_8aa01d5e3c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1622_fa4d1e5576_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_5)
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
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1623_8aa01d5e3c_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1624_6b6b94acf3_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1624_6b6b94acf3_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1624_6b6b94acf3_10
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsIsRegExp_112027____38e083f74e(state, value_14)
                if value_15:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l1624_6b6b94acf3_10
                            value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell("flags")
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_18, value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_21)
                            _stmt_stack[-1].append(value_22)
                            local_t2p_l1625_475a7b3033_22 = value_22
                            _roots.scopes[-1].append(local_t2p_l1625_475a7b3033_22)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_24 = local_t2p_l1625_475a7b3033_22
                                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_26)
                                    value_28 = value_27.encode('utf-16-le')
                                    def value_29(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_30 = _roots.keep(value_29(value_28))
                                    local_t2p_l1626_4b7331ba58_30 = _roots.bind(_Cell(value_30))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_32 = _roots.keep(local_t2p_l1626_4b7331ba58_30)
                                value_33 = value_32
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            with _roots.heap.scope_context:
                                try:
                                    value_35 = _Cell(103.0)
                                    value_36 = _Vector([value_35], 1)
                                    local_t2p_l1627_840b758a66_36 = _roots.bind(_Cell(value_36))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_38 = _roots.keep(local_t2p_l1627_840b758a66_36)
                                value_39 = value_38
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(0.0)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_232313f05355.fn_t2p_rt_core_ts_unitsIndexOf_112853____798238ba66(state, value_34, value_40, value_41)
                            value_43 = value_42 < 0.0
                            if value_43:
                                _stmt_stack.append([])
                                try:
                                    value_44 = _Cell("String.prototype.replaceAll called with a non-global RegExp argument")
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_44)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l1624_6b6b94acf3_10
                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("replace")
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_symbolMethod_96427____e0885a2d7b(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l1628_92e2eb1007_50 = value_50
                _roots.scopes[-1].append(local_t2p_l1628_92e2eb1007_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l1628_92e2eb1007_50
                value_53 = _storage._read_tag_37f69ecb266d05(value_52, _roots.operands[-1])
                value_54 = value_53 != 0
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l1628_92e2eb1007_50
                        value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l1624_6b6b94acf3_10
                        value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l1622_fa4d1e5576_0.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l1623_8aa01d5e3c_1.get()
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell(1.0)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_65, value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = _roots.keep(_Vector([value_63, value_68], 2))
                                local_t2p_l1629_225115dc4e_69 = _roots.bind(_Cell(value_69))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_71 = _roots.keep(local_t2p_l1629_225115dc4e_69)
                            value_72 = value_71
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_57, value_60, value_73)
                        _stmt_stack[-1].append(value_74)
                        _roots.operands[0].append(value_74)
                        return value_74
                    except (_Return, _Thrown) as _stmt_error:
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
                value_75 = local_t2p_l1622_fa4d1e5576_0.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l1623_8aa01d5e3c_1.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("replaceAll")
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(True)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_de618a50001c.fn_t2p_rt_core_ts_replaceUnits_123463____aea3bf6a48(state, value_77, value_79, value_80, value_81)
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

def fn_t2p_rt_core_ts_isCasedLetter_130071____0f4caf2be6(state, local_t2p_l1675_fb8b5f4f14_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isCasedLetter_130071____0f4caf2be6"
    with state._heap.frame(state, (local_t2p_l1675_fb8b5f4f14_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1675_fb8b5f4f14_0.get()
                value_3 = value_2 >= 65.0
                value_4 = value_3
                if value_3:
                    value_5 = local_t2p_l1675_fb8b5f4f14_0.get()
                    value_6 = value_5 <= 90.0
                    value_4 = value_6
                value_7 = value_4
                if not value_4:
                    value_8 = local_t2p_l1675_fb8b5f4f14_0.get()
                    value_9 = value_8 >= 97.0
                    value_10 = value_9
                    if value_9:
                        value_11 = local_t2p_l1675_fb8b5f4f14_0.get()
                        value_12 = value_11 <= 122.0
                        value_10 = value_12
                    value_7 = value_10
                if value_7:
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
                value_13 = local_t2p_l1675_fb8b5f4f14_0.get()
                value_14 = value_13 >= 192.0
                value_15 = value_14
                if value_14:
                    value_16 = local_t2p_l1675_fb8b5f4f14_0.get()
                    value_17 = value_16 <= 591.0
                    value_15 = value_17
                value_18 = value_15
                if value_15:
                    value_19 = local_t2p_l1675_fb8b5f4f14_0.get()
                    value_20 = value_19 != 215.0
                    value_18 = value_20
                value_21 = value_18
                if value_18:
                    value_22 = local_t2p_l1675_fb8b5f4f14_0.get()
                    value_23 = value_22 != 247.0
                    value_21 = value_23
                if value_21:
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
                value_24 = local_t2p_l1675_fb8b5f4f14_0.get()
                value_25 = value_24 >= 902.0
                value_26 = value_25
                if value_25:
                    value_27 = local_t2p_l1675_fb8b5f4f14_0.get()
                    value_28 = value_27 <= 1023.0
                    value_26 = value_28
                value_29 = value_26
                if value_26:
                    value_30 = local_t2p_l1675_fb8b5f4f14_0.get()
                    value_31 = value_30 != 903.0
                    value_29 = value_31
                if value_29:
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
                value_32 = local_t2p_l1675_fb8b5f4f14_0.get()
                value_33 = value_32 >= 1024.0
                value_34 = value_33
                if value_33:
                    value_35 = local_t2p_l1675_fb8b5f4f14_0.get()
                    value_36 = value_35 <= 1327.0
                    value_34 = value_36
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

_linked_fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_0c308c8408 = False
def fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_0c308c8408(state, local_t2p_l1709_3be538cd91_0, local_t2p_l1710_9db5d9f9de_1):
    "Generated function: fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_0c308c8408"
    global _linked_fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_0c308c8408, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_0c308c8408:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_0c308c8408 = True
    with state._heap.frame(state, (local_t2p_l1709_3be538cd91_0, local_t2p_l1710_9db5d9f9de_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1709_3be538cd91_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("toLocaleUpperCase")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_caseMap_133924____71e28b4e58(state, value_5, value_6, value_7)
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

_linked_fn_t2p_rt_core_ts_joinElements_137867____223d43128f = False
def fn_t2p_rt_core_ts_joinElements_137867____223d43128f(state, local_t2p_l1735_548abfbf50_0, local_t2p_l1736_d5257b47c1_1) -> str:
    "Generated function: fn_t2p_rt_core_ts_joinElements_137867____223d43128f"
    global _linked_fn_t2p_rt_core_ts_joinElements_137867____223d43128f, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_joinElements_137867____223d43128f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_joinElements_137867____223d43128f = True
    with state._heap.frame(state, (local_t2p_l1735_548abfbf50_0, local_t2p_l1736_d5257b47c1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l1737_c8d83a8490_2 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l1738_b927b68822_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_5 = local_t2p_l1738_b927b68822_3
                            value_6 = local_t2p_l1735_548abfbf50_0.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = len(value_7.cells)
                            value_9 = int(value_8) & ((1 << 64) - 1)
                            value_10 = float(value_9)
                            value_11 = value_5 < value_10
                            value_12 = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_12:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_13 = local_t2p_l1738_b927b68822_3
                                    value_14 = value_13 > 0.0
                                    if value_14:
                                        def value_15():
                                            nonlocal local_t2p_l1737_c8d83a8490_2, local_t2p_l1738_b927b68822_3
                                            try:
                                                value_16 = local_t2p_l1737_c8d83a8490_2
                                                value_17 = local_t2p_l1736_d5257b47c1_1.get()
                                                value_18 = value_16 + value_17
                                                local_t2p_l1737_c8d83a8490_2 = value_18
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_15()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_19 = local_t2p_l1735_548abfbf50_0.get()
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    value_21 = local_t2p_l1738_b927b68822_3
                                    value_22 = value_21
                                    if math.isnan(value_22):
                                        value_22 = 0
                                    elif math.isinf(value_22):
                                        value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                    else:
                                        value_22 = int(value_22)
                                    value_23 = int(value_22) & ((1 << 64) - 1)
                                    if value_23 < 0 or value_23 >= len(value_20.cells):
                                        raise PortableFault(1, None)
                                    value_24 = value_20.cells[value_23].get()
                                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                    local_t2p_l1739_18e2cbe73b_25 = _roots.bind(_Cell(value_25))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l1739_18e2cbe73b_25.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _storage._read_tag_37f69ecb266d05(value_27, _roots.operands[-1])
                                    value_29 = value_28 != 0
                                    value_30 = value_29
                                    if value_29:
                                        value_31 = local_t2p_l1739_18e2cbe73b_25.get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _storage._read_tag_37f69ecb266d05(value_31, _roots.operands[-1])
                                        value_33 = value_32 != 1
                                        value_30 = value_33
                                    if value_30:
                                        def value_34():
                                            nonlocal local_t2p_l1737_c8d83a8490_2, local_t2p_l1738_b927b68822_3
                                            with _roots.heap.statement_context:
                                                value_35 = local_t2p_l1737_c8d83a8490_2
                                                value_36 = local_t2p_l1739_18e2cbe73b_25.get()
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = _Cell(value_37)
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_38)
                                                value_40 = value_35 + value_39
                                                local_t2p_l1737_c8d83a8490_2 = value_40
                                        value_34()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_41 = local_t2p_l1738_b927b68822_3
                                value_42 = value_41 + 1.0
                                local_t2p_l1738_b927b68822_3 = value_42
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
                value_43 = local_t2p_l1737_c8d83a8490_2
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

_linked_fn_t2p_rt_core_ts_arrayPush_138152____06b179f349 = False
def fn_t2p_rt_core_ts_arrayPush_138152____06b179f349(state, local_t2p_l1740_c799d710c8_0, local_t2p_l1741_52cb2ec999_1):
    "Generated function: fn_t2p_rt_core_ts_arrayPush_138152____06b179f349"
    global _linked_fn_t2p_rt_core_ts_arrayPush_138152____06b179f349, unit_232313f05355, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayPush_138152____06b179f349:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayPush_138152____06b179f349 = True
    with state._heap.frame(state, (local_t2p_l1740_c799d710c8_0, local_t2p_l1741_52cb2ec999_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1740_c799d710c8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_5)
                local_t2p_l1742_86d2310fff_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1743_be3afb5a83_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l1743_be3afb5a83_7
                            value_10 = local_t2p_l1741_52cb2ec999_1.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_9 < value_14
                            value_16 = value_15
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l1740_c799d710c8_0.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l1742_86d2310fff_6
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l1741_52cb2ec999_1.get()
                                _stmt_stack[-1].append(value_22)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l1743_be3afb5a83_7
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
                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetIndex_45869____5092129ded(state, value_19, value_21, value_29)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_31 = local_t2p_l1742_86d2310fff_6
                                value_32 = value_31 + 1.0
                                local_t2p_l1742_86d2310fff_6 = value_32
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
                                value_33 = local_t2p_l1743_be3afb5a83_7
                                value_34 = value_33 + 1.0
                                local_t2p_l1743_be3afb5a83_7 = value_34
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
                value_35 = local_t2p_l1740_c799d710c8_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("length")
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1742_86d2310fff_6
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_37, value_38, value_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l1742_86d2310fff_6
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_45)
                _stmt_stack[-1].append(value_46)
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

_linked_fn_t2p_rt_core_ts_arrayFilter_143034____720ae1191a = False
def fn_t2p_rt_core_ts_arrayFilter_143034____720ae1191a(state, local_t2p_l1794_f965f68674_0, local_t2p_l1795_d9fa071600_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFilter_143034____720ae1191a"
    global _linked_fn_t2p_rt_core_ts_arrayFilter_143034____720ae1191a, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayFilter_143034____720ae1191a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayFilter_143034____720ae1191a = True
    with state._heap.frame(state, (local_t2p_l1794_f965f68674_0, local_t2p_l1795_d9fa071600_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1794_f965f68674_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_5)
                local_t2p_l1796_098da13589_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1795_d9fa071600_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1797_583abe6cce_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1797_583abe6cce_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireCallable_137332____fca75c8af7(state, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1795_d9fa071600_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1798_f92d3c0738_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l1794_f965f68674_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arraySpeciesCreate_141346_26d3584d76(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l1799_9a9d270da1_26 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1800_9f6d11f8b0_27 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l1801_9eb8df6596_28 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_30 = local_t2p_l1801_9eb8df6596_28
                            value_31 = local_t2p_l1796_098da13589_6
                            value_32 = value_30 < value_31
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_34 = local_t2p_l1801_9eb8df6596_28
                                            local_t2p_l1802_17c11b5b6a_34 = value_34
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_36 = local_t2p_l1802_17c11b5b6a_34
                                        value_37 = value_36 == 0.0
                                        if value_37:
                                            value_38 = "0"
                                        else:
                                            value_39 = local_t2p_l1802_17c11b5b6a_34
                                            value_40 = _roots.keep(_t2p_float_text(value_39, 64, "Decimal"))
                                            value_38 = value_40
                                        value_41 = _roots.keep(value_38)
                                    value_42 = "" + value_41
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    local_t2p_l1803_f4c2f3757b_44 = _roots.bind(_Cell(value_44))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_46 = local_t2p_l1794_f965f68674_0.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l1803_f4c2f3757b_44.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47(state, value_48, value_51)
                                    if value_52:
                                        def value_53():
                                            nonlocal local_t2p_l1796_098da13589_6, local_t2p_l1800_9f6d11f8b0_27, local_t2p_l1801_9eb8df6596_28
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_54 = local_t2p_l1794_f965f68674_0.get()
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = _Cell(value_55)
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = local_t2p_l1803_f4c2f3757b_44.get()
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = _Cell(value_58)
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_56, value_59)
                                                    _stmt_stack[-1].append(value_60)
                                                    local_t2p_l1804_e97a3c71a2_60 = value_60
                                                    _roots.scopes[-1].append(local_t2p_l1804_e97a3c71a2_60)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_62 = local_t2p_l1797_583abe6cce_11.get()
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                                                    _stmt_stack[-1].append(value_63)
                                                    value_64 = _Cell(value_63)
                                                    _stmt_stack[-1].append(value_64)
                                                    value_65 = local_t2p_l1798_f92d3c0738_20.get()
                                                    _stmt_stack[-1].append(value_65)
                                                    value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = _Cell(value_66)
                                                    _stmt_stack[-1].append(value_67)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_68 = local_t2p_l1804_e97a3c71a2_60
                                                            value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                                                            _stmt_stack[-1].append(value_69)
                                                            value_70 = _Cell(value_69)
                                                            _stmt_stack[-1].append(value_70)
                                                            value_71 = local_t2p_l1801_9eb8df6596_28
                                                            value_72 = _Cell(value_71)
                                                            _stmt_stack[-1].append(value_72)
                                                            value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_72)
                                                            _stmt_stack[-1].append(value_73)
                                                            value_74 = _Cell(value_73)
                                                            _stmt_stack[-1].append(value_74)
                                                            value_75 = local_t2p_l1794_f965f68674_0.get()
                                                            _stmt_stack[-1].append(value_75)
                                                            value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                                                            _stmt_stack[-1].append(value_76)
                                                            value_77 = _Cell(value_76)
                                                            _stmt_stack[-1].append(value_77)
                                                            value_78 = _roots.keep(_Vector([value_70, value_74, value_77], 3))
                                                            local_t2p_l1805_e6b1443515_78 = _roots.bind(_Cell(value_78))
                                                        value_80 = _roots.keep(local_t2p_l1805_e6b1443515_78)
                                                        value_81 = value_80
                                                    value_82 = _Cell(value_81)
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_64, value_67, value_82)
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = _Cell(value_83)
                                                    _stmt_stack[-1].append(value_84)
                                                    value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_84)
                                                    if value_85:
                                                        with _roots.heap.statement_context:
                                                            value_86 = local_t2p_l1799_9a9d270da1_26.get()
                                                            _stmt_stack[-1].append(value_86)
                                                            value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                                                            _stmt_stack[-1].append(value_87)
                                                            value_88 = _Cell(value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_89 = local_t2p_l1800_9f6d11f8b0_27
                                                                    local_t2p_l1806_b3808705ac_89 = value_89
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_91 = local_t2p_l1806_b3808705ac_89
                                                                value_92 = value_91 == 0.0
                                                                if value_92:
                                                                    value_93 = "0"
                                                                else:
                                                                    value_94 = local_t2p_l1806_b3808705ac_89
                                                                    value_95 = _roots.keep(_t2p_float_text(value_94, 64, "Decimal"))
                                                                    value_93 = value_95
                                                                value_96 = _roots.keep(value_93)
                                                            value_97 = "" + value_96
                                                            value_98 = _Cell(value_97)
                                                            _stmt_stack[-1].append(value_98)
                                                            value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_98)
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = _Cell(value_99)
                                                            _stmt_stack[-1].append(value_100)
                                                            value_101 = local_t2p_l1804_e97a3c71a2_60
                                                            value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = _Cell(value_102)
                                                            _stmt_stack[-1].append(value_103)
                                                            value_104 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefineKeyValue_98257____d9bf882c19(state, value_88, value_100, value_103)
                                                        try:
                                                            value_105 = local_t2p_l1800_9f6d11f8b0_27
                                                            value_106 = value_105 + 1.0
                                                            local_t2p_l1800_9f6d11f8b0_27 = value_106
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                        value_53()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_107 = local_t2p_l1801_9eb8df6596_28
                                value_108 = value_107 + 1.0
                                local_t2p_l1801_9eb8df6596_28 = value_108
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_109 = local_t2p_l1799_9a9d270da1_26.get()
                value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                _roots.operands[0].append(value_110)
                return value_110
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

_linked_fn_t2p_rt_core_ts_arrayUnshift_150407____a4b45b3b1d = False
def fn_t2p_rt_core_ts_arrayUnshift_150407____a4b45b3b1d(state, local_t2p_l1918_cd59199580_0, local_t2p_l1919_245eb2d1b6_1):
    "Generated function: fn_t2p_rt_core_ts_arrayUnshift_150407____a4b45b3b1d"
    global _linked_fn_t2p_rt_core_ts_arrayUnshift_150407____a4b45b3b1d, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_ac2a4879f67a, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayUnshift_150407____a4b45b3b1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayUnshift_150407____a4b45b3b1d = True
    with state._heap.frame(state, (local_t2p_l1918_cd59199580_0, local_t2p_l1919_245eb2d1b6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l1918_cd59199580_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _roots.keep(_Vector([value_9], 1))
                        local_t2p_l1920_54b69cf605_10 = _roots.bind(_Cell(value_10))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l1920_54b69cf605_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_objectCall_258730____8cf22a614d(state, value_4, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1921_250bb7ad7b_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1921_250bb7ad7b_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1921_250bb7ad7b_15
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("length")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_22)
                local_t2p_l1922_623a4edd21_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l1922_623a4edd21_23
                value_26 = value_25 < 0.0
                if value_26:
                    try:
                        local_t2p_l1922_623a4edd21_23 = 0.0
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
                value_27 = local_t2p_l1922_623a4edd21_23
                value_28 = value_27 > 9007199254740991.0
                if value_28:
                    try:
                        local_t2p_l1922_623a4edd21_23 = 9007199254740991.0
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
                value_29 = local_t2p_l1919_245eb2d1b6_1.get()
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = len(value_30.cells)
                value_32 = int(value_31) & ((1 << 64) - 1)
                value_33 = float(value_32)
                value_34 = value_33 > 0.0
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l1922_623a4edd21_23
                        value_36 = local_t2p_l1919_245eb2d1b6_1.get()
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = len(value_37.cells)
                        value_39 = int(value_38) & ((1 << 64) - 1)
                        value_40 = float(value_39)
                        value_41 = value_35 + value_40
                        value_42 = value_41 > 9007199254740991.0
                        if value_42:
                            _stmt_stack.append([])
                            try:
                                value_43 = _Cell("Invalid array length")
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_43)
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
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l1921_250bb7ad7b_15
                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l1922_623a4edd21_23
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(0.0)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(0.0)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l1919_245eb2d1b6_1.get()
                        _stmt_stack[-1].append(value_52)
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = len(value_53.cells)
                        value_55 = int(value_54) & ((1 << 64) - 1)
                        value_56 = float(value_55)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayMoveTail_148945____b9522d2237(state, value_47, value_49, value_50, value_51, value_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                            local_t2p_l1923_213ce400fc_58 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_60 = local_t2p_l1923_213ce400fc_58
                                    value_61 = local_t2p_l1919_245eb2d1b6_1.get()
                                    if value_61 is None:
                                        raise PortableFault(1, None)
                                    value_62 = value_61.get()
                                    value_63 = len(value_62.cells)
                                    value_64 = int(value_63) & ((1 << 64) - 1)
                                    value_65 = float(value_64)
                                    value_66 = value_60 < value_65
                                    value_67 = value_66
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_67:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_68 = local_t2p_l1921_250bb7ad7b_15
                                        value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = local_t2p_l1923_213ce400fc_58
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = local_t2p_l1919_245eb2d1b6_1.get()
                                        _stmt_stack[-1].append(value_73)
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = local_t2p_l1923_213ce400fc_58
                                        value_76 = value_75
                                        if math.isnan(value_76):
                                            value_76 = 0
                                        elif math.isinf(value_76):
                                            value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                                        else:
                                            value_76 = int(value_76)
                                        value_77 = int(value_76) & ((1 << 64) - 1)
                                        if value_77 < 0 or value_77 >= len(value_74.cells):
                                            raise PortableFault(1, None)
                                        value_78 = value_74.cells[value_77].get()
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetIndex_45869____5092129ded(state, value_70, value_72, value_80)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_82 = local_t2p_l1923_213ce400fc_58
                                        value_83 = value_82 + 1.0
                                        local_t2p_l1923_213ce400fc_58 = value_83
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = local_t2p_l1921_250bb7ad7b_15
                value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("length")
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l1922_623a4edd21_23
                value_89 = local_t2p_l1919_245eb2d1b6_1.get()
                _stmt_stack[-1].append(value_89)
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89.get()
                _stmt_stack[-1].append(value_90)
                value_91 = len(value_90.cells)
                value_92 = int(value_91) & ((1 << 64) - 1)
                value_93 = float(value_92)
                value_94 = value_88 + value_93
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_86, value_87, value_97)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_99 = local_t2p_l1922_623a4edd21_23
                value_100 = local_t2p_l1919_245eb2d1b6_1.get()
                _stmt_stack[-1].append(value_100)
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100.get()
                _stmt_stack[-1].append(value_101)
                value_102 = len(value_101.cells)
                value_103 = int(value_102) & ((1 << 64) - 1)
                value_104 = float(value_103)
                value_105 = value_99 + value_104
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_106)
                _stmt_stack[-1].append(value_107)
                _roots.operands[0].append(value_107)
                return value_107
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_functionBind_156460____7f7f8a920f = False
def fn_t2p_rt_core_ts_functionBind_156460____7f7f8a920f(state, local_t2p_l1979_35e71cff7b_0, local_t2p_l1980_83959ea4b5_1):
    "Generated function: fn_t2p_rt_core_ts_functionBind_156460____7f7f8a920f"
    global _linked_fn_t2p_rt_core_ts_functionBind_156460____7f7f8a920f, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_functionBind_156460____7f7f8a920f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_functionBind_156460____7f7f8a920f = True
    with state._heap.frame(state, (local_t2p_l1979_35e71cff7b_0, local_t2p_l1980_83959ea4b5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1979_35e71cff7b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_5)
                value_7 = not (value_6)
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l1979_35e71cff7b_0.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                    value_11 = value_10 != 6
                    value_8 = value_11
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("Bind must be called on a function")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_12)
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
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l1981_c0379a5fc1_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l1981_c0379a5fc1_14)
                    value_17 = value_16
                local_t2p_l1982_6cf48d280e_17 = value_17
                _roots.scopes[-1].append(local_t2p_l1982_6cf48d280e_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1983_bde9d906fe_18 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_20 = local_t2p_l1983_bde9d906fe_18
                            value_21 = local_t2p_l1980_83959ea4b5_1.get()
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = len(value_22.cells)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_20 < value_25
                            value_27 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_27:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l1982_6cf48d280e_17
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l1980_83959ea4b5_1.get()
                                _stmt_stack[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l1983_bde9d906fe_18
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
                                _stmt_stack[-1].append(value_35)
                                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                _stmt_stack[-1].append(value_36)
                                value_37 = value_29.capacity
                                try:
                                    value_29.cells.append(_Cell(value_36))
                                    value_38 = len(value_29.cells)
                                    value_29.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                                    if value_29.capacity != value_37:
                                        value_29.owner = object()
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
                                value_39 = local_t2p_l1983_bde9d906fe_18
                                value_40 = value_39 + 1.0
                                local_t2p_l1983_bde9d906fe_18 = value_40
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
                value_41 = local_t2p_l1979_35e71cff7b_0.get()
                _stmt_stack[-1].append(value_41)
                if value_41.tag != 6:
                    raise PortableFault(1, None)
                value_42 = value_41._read(0)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l1979_35e71cff7b_0.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l1980_83959ea4b5_1.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(0.0)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l1982_6cf48d280e_17
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(6, [value_48, value_53, value_55])
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_45, value_57)
                _stmt_stack[-1].append(value_58)
                local_t2p_l1984_2b51bcf4b0_58 = value_58
                _roots.scopes[-1].append(local_t2p_l1984_2b51bcf4b0_58)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1985_5cf8a280ac_59 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l1979_35e71cff7b_0.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("length")
                _stmt_stack[-1].append(value_64)
                value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_63, value_64)
                if value_65:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_66 = local_t2p_l1979_35e71cff7b_0.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell("length")
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_68, value_69)
                            _stmt_stack[-1].append(value_70)
                            local_t2p_l1986_f10bbc911d_70 = value_70
                            _roots.scopes[-1].append(local_t2p_l1986_f10bbc911d_70)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_72 = local_t2p_l1986_f10bbc911d_70
                            value_73 = _storage._read_tag_37f69ecb266d05(value_72, _roots.operands[-1])
                            value_74 = value_73 == 3
                            if value_74:
                                _stmt_stack.append([])
                                try:
                                    value_75 = local_t2p_l1986_f10bbc911d_70
                                    value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_77)
                                    local_t2p_l1987_b6d538e9cc_78 = value_78
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_80 = local_t2p_l1987_b6d538e9cc_78
                                    value_81 = local_t2p_l1982_6cf48d280e_17
                                    if value_81 is None:
                                        raise PortableFault(1, None)
                                    value_82 = value_81.get()
                                    value_83 = len(value_82.cells)
                                    value_84 = int(value_83) & ((1 << 64) - 1)
                                    value_85 = float(value_84)
                                    value_86 = value_80 - value_85
                                    local_t2p_l1985_5cf8a280ac_59 = value_86
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_87 = local_t2p_l1985_5cf8a280ac_59
                                    value_88 = value_87 < 0.0
                                    if value_88:
                                        def value_89():
                                            nonlocal local_t2p_l1985_5cf8a280ac_59, local_t2p_l1987_b6d538e9cc_78
                                            try:
                                                local_t2p_l1985_5cf8a280ac_59 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_89()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                value_90 = local_t2p_l1979_35e71cff7b_0.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("name")
                _stmt_stack[-1].append(value_93)
                value_94 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_92, value_93)
                _stmt_stack[-1].append(value_94)
                local_t2p_l1988_484bf9175f_94 = value_94
                _roots.scopes[-1].append(local_t2p_l1988_484bf9175f_94)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_96 = local_t2p_l1984_2b51bcf4b0_58
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l1988_484bf9175f_94
                value_99 = _storage._read_tag_37f69ecb266d05(value_98, _roots.operands[-1])
                value_100 = value_99 == 4
                if value_100:
                    value_102 = local_t2p_l1988_484bf9175f_94
                    if value_102.tag != 4:
                        raise PortableFault(1, None)
                    value_103 = value_102._read(0)
                    value_101 = value_103
                else:
                    value_101 = ""
                value_104 = "bound " + value_101
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = local_t2p_l1985_5cf8a280ac_59
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_functionMetadata_60767____5856ab4fac(state, value_97, value_105, value_107)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_109 = local_t2p_l1984_2b51bcf4b0_58
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_110)
                _stmt_stack[-1].append(value_111)
                _roots.operands[0].append(value_111)
                return value_111
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_reflectConstruct_160255___d330111cb6 = False
def fn_t2p_rt_core_ts_reflectConstruct_160255___d330111cb6(state, local_t2p_l2006_4eeafad773_0, local_t2p_l2007_8fcd3faea7_1):
    "Generated function: fn_t2p_rt_core_ts_reflectConstruct_160255___d330111cb6"
    global _linked_fn_t2p_rt_core_ts_reflectConstruct_160255___d330111cb6, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_reflectConstruct_160255___d330111cb6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_reflectConstruct_160255___d330111cb6 = True
    with state._heap.frame(state, (local_t2p_l2006_4eeafad773_0, local_t2p_l2007_8fcd3faea7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2007_8fcd3faea7_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2008_5f870fe065_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2008_5f870fe065_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2008_5f870fe065_6
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_requireConstructBody_7464_771427c002(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l2008_5f870fe065_6
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_reflectConstructorCheck_1_c3b9a14dbc(state, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2007_8fcd3faea7_1.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                value_21 = value_20 < 3.0
                if value_21:
                    value_23 = local_t2p_l2008_5f870fe065_6
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _stmt_stack[-1].append(value_24)
                    value_22 = value_24
                else:
                    value_25 = local_t2p_l2007_8fcd3faea7_1.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(2.0)
                    _stmt_stack[-1].append(value_27)
                    value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_26, value_27)
                    _stmt_stack[-1].append(value_28)
                    value_22 = value_28
                local_t2p_l2009_f670b30780_28 = value_22
                _roots.scopes[-1].append(local_t2p_l2009_f670b30780_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l2007_8fcd3faea7_1.get()
                _stmt_stack[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = len(value_31.cells)
                value_33 = int(value_32) & ((1 << 64) - 1)
                value_34 = float(value_33)
                value_35 = value_34 >= 3.0
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l2009_f670b30780_28
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_reflectConstructorCheck_1_c3b9a14dbc(state, value_38)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l2007_8fcd3faea7_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(1.0)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("Reflect.construct")
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayLikeArguments_158293_59849c789a(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l2010_212b194a15_46 = value_46
                _roots.scopes[-1].append(local_t2p_l2010_212b194a15_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l2008_5f870fe065_6
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l2010_212b194a15_46
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l2009_f670b30780_28
                value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstructTarget_74957___ae2d735981(state, value_50, value_52, value_55)
                _stmt_stack[-1].append(value_56)
                _roots.operands[0].append(value_56)
                return value_56
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_proxyRevocable_176835____3fb92e7e63 = False
def fn_t2p_rt_core_ts_proxyRevocable_176835____3fb92e7e63(state, local_t2p_l2168_ed4a0afd03_0, local_t2p_l2169_c902aa9eac_1):
    "Generated function: fn_t2p_rt_core_ts_proxyRevocable_176835____3fb92e7e63"
    global _linked_fn_t2p_rt_core_ts_proxyRevocable_176835____3fb92e7e63, unit_4d89f1d7a209, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_proxyRevocable_176835____3fb92e7e63:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_proxyRevocable_176835____3fb92e7e63 = True
    with state._heap.frame(state, (local_t2p_l2168_ed4a0afd03_0, local_t2p_l2169_c902aa9eac_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2169_c902aa9eac_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_createProxy_176237____10f51ecc38(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l2170_7df8a7419c_5 = value_5
                _roots.scopes[-1].append(local_t2p_l2170_7df8a7419c_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_7 = local_t2p_l2170_7df8a7419c_5
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ProxyRevocation_176791____4e114f5444(value_8)
                        local_t2p_l2171_ce8cce2c40_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l2171_ce8cce2c40_9)
                    value_12 = value_11
                local_t2p_l2172_eb77ed1e84_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2172_eb77ed1e84_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2172_eb77ed1e84_12
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1, argument2):
                        return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_static_fn_177002____0c1815a0c0(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_static_fn_177002____0c1815a0c0, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_static_fn_177002____0c1815a0c0), (state, capture0,))
                value_21 = _roots.keep(value_18(value_17))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_14, value_15, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l2173_c718be7f16_23 = value_23
                _roots.scopes[-1].append(local_t2p_l2173_c718be7f16_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _stmt_stack[-1].append(value_25)
                local_t2p_l2174_e12d54565e_25 = value_25
                _roots.scopes[-1].append(local_t2p_l2174_e12d54565e_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l2174_e12d54565e_25
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("proxy")
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l2170_7df8a7419c_5
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_29, value_30, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l2174_e12d54565e_25
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("revoke")
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l2173_c718be7f16_23
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_37, value_38, value_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l2174_e12d54565e_25
                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                _roots.operands[0].append(value_44)
                return value_44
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

_linked_fn_t2p_rt_core_ts_t2p_top_184659____5192ce6bf8 = False
def fn_t2p_rt_core_ts_t2p_top_184659____5192ce6bf8(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184659____5192ce6bf8"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184659____5192ce6bf8, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184659____5192ce6bf8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_184659____5192ce6bf8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("apply")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("apply")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(2.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_functionApply_157443____879c1b11dc(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_functionApply_157443____879c1b11dc, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_functionApply_157443____879c1b11dc), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_185948____5c9170cb4f = False
def fn_t2p_rt_core_ts_t2p_top_185948____5c9170cb4f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185948____5c9170cb4f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185948____5c9170cb4f, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185948____5c9170cb4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_185948____5c9170cb4f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("includes")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayIncludes_147071____74a075809e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayIncludes_147071____74a075809e, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayIncludes_147071____74a075809e), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_187369____97b1120ea2 = False
def fn_t2p_rt_core_ts_t2p_top_187369____97b1120ea2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187369____97b1120ea2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187369____97b1120ea2, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187369____97b1120ea2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_187369____97b1120ea2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("replace")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringReplace_124873____e1a0c511fe(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringReplace_124873____e1a0c511fe, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringReplace_124873____e1a0c511fe), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_setEntries_190658____6bcb370912 = False
def fn_t2p_rt_core_ts_setEntries_190658____6bcb370912(state, local_t2p_l2217_917c6f84b1_0, local_t2p_l2218_286f39190c_1):
    "Generated function: fn_t2p_rt_core_ts_setEntries_190658____6bcb370912"
    global _linked_fn_t2p_rt_core_ts_setEntries_190658____6bcb370912, unit_4d89f1d7a209, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_setEntries_190658____6bcb370912:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_setEntries_190658____6bcb370912 = True
    with state._heap.frame(state, (local_t2p_l2217_917c6f84b1_0, local_t2p_l2218_286f39190c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2217_917c6f84b1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("entries")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_214439____ba4f95a41e(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2217_917c6f84b1_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("set-entries")
                _stmt_stack[-1].append(value_11)
                value_12 = state.global_t2p_rt_core_ts_setIteratorPrototype_1890_d18556eeac.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_builtinIterator_189284____16ba98bfc1(state, value_10, value_11, value_13)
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

_linked_fn_t2p_rt_core_ts_iterationFromMethod_19685_c5e4cdfaee = False
def fn_t2p_rt_core_ts_iterationFromMethod_19685_c5e4cdfaee(state, local_t2p_l2256_ff1c995bc5_0, local_t2p_l2257_6d9a03741a_1):
    "Generated function: fn_t2p_rt_core_ts_iterationFromMethod_19685_c5e4cdfaee"
    global _linked_fn_t2p_rt_core_ts_iterationFromMethod_19685_c5e4cdfaee, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_iterationFromMethod_19685_c5e4cdfaee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_iterationFromMethod_19685_c5e4cdfaee = True
    with state._heap.frame(state, (local_t2p_l2256_ff1c995bc5_0, local_t2p_l2257_6d9a03741a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2257_6d9a03741a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2256_ff1c995bc5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l2258_4d645b49bd_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l2258_4d645b49bd_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_5, value_8, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l2259_01420724b8_14 = value_14
                _roots.scopes[-1].append(local_t2p_l2259_01420724b8_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2259_01420724b8_14
                value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                value_18 = value_17 != 6
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("Result of the Symbol.iterator method is not an object")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_19)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l2259_01420724b8_14
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l2259_01420724b8_14
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("next")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_7819____e0222b185a(value_22, value_27, value_28, False))
                        local_t2p_l2260_0b6b92a911_29 = _roots.bind(_Cell(value_29))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l2260_0b6b92a911_29)
                    value_32 = value_31
                local_t2p_l2261_060daab1a6_32 = value_32
                _roots.scopes[-1].append(local_t2p_l2261_060daab1a6_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l2261_060daab1a6_32
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(26, [value_37])
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_35, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_41)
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

_linked_fn_t2p_rt_core_ts_weakSetHas_207336____e106711d37 = False
def fn_t2p_rt_core_ts_weakSetHas_207336____e106711d37(state, local_t2p_l2336_749f3353a0_0, local_t2p_l2337_9ad04fbb3f_1):
    "Generated function: fn_t2p_rt_core_ts_weakSetHas_207336____e106711d37"
    global _linked_fn_t2p_rt_core_ts_weakSetHas_207336____e106711d37, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_weakSetHas_207336____e106711d37:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_weakSetHas_207336____e106711d37 = True
    with state._heap.frame(state, (local_t2p_l2336_749f3353a0_0, local_t2p_l2337_9ad04fbb3f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2336_749f3353a0_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2337_9ad04fbb3f_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_weakPresence_206527____0d271d6647(state, value_5, value_7, value_8, value_9)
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

_linked_fn_t2p_rt_core_ts_weakSetConstruct_211568___9701dbed8d = False
def fn_t2p_rt_core_ts_weakSetConstruct_211568___9701dbed8d(state, local_t2p_l2379_235b47e7fe_0, local_t2p_l2380_79e4731f5d_1):
    "Generated function: fn_t2p_rt_core_ts_weakSetConstruct_211568___9701dbed8d"
    global _linked_fn_t2p_rt_core_ts_weakSetConstruct_211568___9701dbed8d, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_weakSetConstruct_211568___9701dbed8d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_weakSetConstruct_211568___9701dbed8d = True
    with state._heap.frame(state, (local_t2p_l2379_235b47e7fe_0, local_t2p_l2380_79e4731f5d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2379_235b47e7fe_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2380_79e4731f5d_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_weakInitialize_211112____cd98c416d3(state, value_5, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_weakSetCall_211807____3ac0bd88ac = False
def fn_t2p_rt_core_ts_weakSetCall_211807____3ac0bd88ac(state, local_t2p_l2383_20d39dd500_0, local_t2p_l2384_b454300488_1):
    "Generated function: fn_t2p_rt_core_ts_weakSetCall_211807____3ac0bd88ac"
    global _linked_fn_t2p_rt_core_ts_weakSetCall_211807____3ac0bd88ac, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_weakSetCall_211807____3ac0bd88ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_weakSetCall_211807____3ac0bd88ac = True
    with state._heap.frame(state, (local_t2p_l2383_20d39dd500_0, local_t2p_l2384_b454300488_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Constructor WeakSet requires 'new'")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_3)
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

_linked_fn_t2p_rt_core_ts_mapConstruct_215553____b498a003cf = False
def fn_t2p_rt_core_ts_mapConstruct_215553____b498a003cf(state, local_t2p_l2412_688feffcb4_0, local_t2p_l2413_9752f6d49a_1):
    "Generated function: fn_t2p_rt_core_ts_mapConstruct_215553____b498a003cf"
    global _linked_fn_t2p_rt_core_ts_mapConstruct_215553____b498a003cf, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapConstruct_215553____b498a003cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapConstruct_215553____b498a003cf = True
    with state._heap.frame(state, (local_t2p_l2412_688feffcb4_0, local_t2p_l2413_9752f6d49a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2412_688feffcb4_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    try:
                        value_6 = local_t2p_l2412_688feffcb4_0.get()
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[0].append(value_7)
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
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_newEntries_213671____3b9fe190a4(state)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2414_3b0b36a685_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2414_3b0b36a685_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = None
                try:
                    value_12 = local_t2p_l2412_688feffcb4_0.get()
                    if value_12.tag != 6:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_11 = value_14
                except PortableFault as value_15:
                    value_10 = value_15
                    value_11 = None
                value_16 = local_t2p_l2414_3b0b36a685_8
                value_17 = _Cell(value_16)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(17, [value_17])
                if value_10 is not None:
                    raise value_10
                value_11._cell(5).value = _storage._store_798546d244897c(value_11._cell(5).value, value_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l2412_688feffcb4_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2413_9752f6d49a_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_collectionInitialize_2100_933044938f(state, value_21, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_mapForEach_216934____91f042570c = False
def fn_t2p_rt_core_ts_mapForEach_216934____91f042570c(state, local_t2p_l2432_aefe558300_0, local_t2p_l2433_d9b92b555e_1):
    "Generated function: fn_t2p_rt_core_ts_mapForEach_216934____91f042570c"
    global _linked_fn_t2p_rt_core_ts_mapForEach_216934____91f042570c, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapForEach_216934____91f042570c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapForEach_216934____91f042570c = True
    with state._heap.frame(state, (local_t2p_l2432_aefe558300_0, local_t2p_l2433_d9b92b555e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2432_aefe558300_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("forEach")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_mapData_214148____46e846afd2(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2434_8b4f865e85_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2433_d9b92b555e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l2435_e2d637ac33_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2435_e2d637ac33_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2435_e2d637ac33_12
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireCallable_137332____fca75c8af7(state, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l2433_d9b92b555e_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l2436_95b0ca7cbf_21 = value_21
                _roots.scopes[-1].append(local_t2p_l2436_95b0ca7cbf_21)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l2437_5a2191b9b0_22 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_24 = local_t2p_l2437_5a2191b9b0_22
                            value_25 = local_t2p_l2434_8b4f865e85_7.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = len(value_28.cells)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            value_31 = float(value_30)
                            value_32 = value_24 < value_31
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_34 = local_t2p_l2434_8b4f865e85_7.get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                                _stmt_stack[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l2437_5a2191b9b0_22
                                value_39 = value_38
                                if math.isnan(value_39):
                                    value_39 = 0
                                elif math.isinf(value_39):
                                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                                else:
                                    value_39 = int(value_39)
                                value_40 = int(value_39) & ((1 << 64) - 1)
                                if value_40 < 0 or value_40 >= len(value_37.cells):
                                    raise PortableFault(1, None)
                                value_41 = value_37.cells[value_40].get()
                                if value_41:
                                    with _roots.heap.statement_context:
                                        value_42 = local_t2p_l2435_e2d637ac33_12
                                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l2436_95b0ca7cbf_21
                                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        def value_48():
                                            nonlocal local_t2p_l2437_5a2191b9b0_22
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_49 = local_t2p_l2434_8b4f865e85_7.get()
                                                    if value_49 is None:
                                                        raise PortableFault(1, None)
                                                    value_50 = value_49.get()
                                                    value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                                                    if value_51 is None:
                                                        raise PortableFault(1, None)
                                                    value_52 = value_51.get()
                                                    value_53 = local_t2p_l2437_5a2191b9b0_22
                                                    value_54 = value_53
                                                    if math.isnan(value_54):
                                                        value_54 = 0
                                                    elif math.isinf(value_54):
                                                        value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                                    else:
                                                        value_54 = int(value_54)
                                                    value_55 = int(value_54) & ((1 << 64) - 1)
                                                    if value_55 < 0 or value_55 >= len(value_52.cells):
                                                        raise PortableFault(1, None)
                                                    value_56 = value_52.cells[value_55].get()
                                                    value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                                                    value_58 = _Cell(value_57)
                                                    value_59 = local_t2p_l2434_8b4f865e85_7.get()
                                                    if value_59 is None:
                                                        raise PortableFault(1, None)
                                                    value_60 = value_59.get()
                                                    value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                                                    if value_61 is None:
                                                        raise PortableFault(1, None)
                                                    value_62 = value_61.get()
                                                    value_63 = local_t2p_l2437_5a2191b9b0_22
                                                    value_64 = value_63
                                                    if math.isnan(value_64):
                                                        value_64 = 0
                                                    elif math.isinf(value_64):
                                                        value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                                    else:
                                                        value_64 = int(value_64)
                                                    value_65 = int(value_64) & ((1 << 64) - 1)
                                                    if value_65 < 0 or value_65 >= len(value_62.cells):
                                                        raise PortableFault(1, None)
                                                    value_66 = value_62.cells[value_65].get()
                                                    value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                                    value_68 = _Cell(value_67)
                                                    value_69 = local_t2p_l2432_aefe558300_0.get()
                                                    value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                                                    value_71 = _Cell(value_70)
                                                    value_72 = _Vector([value_58, value_68, value_71], 3)
                                                    local_t2p_l2438_489e55d1fb_72 = _roots.bind(_Cell(value_72))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_74 = _roots.keep(local_t2p_l2438_489e55d1fb_72)
                                                value_75 = value_74
                                            return value_75
                                        value_76 = _roots.keep(value_48())
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_44, value_47, value_77)
                                        _stmt_stack[-1].append(value_78)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_79 = local_t2p_l2437_5a2191b9b0_22
                                value_80 = value_79 + 1.0
                                local_t2p_l2437_5a2191b9b0_22 = value_80
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_81)
                return value_81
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

_linked_fn_t2p_rt_core_ts_setClear_218402____8cbf15d0ef = False
def fn_t2p_rt_core_ts_setClear_218402____8cbf15d0ef(state, local_t2p_l2452_101c308f0b_0, local_t2p_l2453_b3eef3dbe4_1):
    "Generated function: fn_t2p_rt_core_ts_setClear_218402____8cbf15d0ef"
    global _linked_fn_t2p_rt_core_ts_setClear_218402____8cbf15d0ef, unit_4d89f1d7a209, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_setClear_218402____8cbf15d0ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_setClear_218402____8cbf15d0ef = True
    with state._heap.frame(state, (local_t2p_l2452_101c308f0b_0, local_t2p_l2453_b3eef3dbe4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2452_101c308f0b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("clear")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_214439____ba4f95a41e(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_entriesClear_215293____f28a15a592(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn_t2p_rt_core_ts_objectPrototypeGet_233532_9b32077807 = False
def fn_t2p_rt_core_ts_objectPrototypeGet_233532_9b32077807(state, local_t2p_l2595_59b0245e7d_0, local_t2p_l2596_227c040324_1):
    "Generated function: fn_t2p_rt_core_ts_objectPrototypeGet_233532_9b32077807"
    global _linked_fn_t2p_rt_core_ts_objectPrototypeGet_233532_9b32077807, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_objectPrototypeGet_233532_9b32077807:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_objectPrototypeGet_233532_9b32077807 = True
    with state._heap.frame(state, (local_t2p_l2595_59b0245e7d_0, local_t2p_l2596_227c040324_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l2595_59b0245e7d_0.get()
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        value_7 = _Cell(value_6)
                        value_8 = _Vector([value_7], 1)
                        local_t2p_l2597_9d3a32059e_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l2597_9d3a32059e_8)
                    value_11 = value_10
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_objectGetPrototypeOf_2342_7ca3224e9c(state, value_4, value_12)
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

_linked_fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef = False
def fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, local_t2p_l2760_3893f0115c_0, local_t2p_l2761_29827b4a27_1, local_t2p_l2762_59a0f9d829_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef"
    global _linked_fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef = True
    with state._heap.frame(state, (local_t2p_l2760_3893f0115c_0, local_t2p_l2761_29827b4a27_1, local_t2p_l2762_59a0f9d829_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2760_3893f0115c_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2761_29827b4a27_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2762_59a0f9d829_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_6, value_9, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_objectConstruct_259153____df5ee8c0ab(state, local_t2p_l2812_10c0989933_0, local_t2p_l2813_0e06b263a7_1):
    "Generated function: fn_t2p_rt_core_ts_objectConstruct_259153____df5ee8c0ab"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l2812_10c0989933_0.get()
            value_4 = _storage._copy_37f69ecb266d05(value_3, False)
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l2812_10c0989933_0, local_t2p_l2813_0e06b263a7_1, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6 = False
def fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6(state):
    "Generated function: fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6"
    global _linked_fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectGlobalCache_12280___8c30799677.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("Object")
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(1.0)
                            _stmt_stack[-1].append(value_5)
                            def value_6():
                                def invoke(argument0, argument1):
                                    return unit_eb829ee37b31.fn_t2p_rt_core_ts_objectCall_258730____8cf22a614d(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_objectCall_258730____8cf22a614d, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_objectCall_258730____8cf22a614d), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return fn_t2p_rt_core_ts_objectConstruct_259153____df5ee8c0ab(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(fn_t2p_rt_core_ts_objectConstruct_259153____df5ee8c0ab, invoke, clone, state._function_code(fn_t2p_rt_core_ts_objectConstruct_259153____df5ee8c0ab), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsNativeFunctionNew_66637_c06b413d87(state, value_4, value_5, value_8, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l2814_3423e72b97_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l2814_3423e72b97_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l2814_3423e72b97_12
                            value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                            value_16 = value_15 == 6
                            if value_16:
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l2814_3423e72b97_12
                                    if value_17.tag != 6:
                                        raise PortableFault(1, None)
                                    value_18 = value_17._read(0)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell("keys")
                                    _stmt_stack[-1].append(value_20)
                                    def value_21():
                                        def invoke(argument0, argument1):
                                            return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectKeys_247446____5352ef34f4(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_21()
                                        return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectKeys_247446____5352ef34f4, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectKeys_247446____5352ef34f4), (state, ))
                                    value_22 = _roots.keep(value_21())
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_19, value_20, value_23)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l2814_3423e72b97_12
                                    if value_25.tag != 6:
                                        raise PortableFault(1, None)
                                    value_26 = value_25._read(0)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("getOwnPropertyNames")
                                    _stmt_stack[-1].append(value_28)
                                    def value_29():
                                        def invoke(argument0, argument1):
                                            return unit_232313f05355.fn_t2p_rt_core_ts_objectOwnNames_102424____dd63de3f9c(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_29()
                                        return _Function(unit_232313f05355.fn_t2p_rt_core_ts_objectOwnNames_102424____dd63de3f9c, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_objectOwnNames_102424____dd63de3f9c), (state, ))
                                    value_30 = _roots.keep(value_29())
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_27, value_28, value_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l2814_3423e72b97_12
                                    if value_33.tag != 6:
                                        raise PortableFault(1, None)
                                    value_34 = value_33._read(0)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("getOwnPropertySymbols")
                                    _stmt_stack[-1].append(value_36)
                                    def value_37():
                                        def invoke(argument0, argument1):
                                            return unit_4d89f1d7a209.fn_t2p_rt_core_ts_objectOwnSymbols_102077___a24b1fdebb(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_37()
                                        return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_objectOwnSymbols_102077___a24b1fdebb, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_objectOwnSymbols_102077___a24b1fdebb), (state, ))
                                    value_38 = _roots.keep(value_37())
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_35, value_36, value_39)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l2814_3423e72b97_12
                                    if value_41.tag != 6:
                                        raise PortableFault(1, None)
                                    value_42 = value_41._read(0)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell("values")
                                    _stmt_stack[-1].append(value_44)
                                    def value_45():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectValues_252598____9b1993d991(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_45()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectValues_252598____9b1993d991, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectValues_252598____9b1993d991), (state, ))
                                    value_46 = _roots.keep(value_45())
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_43, value_44, value_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l2814_3423e72b97_12
                                    if value_49.tag != 6:
                                        raise PortableFault(1, None)
                                    value_50 = value_49._read(0)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell("entries")
                                    _stmt_stack[-1].append(value_52)
                                    def value_53():
                                        def invoke(argument0, argument1):
                                            return unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectEntries_252929____d8b1b36f1a(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_53()
                                        return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectEntries_252929____d8b1b36f1a, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectEntries_252929____d8b1b36f1a), (state, ))
                                    value_54 = _roots.keep(value_53())
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_51, value_52, value_55)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_57 = local_t2p_l2814_3423e72b97_12
                                    if value_57.tag != 6:
                                        raise PortableFault(1, None)
                                    value_58 = value_57._read(0)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell("assign")
                                    _stmt_stack[-1].append(value_60)
                                    def value_61():
                                        def invoke(argument0, argument1):
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectAssign_253583____9ded75e3cb(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_61()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectAssign_253583____9ded75e3cb, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectAssign_253583____9ded75e3cb), (state, ))
                                    value_62 = _roots.keep(value_61())
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_59, value_60, value_63)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l2814_3423e72b97_12
                                    if value_65.tag != 6:
                                        raise PortableFault(1, None)
                                    value_66 = value_65._read(0)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell("is")
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell("is")
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_70)
                                    def value_71():
                                        def invoke(argument0, argument1):
                                            return unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_static_fn_260198____c61ad6d3a0(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_71()
                                        return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_static_fn_260198____c61ad6d3a0, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_static_fn_260198____c61ad6d3a0), (state, ))
                                    value_72 = _roots.keep(value_71())
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_69, value_70, value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(False)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(True)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(True)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_67, value_68, value_75, value_76, value_77, value_78)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l2814_3423e72b97_12
                                    if value_80.tag != 6:
                                        raise PortableFault(1, None)
                                    value_81 = value_80._read(0)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell("hasOwn")
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell("hasOwn")
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_85)
                                    def value_86():
                                        def invoke(argument0, argument1):
                                            return unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectHasOwn_233170____584f9ccc8c(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_86()
                                        return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectHasOwn_233170____584f9ccc8c, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectHasOwn_233170____584f9ccc8c), (state, ))
                                    value_87 = _roots.keep(value_86())
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_84, value_85, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(False)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(True)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(True)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_82, value_83, value_90, value_91, value_92, value_93)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l2814_3423e72b97_12
                                    if value_95.tag != 6:
                                        raise PortableFault(1, None)
                                    value_96 = value_95._read(0)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell("fromEntries")
                                    _stmt_stack[-1].append(value_98)
                                    def value_99():
                                        def invoke(argument0, argument1):
                                            return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectFromEntries_253845__7efdaea5b9(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_99()
                                        return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectFromEntries_253845__7efdaea5b9, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectFromEntries_253845__7efdaea5b9), (state, ))
                                    value_100 = _roots.keep(value_99())
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_97, value_98, value_101)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_103 = local_t2p_l2814_3423e72b97_12
                                    if value_103.tag != 6:
                                        raise PortableFault(1, None)
                                    value_104 = value_103._read(0)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell("getPrototypeOf")
                                    _stmt_stack[-1].append(value_106)
                                    def value_107():
                                        def invoke(argument0, argument1):
                                            return unit_978244ecfe9e.fn_t2p_rt_core_ts_objectGetPrototypeOf_2342_7ca3224e9c(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_107()
                                        return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_objectGetPrototypeOf_2342_7ca3224e9c, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_objectGetPrototypeOf_2342_7ca3224e9c), (state, ))
                                    value_108 = _roots.keep(value_107())
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_105, value_106, value_109)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l2814_3423e72b97_12
                                    if value_111.tag != 6:
                                        raise PortableFault(1, None)
                                    value_112 = value_111._read(0)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell("setPrototypeOf")
                                    _stmt_stack[-1].append(value_114)
                                    def value_115():
                                        def invoke(argument0, argument1):
                                            return unit_de618a50001c.fn_t2p_rt_core_ts_objectSetPrototypeOf_2346_ef5b745e0b(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_115()
                                        return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_objectSetPrototypeOf_2346_ef5b745e0b, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_objectSetPrototypeOf_2346_ef5b745e0b), (state, ))
                                    value_116 = _roots.keep(value_115())
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_113, value_114, value_117)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_119 = local_t2p_l2814_3423e72b97_12
                                    if value_119.tag != 6:
                                        raise PortableFault(1, None)
                                    value_120 = value_119._read(0)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell("getOwnPropertyDescriptor")
                                    _stmt_stack[-1].append(value_122)
                                    def value_123():
                                        def invoke(argument0, argument1):
                                            return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_123()
                                        return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70), (state, ))
                                    value_124 = _roots.keep(value_123())
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_121, value_122, value_125)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_127 = local_t2p_l2814_3423e72b97_12
                                    if value_127.tag != 6:
                                        raise PortableFault(1, None)
                                    value_128 = value_127._read(0)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell("defineProperty")
                                    _stmt_stack[-1].append(value_130)
                                    def value_131():
                                        def invoke(argument0, argument1):
                                            return unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_2406_3773c732b0(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_131()
                                        return _Function(unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_2406_3773c732b0, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_2406_3773c732b0), (state, ))
                                    value_132 = _roots.keep(value_131())
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_129, value_130, value_133)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_135 = local_t2p_l2814_3423e72b97_12
                                    if value_135.tag != 6:
                                        raise PortableFault(1, None)
                                    value_136 = value_135._read(0)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell("create")
                                    _stmt_stack[-1].append(value_138)
                                    def value_139():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectCreate_237509____166fcb5f18(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_139()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectCreate_237509____166fcb5f18, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectCreate_237509____166fcb5f18), (state, ))
                                    value_140 = _roots.keep(value_139())
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_137, value_138, value_141)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_143 = local_t2p_l2814_3423e72b97_12
                                    if value_143.tag != 6:
                                        raise PortableFault(1, None)
                                    value_144 = value_143._read(0)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _Cell("isExtensible")
                                    _stmt_stack[-1].append(value_146)
                                    def value_147():
                                        def invoke(argument0, argument1):
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectIsExtensible_247940_c4c64cec05(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_147()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectIsExtensible_247940_c4c64cec05, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectIsExtensible_247940_c4c64cec05), (state, ))
                                    value_148 = _roots.keep(value_147())
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_145, value_146, value_149)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_151 = local_t2p_l2814_3423e72b97_12
                                    if value_151.tag != 6:
                                        raise PortableFault(1, None)
                                    value_152 = value_151._read(0)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = _Cell("isFrozen")
                                    _stmt_stack[-1].append(value_154)
                                    def value_155():
                                        def invoke(argument0, argument1):
                                            return unit_8bbb157562b1.fn_t2p_rt_core_ts_objectIsFrozen_251533____d276ad9ba4(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_155()
                                        return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_objectIsFrozen_251533____d276ad9ba4, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_objectIsFrozen_251533____d276ad9ba4), (state, ))
                                    value_156 = _roots.keep(value_155())
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_153, value_154, value_157)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_159 = local_t2p_l2814_3423e72b97_12
                                    if value_159.tag != 6:
                                        raise PortableFault(1, None)
                                    value_160 = value_159._read(0)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell("isSealed")
                                    _stmt_stack[-1].append(value_162)
                                    def value_163():
                                        def invoke(argument0, argument1):
                                            return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectIsSealed_251662____484a3e248b(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_163()
                                        return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectIsSealed_251662____484a3e248b, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectIsSealed_251662____484a3e248b), (state, ))
                                    value_164 = _roots.keep(value_163())
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_161, value_162, value_165)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_167 = local_t2p_l2814_3423e72b97_12
                                    if value_167.tag != 6:
                                        raise PortableFault(1, None)
                                    value_168 = value_167._read(0)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell("freeze")
                                    _stmt_stack[-1].append(value_170)
                                    def value_171():
                                        def invoke(argument0, argument1):
                                            return unit_4d89f1d7a209.fn_t2p_rt_core_ts_objectFreeze_251896____b6a8a8fc8c(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_171()
                                        return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_objectFreeze_251896____b6a8a8fc8c, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_objectFreeze_251896____b6a8a8fc8c), (state, ))
                                    value_172 = _roots.keep(value_171())
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_169, value_170, value_173)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_175 = local_t2p_l2814_3423e72b97_12
                                    if value_175.tag != 6:
                                        raise PortableFault(1, None)
                                    value_176 = value_175._read(0)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _Cell("seal")
                                    _stmt_stack[-1].append(value_178)
                                    def value_179():
                                        def invoke(argument0, argument1):
                                            return unit_de618a50001c.fn_t2p_rt_core_ts_objectSeal_252004____b8320cb338(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_179()
                                        return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_objectSeal_252004____b8320cb338, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_objectSeal_252004____b8320cb338), (state, ))
                                    value_180 = _roots.keep(value_179())
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_177, value_178, value_181)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_183 = local_t2p_l2814_3423e72b97_12
                                    if value_183.tag != 6:
                                        raise PortableFault(1, None)
                                    value_184 = value_183._read(0)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = _Cell(value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = _Cell("preventExtensions")
                                    _stmt_stack[-1].append(value_186)
                                    def value_187():
                                        def invoke(argument0, argument1):
                                            return unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectPreventExtensions_2_1088b20e3a(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_187()
                                        return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectPreventExtensions_2_1088b20e3a, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectPreventExtensions_2_1088b20e3a), (state, ))
                                    value_188 = _roots.keep(value_187())
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_185, value_186, value_189)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_191 = local_t2p_l2814_3423e72b97_12
                                    if value_191.tag != 6:
                                        raise PortableFault(1, None)
                                    value_192 = value_191._read(0)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = _Cell(value_192)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = value_195
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_196,))
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell(value_197)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell(False)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell(False)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell(False)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_193, value_194, value_198, value_199, value_200, value_201)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_203 = local_t2p_l2814_3423e72b97_12
                            value_204 = _storage._read_tag_37f69ecb266d05(value_203, _roots.operands[-1])
                            value_205 = value_204 == 6
                            if value_205:
                                _stmt_stack.append([])
                                try:
                                    value_206 = local_t2p_l2814_3423e72b97_12
                                    if value_206.tag != 6:
                                        raise PortableFault(1, None)
                                    value_207 = value_206._read(0)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = _Cell(value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = _Cell("Object")
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_208, value_209)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_211 = local_t2p_l2814_3423e72b97_12
                            value_212 = _storage._copy_37f69ecb266d05(value_211, False)
                            state.global_t2p_rt_core_ts_objectGlobalCache_12280___8c30799677.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_objectGlobalCache_12280___8c30799677.value, value_212)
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
                value_213 = state.global_t2p_rt_core_ts_objectGlobalCache_12280___8c30799677.get()
                value_214 = _storage._copy_37f69ecb266d05(value_213, False)
                _roots.operands[0].append(value_214)
                return value_214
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

_linked_fn_t2p_rt_core_ts_numberIsSafeInteger_27746_5b05125a99 = False
def fn_t2p_rt_core_ts_numberIsSafeInteger_27746_5b05125a99(state, local_t2p_l2974_b2c5e57c59_0, local_t2p_l2975_9375acc5e4_1):
    "Generated function: fn_t2p_rt_core_ts_numberIsSafeInteger_27746_5b05125a99"
    global _linked_fn_t2p_rt_core_ts_numberIsSafeInteger_27746_5b05125a99, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberIsSafeInteger_27746_5b05125a99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberIsSafeInteger_27746_5b05125a99 = True
    with state._heap.frame(state, (local_t2p_l2974_b2c5e57c59_0, local_t2p_l2975_9375acc5e4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2975_9375acc5e4_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2976_bea3835ac1_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2976_bea3835ac1_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2976_bea3835ac1_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 3
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l2976_bea3835ac1_6
                    if value_12.tag != 3:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_232313f05355.fn_t2p_rt_core_ts_isFiniteNumber_271502____db499e2b9d(state, value_14)
                    value_11 = value_15
                value_16 = value_11
                if value_11:
                    value_17 = local_t2p_l2976_bea3835ac1_6
                    if value_17.tag != 3:
                        raise PortableFault(1, None)
                    value_18 = value_17._read(0)
                    if 1.0 == 0.0:
                        value_19 = float('nan')
                    else:
                        try:
                            value_19 = math.fmod(value_18, 1.0)
                        except ValueError:
                            value_19 = float('nan')
                    value_20 = value_19 == 0.0
                    value_16 = value_20
                value_21 = value_16
                if value_16:
                    value_22 = local_t2p_l2976_bea3835ac1_6
                    if value_22.tag != 3:
                        raise PortableFault(1, None)
                    value_23 = value_22._read(0)
                    value_24 = value_23 <= 9007199254740991.0
                    value_21 = value_24
                value_25 = value_21
                if value_21:
                    value_26 = local_t2p_l2976_bea3835ac1_6
                    if value_26.tag != 3:
                        raise PortableFault(1, None)
                    value_27 = value_26._read(0)
                    value_28 = -(9007199254740991.0)
                    value_29 = value_27 >= value_28
                    value_25 = value_29
                value_30 = value_25
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_30,))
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

_linked_fn_t2p_rt_core_ts_parseIntCall_278318____0902336484 = False
def fn_t2p_rt_core_ts_parseIntCall_278318____0902336484(state, local_t2p_l2985_684f23c99a_0, local_t2p_l2986_928f54bfa2_1):
    "Generated function: fn_t2p_rt_core_ts_parseIntCall_278318____0902336484"
    global _linked_fn_t2p_rt_core_ts_parseIntCall_278318____0902336484, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_parseIntCall_278318____0902336484:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_parseIntCall_278318____0902336484 = True
    with state._heap.frame(state, (local_t2p_l2985_684f23c99a_0, local_t2p_l2986_928f54bfa2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2986_928f54bfa2_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2986_928f54bfa2_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsParseInt_270321____5351159b7c(state, value_9, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_16,))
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

_linked_fn_t2p_rt_core_ts_jsDeletePropertyMode_2819_9f08f2e617 = False
def fn_t2p_rt_core_ts_jsDeletePropertyMode_2819_9f08f2e617(state, local_t2p_l3004_fceeff3972_0, local_t2p_l3005_9c00d9758b_1, local_t2p_l3006_1fb9c51a75_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDeletePropertyMode_2819_9f08f2e617"
    global _linked_fn_t2p_rt_core_ts_jsDeletePropertyMode_2819_9f08f2e617, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsDeletePropertyMode_2819_9f08f2e617:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsDeletePropertyMode_2819_9f08f2e617 = True
    with state._heap.frame(state, (local_t2p_l3004_fceeff3972_0, local_t2p_l3005_9c00d9758b_1, local_t2p_l3006_1fb9c51a75_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3004_fceeff3972_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 6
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
                value_7 = local_t2p_l3004_fceeff3972_0.get()
                if value_7.tag != 6:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                local_t2p_l3007_ea8d16d77c_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3007_ea8d16d77c_8)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = local_t2p_l3007_ea8d16d77c_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                value_13 = _storage._copy_798546d244897c(value_12, False)
                local_t2p_l3008_50fe057c14_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3008_50fe057c14_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3008_50fe057c14_13
                value_17 = _storage._read_tag_798546d244897c(value_15, _stmt_stack[-1])
                value_18 = value_17 == 1
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l3004_fceeff3972_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("deleteProperty")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l3005_9c00d9758b_1.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l3006_1fb9c51a75_2.get()
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = fn_t2p_rt_core_ts_jsDeletePropertyMode_2819_9f08f2e617(state, value_24, value_27, value_29)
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
                value_31 = local_t2p_l3008_50fe057c14_13
                value_33 = _storage._read_tag_798546d244897c(value_31, _stmt_stack[-1])
                value_34 = value_33 == 16
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l3008_50fe057c14_13
                        if value_35.tag != 16:
                            raise PortableFault(1, None)
                        value_36 = value_35.cells[2].get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l3005_9c00d9758b_1.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                        _stmt_stack[-1].append(value_38)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_39 = value_36.invoke(value_38)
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
                value_40 = local_t2p_l3008_50fe057c14_13
                value_42 = _storage._read_tag_798546d244897c(value_40, _stmt_stack[-1])
                value_43 = value_42 == 30
                value_44 = value_43
                if value_43:
                    value_45 = local_t2p_l3005_9c00d9758b_1.get()
                    _stmt_stack[-1].append(value_45)
                    value_46 = _storage._read_tag_37f69ecb266d05(value_45, _roots.operands[-1])
                    value_47 = value_46 == 4
                    value_44 = value_47
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l3008_50fe057c14_13
                        if value_48.tag != 30:
                            raise PortableFault(1, None)
                        value_49 = value_48.cells[0].get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l3005_9c00d9758b_1.get()
                        _stmt_stack[-1].append(value_51)
                        if value_51.tag != 4:
                            raise PortableFault(1, None)
                        value_52 = value_51._read(0)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceIndex_16678____db11a43ba0(state, value_50, value_53)
                        value_55 = value_54 < 0.0
                        if value_55:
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
                        value_56 = local_t2p_l3006_1fb9c51a75_2.get()
                        value_57 = not (value_56)
                        if value_57:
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
                        value_58 = local_t2p_l3005_9c00d9758b_1.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_60)
                        value_62 = "Cannot delete property '" + value_61
                        value_63 = value_62 + "' of [object Module]"
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_64)
                        _stmt_stack[-1].append(value_65)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l3008_50fe057c14_13
                value_68 = _storage._read_tag_798546d244897c(value_66, _stmt_stack[-1])
                value_69 = value_68 == 3
                value_70 = value_69
                if value_69:
                    value_71 = local_t2p_l3005_9c00d9758b_1.get()
                    _stmt_stack[-1].append(value_71)
                    value_72 = _storage._read_tag_37f69ecb266d05(value_71, _roots.operands[-1])
                    value_73 = value_72 == 4
                    value_70 = value_73
                if value_70:
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l3005_9c00d9758b_1.get()
                        _stmt_stack[-1].append(value_74)
                        if value_74.tag != 4:
                            raise PortableFault(1, None)
                        value_75 = value_74._read(0)
                        value_76 = value_75 == "length"
                        if value_76:
                            _stmt_stack.append([])
                            try:
                                value_77 = local_t2p_l3006_1fb9c51a75_2.get()
                                if value_77:
                                    _stmt_stack.append([])
                                    try:
                                        value_78 = _Cell("Cannot delete property 'length' of [object Array]")
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_78)
                                        _stmt_stack[-1].append(value_79)
                                    except (_Return, _Thrown) as _stmt_error:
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
                        value_80 = local_t2p_l3005_9c00d9758b_1.get()
                        _stmt_stack[-1].append(value_80)
                        if value_80.tag != 4:
                            raise PortableFault(1, None)
                        value_81 = value_80._read(0)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_82)
                        local_t2p_l3009_cb549b8a5f_83 = value_83
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_85 = local_t2p_l3009_cb549b8a5f_83
                        value_86 = value_85 >= 0.0
                        value_87 = value_86
                        if value_86:
                            value_88 = local_t2p_l3009_cb549b8a5f_83
                            value_89 = local_t2p_l3008_50fe057c14_13
                            if value_89.tag != 3:
                                raise PortableFault(1, None)
                            value_90 = value_89.cells[0].get()
                            _stmt_stack[-1].append(value_90)
                            if value_90 is None:
                                raise PortableFault(1, None)
                            value_91 = value_90.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = len(value_91.cells)
                            value_93 = int(value_92) & ((1 << 64) - 1)
                            value_94 = float(value_93)
                            value_95 = value_88 < value_94
                            value_87 = value_95
                        value_96 = value_87
                        if value_87:
                            value_97 = local_t2p_l3008_50fe057c14_13
                            if value_97.tag != 3:
                                raise PortableFault(1, None)
                            value_98 = value_97.cells[1].get()
                            _stmt_stack[-1].append(value_98)
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l3009_cb549b8a5f_83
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
                            value_96 = value_103
                        if value_96:
                            with _roots.heap.statement_context:
                                value_104 = local_t2p_l3008_50fe057c14_13
                                if value_104.tag != 3:
                                    raise PortableFault(1, None)
                                value_105 = value_104.cells[2].get()
                                _stmt_stack[-1].append(value_105)
                                if value_105 is None:
                                    raise PortableFault(1, None)
                                value_106 = value_105.get()
                                _stmt_stack[-1].append(value_106)
                                value_107 = (value_106._fields[3].get() if value_106._addressed & (1 << 3) else value_106._fields[3])
                                if value_107:
                                    with _roots.heap.statement_context:
                                        value_108 = local_t2p_l3006_1fb9c51a75_2.get()
                                        if value_108:
                                            def value_109():
                                                nonlocal local_t2p_l3009_cb549b8a5f_83
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_110 = local_t2p_l3009_cb549b8a5f_83
                                                            local_t2p_l3010_fc6055190d_110 = value_110
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_112 = local_t2p_l3010_fc6055190d_110
                                                        value_113 = value_112 == 0.0
                                                        if value_113:
                                                            value_114 = "0"
                                                        else:
                                                            value_115 = local_t2p_l3010_fc6055190d_110
                                                            value_116 = _roots.keep(_t2p_float_text(value_115, 64, "Decimal"))
                                                            value_114 = value_116
                                                        value_117 = _roots.keep(value_114)
                                                    value_118 = "Cannot delete property '" + value_117
                                                    value_119 = value_118 + "' of [object Array]"
                                                    value_120 = _Cell(value_119)
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_120)
                                                    _stmt_stack[-1].append(value_121)
                                            value_109()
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
                                value_122 = None
                                try:
                                    value_124 = local_t2p_l3008_50fe057c14_13
                                    if value_124.tag != 3:
                                        raise PortableFault(1, None)
                                    value_125 = value_124.cells[1].get()
                                    if value_125 is None:
                                        raise PortableFault(1, None)
                                    value_126 = value_125.get()
                                    value_123 = value_126
                                except PortableFault as value_127:
                                    value_122 = value_127
                                    value_123 = None
                                value_128 = local_t2p_l3009_cb549b8a5f_83
                                value_129 = value_128
                                if math.isnan(value_129):
                                    value_129 = 0
                                elif math.isinf(value_129):
                                    value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                                else:
                                    value_129 = int(value_129)
                                value_130 = int(value_129) & ((1 << 64) - 1)
                                if value_122 is not None:
                                    raise value_122
                                if value_130 < 0 or value_130 >= len(value_123.cells):
                                    raise PortableFault(1, None)
                                value_123.cells[value_130].value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_131 = None
                                try:
                                    value_133 = local_t2p_l3008_50fe057c14_13
                                    if value_133.tag != 3:
                                        raise PortableFault(1, None)
                                    value_134 = value_133.cells[0].get()
                                    _stmt_stack[-1].append(value_134)
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.get()
                                    _stmt_stack[-1].append(value_135)
                                    value_132 = value_135
                                except PortableFault as value_136:
                                    value_131 = value_136
                                    value_132 = None
                                value_137 = local_t2p_l3009_cb549b8a5f_83
                                value_138 = value_137
                                if math.isnan(value_138):
                                    value_138 = 0
                                elif math.isinf(value_138):
                                    value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                                else:
                                    value_138 = int(value_138)
                                value_139 = int(value_138) & ((1 << 64) - 1)
                                value_140 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _stmt_stack[-1].append(value_140)
                                if value_131 is not None:
                                    raise value_131
                                if value_139 < 0 or value_139 >= len(value_132.cells):
                                    raise PortableFault(1, None)
                                value_132.cells[value_139].value = _storage._store_37f69ecb266d05(value_132.cells[value_139].value, value_140)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_141 = None
                                try:
                                    value_143 = local_t2p_l3008_50fe057c14_13
                                    if value_143.tag != 3:
                                        raise PortableFault(1, None)
                                    value_144 = value_143.cells[2].get()
                                    if value_144 is None:
                                        raise PortableFault(1, None)
                                    value_145 = value_144.get()
                                    value_142 = value_145
                                except PortableFault as value_146:
                                    value_141 = value_146
                                    value_142 = None
                                if value_141 is not None:
                                    raise value_141
                                value_142._cell(1).value = False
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
                value_147 = local_t2p_l3007_ea8d16d77c_8
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = local_t2p_l3005_9c00d9758b_1.get()
                _stmt_stack[-1].append(value_149)
                value_150 = _storage._copy_37f69ecb266d05(value_149, False)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_73e301235121.fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5(state, value_148, value_151)
                local_t2p_l3011_99f9ac30b2_152 = value_152
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_154 = local_t2p_l3011_99f9ac30b2_152
                value_155 = value_154 < 0.0
                if value_155:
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
                value_156 = local_t2p_l3007_ea8d16d77c_8
                if value_156 is None:
                    raise PortableFault(1, None)
                value_157 = value_156.get()
                _stmt_stack[-1].append(value_157)
                value_158 = (value_157._fields[3].get() if value_157._addressed & (1 << 3) else value_157._fields[3])
                _stmt_stack[-1].append(value_158)
                if value_158 is None:
                    raise PortableFault(1, None)
                value_159 = value_158.get()
                _stmt_stack[-1].append(value_159)
                value_160 = local_t2p_l3011_99f9ac30b2_152
                value_161 = value_160
                if math.isnan(value_161):
                    value_161 = 0
                elif math.isinf(value_161):
                    value_161 = ((1 << 64) - 1) if value_161 > 0 else 0
                else:
                    value_161 = int(value_161)
                value_162 = int(value_161) & ((1 << 64) - 1)
                if value_162 < 0 or value_162 >= len(value_159.cells):
                    raise PortableFault(1, None)
                value_163 = value_159.cells[value_162].get()
                _stmt_stack[-1].append(value_163)
                if value_163 is None:
                    raise PortableFault(1, None)
                value_164 = value_163.get()
                _stmt_stack[-1].append(value_164)
                value_165 = (value_164._fields[7].get() if value_164._addressed & (1 << 7) else value_164._fields[7])
                value_166 = not (value_165)
                if value_166:
                    _stmt_stack.append([])
                    try:
                        value_167 = local_t2p_l3006_1fb9c51a75_2.get()
                        value_168 = not (value_167)
                        if value_168:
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
                        value_169 = local_t2p_l3005_9c00d9758b_1.get()
                        _stmt_stack[-1].append(value_169)
                        value_170 = _storage._copy_37f69ecb266d05(value_169, False)
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_171)
                        value_173 = "Cannot delete property '" + value_172
                        value_174 = value_173 + "' of "
                        value_175 = local_t2p_l3004_fceeff3972_0.get()
                        _stmt_stack[-1].append(value_175)
                        value_176 = _storage._copy_37f69ecb266d05(value_175, False)
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_73e301235121.fn_t2p_rt_core_ts_propertyReceiverLabel_355_6c9a1b8d30(state, value_177)
                        value_179 = value_174 + value_178
                        value_180 = value_179 + ""
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_181)
                        _stmt_stack[-1].append(value_182)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_183 = _Vector([], 0)
                        local_t2p_l3012_3c7a8a014d_183 = _roots.bind(_Cell(value_183))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_185 = _roots.keep(local_t2p_l3012_3c7a8a014d_183)
                    value_186 = value_185
                local_t2p_l3013_f9a436be0f_186 = value_186
                _roots.scopes[-1].append(local_t2p_l3013_f9a436be0f_186)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l3014_68ab9c2383_187 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_189 = local_t2p_l3014_68ab9c2383_187
                            value_190 = local_t2p_l3007_ea8d16d77c_8
                            if value_190 is None:
                                raise PortableFault(1, None)
                            value_191 = value_190.get()
                            value_192 = (value_191._fields[3].get() if value_191._addressed & (1 << 3) else value_191._fields[3])
                            if value_192 is None:
                                raise PortableFault(1, None)
                            value_193 = value_192.get()
                            value_194 = len(value_193.cells)
                            value_195 = int(value_194) & ((1 << 64) - 1)
                            value_196 = float(value_195)
                            value_197 = value_189 < value_196
                            value_198 = value_197
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_198:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_199 = local_t2p_l3014_68ab9c2383_187
                                value_200 = local_t2p_l3011_99f9ac30b2_152
                                value_201 = value_199 != value_200
                                if value_201:
                                    with _roots.heap.statement_context:
                                        value_202 = local_t2p_l3013_f9a436be0f_186
                                        if value_202 is None:
                                            raise PortableFault(1, None)
                                        value_203 = value_202.get()
                                        _stmt_stack[-1].append(value_203)
                                        value_204 = local_t2p_l3007_ea8d16d77c_8
                                        if value_204 is None:
                                            raise PortableFault(1, None)
                                        value_205 = value_204.get()
                                        _stmt_stack[-1].append(value_205)
                                        value_206 = (value_205._fields[3].get() if value_205._addressed & (1 << 3) else value_205._fields[3])
                                        _stmt_stack[-1].append(value_206)
                                        if value_206 is None:
                                            raise PortableFault(1, None)
                                        value_207 = value_206.get()
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = local_t2p_l3014_68ab9c2383_187
                                        value_209 = value_208
                                        if math.isnan(value_209):
                                            value_209 = 0
                                        elif math.isinf(value_209):
                                            value_209 = ((1 << 64) - 1) if value_209 > 0 else 0
                                        else:
                                            value_209 = int(value_209)
                                        value_210 = int(value_209) & ((1 << 64) - 1)
                                        if value_210 < 0 or value_210 >= len(value_207.cells):
                                            raise PortableFault(1, None)
                                        value_211 = value_207.cells[value_210].get()
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = value_203.capacity
                                        try:
                                            value_203.cells.append(_Cell(value_211))
                                            value_213 = len(value_203.cells)
                                            value_203.capacity = value_212 if value_213 <= value_212 else max(value_213, max(1, value_212 * 2))
                                            if value_203.capacity != value_212:
                                                value_203.owner = object()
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
                                value_214 = local_t2p_l3014_68ab9c2383_187
                                value_215 = value_214 + 1.0
                                local_t2p_l3014_68ab9c2383_187 = value_215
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
                value_216 = local_t2p_l3007_ea8d16d77c_8
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = local_t2p_l3013_f9a436be0f_186
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb(state, value_217, value_219)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_221 = local_t2p_l3005_9c00d9758b_1.get()
                _stmt_stack[-1].append(value_221)
                value_222 = _storage._read_tag_37f69ecb266d05(value_221, _roots.operands[-1])
                value_223 = value_222 == 4
                if value_223:
                    _stmt_stack.append([])
                    try:
                        value_224 = local_t2p_l3007_ea8d16d77c_8
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        value_226 = local_t2p_l3005_9c00d9758b_1.get()
                        _stmt_stack[-1].append(value_226)
                        if value_226.tag != 4:
                            raise PortableFault(1, None)
                        value_227 = value_226._read(0)
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_disconnectArgumentAlias_2_378a27326c(state, value_225, value_228)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsIn_283878____4634924c8b = False
def fn_t2p_rt_core_ts_jsIn_283878____4634924c8b(state, local_t2p_l3015_81ef16eec8_0, local_t2p_l3016_aaf11c3d60_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIn_283878____4634924c8b"
    global _linked_fn_t2p_rt_core_ts_jsIn_283878____4634924c8b, unit_232313f05355, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsIn_283878____4634924c8b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsIn_283878____4634924c8b = True
    with state._heap.frame(state, (local_t2p_l3015_81ef16eec8_0, local_t2p_l3016_aaf11c3d60_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3015_81ef16eec8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l3016_aaf11c3d60_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                        value_8 = value_7 == 6
                        if value_8:
                            value_9 = "#<Object>"
                        else:
                            value_10 = local_t2p_l3016_aaf11c3d60_1.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_12)
                            value_9 = value_13
                        value_14 = "Cannot use 'in' operator to search for '" + value_9
                        value_15 = value_14 + "' in "
                        value_16 = local_t2p_l3015_81ef16eec8_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_18)
                        value_20 = value_15 + value_19
                        value_21 = value_20 + ""
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_22)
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
                value_24 = local_t2p_l3015_81ef16eec8_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3016_aaf11c3d60_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47(state, value_26, value_31)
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

_linked_fn_t2p_rt_core_ts_isFiniteCache_12760___ini_347bd87747 = False
def fn_t2p_rt_core_ts_isFiniteCache_12760___ini_347bd87747(state):
    "Generated function: fn_t2p_rt_core_ts_isFiniteCache_12760___ini_347bd87747"
    global _linked_fn_t2p_rt_core_ts_isFiniteCache_12760___ini_347bd87747, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_isFiniteCache_12760___ini_347bd87747:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_isFiniteCache_12760___ini_347bd87747 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_enumerationNumberPrototyp_e23678d246 = False
def fn_t2p_rt_core_ts_enumerationNumberPrototyp_e23678d246(state):
    "Generated function: fn_t2p_rt_core_ts_enumerationNumberPrototyp_e23678d246"
    global _linked_fn_t2p_rt_core_ts_enumerationNumberPrototyp_e23678d246, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_enumerationNumberPrototyp_e23678d246:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_enumerationNumberPrototyp_e23678d246 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_4, value_6)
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

def fn_t2p_rt_core_ts_nativeAllocators_66913____7fc83e2486(state):
    "Generated function: fn_t2p_rt_core_ts_nativeAllocators_66913____7fc83e2486"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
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

def fn_t2p_rt_core_ts_symbolRegistry_88451___in_e8e53b31e7(state):
    "Generated function: fn_t2p_rt_core_ts_symbolRegistry_88451___in_e8e53b31e7"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45800_e87a7e03bd_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l45800_e87a7e03bd_1)
                    value_4 = value_3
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_regExpHooks_111516___init_6439d3ad9e = False
def fn_t2p_rt_core_ts_regExpHooks_111516___init_6439d3ad9e(state):
    "Generated function: fn_t2p_rt_core_ts_regExpHooks_111516___init_6439d3ad9e"
    global _linked_fn_t2p_rt_core_ts_regExpHooks_111516___init_6439d3ad9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_regExpHooks_111516___init_6439d3ad9e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_regExpHooks_111516___init_6439d3ad9e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        def value_1():
                            def invoke(argument0, argument1):
                                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_1()
                            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke(argument0, argument1):
                                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_3()
                            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke(argument0, argument1):
                                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_5()
                            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef), (state, ))
                        value_6 = _roots.keep(value_5())
                        def value_7():
                            def invoke(argument0, argument1):
                                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_7()
                            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef), (state, ))
                        value_8 = _roots.keep(value_7())
                        def value_9():
                            def invoke(argument0, argument1):
                                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_9()
                            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef), (state, ))
                        value_10 = _roots.keep(value_9())
                        def value_11():
                            def invoke(argument0, argument1):
                                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_11()
                            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef), (state, ))
                        value_12 = _roots.keep(value_11())
                        value_13 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpHooks_111251____c05c55d755(value_2, value_4, value_6, value_8, value_10, value_12))
                        local_t2p_l45802_471c8bd201_13 = _roots.bind(_Cell(value_13))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l45802_471c8bd201_13)
                    value_16 = value_15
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_joiningArrays_140394___in_75e19625a0(state):
    "Generated function: fn_t2p_rt_core_ts_joiningArrays_140394___in_75e19625a0"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45803_9c365e84f6_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l45803_9c365e84f6_1)
                    value_4 = value_3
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_proxyGlobalCache_177696___bae75fb8d9 = False
def fn_t2p_rt_core_ts_proxyGlobalCache_177696___bae75fb8d9(state):
    "Generated function: fn_t2p_rt_core_ts_proxyGlobalCache_177696___bae75fb8d9"
    global _linked_fn_t2p_rt_core_ts_proxyGlobalCache_177696___bae75fb8d9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_proxyGlobalCache_177696___bae75fb8d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_proxyGlobalCache_177696___bae75fb8d9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_185300_done___ini_0e9da51cbd = False
def fn_t2p_rt_core_ts_t2p_top_185300_done___ini_0e9da51cbd(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185300_done___ini_0e9da51cbd"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185300_done___ini_0e9da51cbd, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185300_done___ini_0e9da51cbd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_185300_done___ini_0e9da51cbd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_185300____fce3c6e7f8(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_185341_done___ini_78677758b9 = False
def fn_t2p_rt_core_ts_t2p_top_185341_done___ini_78677758b9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185341_done___ini_78677758b9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185341_done___ini_78677758b9, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185341_done___ini_78677758b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_185341_done___ini_78677758b9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_185341____c7bc79ef29(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_185807_done___ini_f826172038 = False
def fn_t2p_rt_core_ts_t2p_top_185807_done___ini_f826172038(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185807_done___ini_f826172038"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185807_done___ini_f826172038, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185807_done___ini_f826172038:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_185807_done___ini_f826172038 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_185807____1022abb769(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_186234_done___ini_d4e4667428 = False
def fn_t2p_rt_core_ts_t2p_top_186234_done___ini_d4e4667428(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186234_done___ini_d4e4667428"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186234_done___ini_d4e4667428, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186234_done___ini_d4e4667428:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_186234_done___ini_d4e4667428 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_186234____a5210e375c(state)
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

def fn_t2p_rt_core_ts_realmJobFinalizers_288905_354fd28d17(state):
    "Generated function: fn_t2p_rt_core_ts_realmJobFinalizers_288905_354fd28d17"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45805_098234f280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l45805_098234f280_1)
                    value_4 = value_3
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_293261_done___ini_e8d6f46021 = False
def fn_t2p_rt_core_ts_t2p_top_293261_done___ini_e8d6f46021(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_293261_done___ini_e8d6f46021"
    global _linked_fn_t2p_rt_core_ts_t2p_top_293261_done___ini_e8d6f46021, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_293261_done___ini_e8d6f46021:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_293261_done___ini_e8d6f46021 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_293261____1f2abb0639(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_af2948c7b5 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_af2948c7b5(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_af2948c7b5"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_af2948c7b5, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_af2948c7b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_af2948c7b5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_rangeErrorClassCache_1199_a245c198ae(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f910d4ee3d = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f910d4ee3d(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f910d4ee3d"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f910d4ee3d, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f910d4ee3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f910d4ee3d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_setClassCache_12229___ini_dd990ea8d3(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa061ef5ed = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa061ef5ed(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa061ef5ed"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa061ef5ed, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa061ef5ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa061ef5ed = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_isNaNCache_12712___initia_b633735656(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf9edc28d4 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf9edc28d4(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf9edc28d4"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf9edc28d4, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf9edc28d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf9edc28d4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_symbolGlobalCache_88647___616106cf01(state)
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

def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f4df3d7b4e(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f4df3d7b4e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_proxyGlobalCache_177696___bae75fb8d9(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_01b4a8bcdd = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_01b4a8bcdd(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_01b4a8bcdd"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_01b4a8bcdd, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_01b4a8bcdd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_01b4a8bcdd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsObjectToStringMethod_18_1542e7ca66(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_38bfd0c2a4 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_38bfd0c2a4(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_38bfd0c2a4"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_38bfd0c2a4, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_38bfd0c2a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_38bfd0c2a4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_185257_done___ini_0d3f2cdc64(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6489b01b7a = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6489b01b7a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6489b01b7a"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6489b01b7a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6489b01b7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6489b01b7a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_185852_done___ini_5ba8d2caf3(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a7d6952932 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a7d6952932(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a7d6952932"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a7d6952932, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a7d6952932:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a7d6952932 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_186660_done___ini_d12551badb(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a71b59369c = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a71b59369c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a71b59369c"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a71b59369c, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a71b59369c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a71b59369c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_186713_done___ini_0b27ff6dcf(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_efcc48c5fc = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_efcc48c5fc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_efcc48c5fc"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_efcc48c5fc, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_efcc48c5fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_efcc48c5fc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_187626_done___ini_8f50b8ea8f(state)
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
