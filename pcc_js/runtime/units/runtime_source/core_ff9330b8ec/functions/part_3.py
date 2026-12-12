# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys
from pcc_js.runtime import _key_comparison
from pcc_js.runtime import _descriptor_index

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16 = False
def fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, local_t2p_l667_78a377b956_0):
    "Generated function: fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16"
    global _linked_fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l667_78a377b956_0.get()
            value_3 = value_2
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_3,))
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l667_78a377b956_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74 = False
def fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, local_t2p_l670_82db0306ec_0):
    "Generated function: fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74"
    global _linked_fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l670_82db0306ec_0.get()
            value_3 = value_2
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_3,))
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l670_82db0306ec_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsDefineClassField_31636__7db3ac1cb4 = False
def fn_t2p_rt_core_ts_jsDefineClassField_31636__7db3ac1cb4(state, local_t2p_l836_70b0063153_0, local_t2p_l837_b176fe1916_1, local_t2p_l838_d87e7a1018_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineClassField_31636__7db3ac1cb4"
    global _linked_fn_t2p_rt_core_ts_jsDefineClassField_31636__7db3ac1cb4, unit_3d0c4d3b503e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsDefineClassField_31636__7db3ac1cb4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsDefineClassField_31636__7db3ac1cb4 = True
    with state._heap.frame(state, (local_t2p_l836_70b0063153_0, local_t2p_l837_b176fe1916_1, local_t2p_l838_d87e7a1018_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l836_70b0063153_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l837_b176fe1916_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l838_d87e7a1018_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefineKeyValue_98257____d9bf882c19(state, value_6, value_10, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsDefineMethod_31828____6b8886218d = False
def fn_t2p_rt_core_ts_jsDefineMethod_31828____6b8886218d(state, local_t2p_l839_a396722b54_0, local_t2p_l840_306f836722_1, local_t2p_l841_64d3f155f0_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineMethod_31828____6b8886218d"
    global _linked_fn_t2p_rt_core_ts_jsDefineMethod_31828____6b8886218d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsDefineMethod_31828____6b8886218d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsDefineMethod_31828____6b8886218d = True
    with state._heap.frame(state, (local_t2p_l839_a396722b54_0, local_t2p_l840_306f836722_1, local_t2p_l841_64d3f155f0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l839_a396722b54_0.get()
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
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l839_a396722b54_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7.tag != 6:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l840_306f836722_1.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l841_64d3f155f0_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_9, value_11, value_14, value_15, value_16, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsArrayLiteralNew_53862___eca02d5d91 = False
def fn_t2p_rt_core_ts_jsArrayLiteralNew_53862___eca02d5d91(state):
    "Generated function: fn_t2p_rt_core_ts_jsArrayLiteralNew_53862___eca02d5d91"
    global _linked_fn_t2p_rt_core_ts_jsArrayLiteralNew_53862___eca02d5d91, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsArrayLiteralNew_53862___eca02d5d91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsArrayLiteralNew_53862___eca02d5d91 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l988_22dce53925_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l988_22dce53925_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsSourceFunction_57700____58a79fd548 = False
def fn_t2p_rt_core_ts_jsSourceFunction_57700____58a79fd548(state, local_t2p_l1016_c31e294762_0, local_t2p_l1017_9476119c8e_1, local_t2p_l1018_14cb2ba68c_2):
    "Generated function: fn_t2p_rt_core_ts_jsSourceFunction_57700____58a79fd548"
    global _linked_fn_t2p_rt_core_ts_jsSourceFunction_57700____58a79fd548, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsSourceFunction_57700____58a79fd548:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsSourceFunction_57700____58a79fd548 = True
    with state._heap.frame(state, (local_t2p_l1016_c31e294762_0, local_t2p_l1017_9476119c8e_1, local_t2p_l1018_14cb2ba68c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1016_c31e294762_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1018_14cb2ba68c_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1019_ac9ed1027f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1019_ac9ed1027f_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1019_ac9ed1027f_8
                value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                value_12 = value_11 == 6
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l1019_ac9ed1027f_8
                        if value_13.tag != 6:
                            raise PortableFault(1, None)
                        value_14 = value_13._read(0)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("length")
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l1017_9476119c8e_1.get()
                        value_18 = value_17
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(True)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_15, value_16, value_20, value_21, value_22, value_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l1019_ac9ed1027f_8
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _roots.operands[0].append(value_26)
                return value_26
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

_linked_fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083 = False
def fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, local_t2p_l1034_89709077ed_0, local_t2p_l1035_96afe2a29e_1, local_t2p_l1036_fc230e2556_2, local_t2p_l1037_810c09e7d3_3, local_t2p_l1038_e517f62b16_4, local_t2p_l1039_1785849b0e_5, local_t2p_l1040_4a3a623d6b_6):
    "Generated function: fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083"
    global _linked_fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083, unit_8bbb157562b1, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083 = True
    with state._heap.frame(state, (local_t2p_l1034_89709077ed_0, local_t2p_l1035_96afe2a29e_1, local_t2p_l1036_fc230e2556_2, local_t2p_l1037_810c09e7d3_3, local_t2p_l1038_e517f62b16_4, local_t2p_l1039_1785849b0e_5, local_t2p_l1040_4a3a623d6b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l1041_ac7d1b4b58_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l1041_ac7d1b4b58_7
                            value_10 = state.global_t2p_rt_core_ts_moduleFunctionValues_6009_d703d8b604.get()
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
                                value_17 = state.global_t2p_rt_core_ts_moduleFunctionValues_6009_d703d8b604.get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l1041_ac7d1b4b58_7
                                value_20 = value_19
                                if math.isnan(value_20):
                                    value_20 = 0
                                elif math.isinf(value_20):
                                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                                else:
                                    value_20 = int(value_20)
                                value_21 = int(value_20) & ((1 << 64) - 1)
                                if value_21 < 0 or value_21 >= len(value_18.cells):
                                    raise PortableFault(1, None)
                                value_22 = value_18.cells[value_21].get()
                                _stmt_stack[-1].append(value_22)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                                value_25 = local_t2p_l1034_89709077ed_0.get()
                                value_26 = value_24 == value_25
                                if value_26:
                                    try:
                                        value_27 = state.global_t2p_rt_core_ts_moduleFunctionValues_6009_d703d8b604.get()
                                        if value_27 is None:
                                            raise PortableFault(1, None)
                                        value_28 = value_27.get()
                                        value_29 = local_t2p_l1041_ac7d1b4b58_7
                                        value_30 = value_29
                                        if math.isnan(value_30):
                                            value_30 = 0
                                        elif math.isinf(value_30):
                                            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                        else:
                                            value_30 = int(value_30)
                                        value_31 = int(value_30) & ((1 << 64) - 1)
                                        if value_31 < 0 or value_31 >= len(value_28.cells):
                                            raise PortableFault(1, None)
                                        value_32 = value_28.cells[value_31].get()
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                        _roots.operands[0].append(value_35)
                                        return value_35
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
                                value_36 = local_t2p_l1041_ac7d1b4b58_7
                                value_37 = value_36 + 1.0
                                local_t2p_l1041_ac7d1b4b58_7 = value_37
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
                value_38 = local_t2p_l1035_96afe2a29e_1.get()
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l1036_fc230e2556_2.get()
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l1037_810c09e7d3_3.get()
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l1038_e517f62b16_4.get()
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l1039_1785849b0e_5.get()
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l1040_4a3a623d6b_6.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_39, value_41, value_43, value_45, value_47, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l1042_a61ab5391d_50 = value_50
                _roots.scopes[-1].append(local_t2p_l1042_a61ab5391d_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = state.global_t2p_rt_core_ts_moduleFunctionValues_6009_d703d8b604.get()
                _stmt_stack[-1].append(value_52)
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _stmt_stack[-1].append(value_53)
                with _roots.heap.scope_context:
                    try:
                        value_54 = local_t2p_l1034_89709077ed_0.get()
                        value_55 = local_t2p_l1042_a61ab5391d_50
                        value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ModuleFunctionValue_60032_25446ceae1(value_54, value_56)
                        local_t2p_l1043_5ebca06a31_57 = _roots.bind(_Cell(value_57))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = _roots.keep(local_t2p_l1043_5ebca06a31_57)
                    value_60 = value_59
                value_61 = value_53.capacity
                try:
                    value_53.cells.append(_Cell(value_60))
                    value_62 = len(value_53.cells)
                    value_53.capacity = value_61 if value_62 <= value_61 else max(value_62, max(1, value_61 * 2))
                    if value_53.capacity != value_61:
                        value_53.owner = object()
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
            try:
                value_63 = local_t2p_l1042_a61ab5391d_50
                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                _roots.operands[0].append(value_64)
                return value_64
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

_linked_fn_t2p_rt_core_ts_jsInstanceOf_80655____f08139ec0b = False
def fn_t2p_rt_core_ts_jsInstanceOf_80655____f08139ec0b(state, local_t2p_l1191_f17017950f_0, local_t2p_l1192_c7aab0fa79_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsInstanceOf_80655____f08139ec0b"
    global _linked_fn_t2p_rt_core_ts_jsInstanceOf_80655____f08139ec0b, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsInstanceOf_80655____f08139ec0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsInstanceOf_80655____f08139ec0b = True
    with state._heap.frame(state, (local_t2p_l1191_f17017950f_0, local_t2p_l1192_c7aab0fa79_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1192_c7aab0fa79_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Right-hand side of 'instanceof' is not an object")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_6)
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
                value_8 = local_t2p_l1192_c7aab0fa79_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("hasInstance")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1193_dbd913d0dd_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1193_dbd913d0dd_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1193_dbd913d0dd_14
                value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                value_18 = value_17 != 0
                value_19 = value_18
                if value_18:
                    value_20 = local_t2p_l1193_dbd913d0dd_14
                    value_21 = _storage._read_tag_37f69ecb266d05(value_20, _roots.operands[-1])
                    value_22 = value_21 != 1
                    value_19 = value_22
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l1193_dbd913d0dd_14
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireCallable_137332____fca75c8af7(state, value_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l1193_dbd913d0dd_14
                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l1192_c7aab0fa79_1.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        with _roots.heap.scope_context:
                            try:
                                value_33 = local_t2p_l1191_f17017950f_0.get()
                                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                value_35 = _Cell(value_34)
                                value_36 = _Vector([value_35], 1)
                                local_t2p_l1194_eb8a6869ea_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l1194_eb8a6869ea_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_29, value_32, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_42)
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
                value_44 = local_t2p_l1191_f17017950f_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l1192_c7aab0fa79_1.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = fn_t2p_rt_core_ts_ordinaryInstanceOf_81267__82892953d0(state, value_46, value_49)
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

_linked_fn_t2p_rt_core_ts_ordinaryInstanceOf_81267__82892953d0 = False
def fn_t2p_rt_core_ts_ordinaryInstanceOf_81267__82892953d0(state, local_t2p_l1197_7d28133d04_0, local_t2p_l1198_5d4ea10ee2_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_ordinaryInstanceOf_81267__82892953d0"
    global _linked_fn_t2p_rt_core_ts_ordinaryInstanceOf_81267__82892953d0, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_ordinaryInstanceOf_81267__82892953d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_ordinaryInstanceOf_81267__82892953d0 = True
    with state._heap.frame(state, (local_t2p_l1197_7d28133d04_0, local_t2p_l1198_5d4ea10ee2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1198_5d4ea10ee2_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Right-hand side of 'instanceof' is not callable")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_6)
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
                value_8 = local_t2p_l1198_5d4ea10ee2_1.get()
                if value_8.tag != 6:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                value_12 = _storage._copy_798546d244897c(value_11, False)
                local_t2p_l1199_490996e109_12 = value_12
                _roots.scopes[-1].append(local_t2p_l1199_490996e109_12)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1199_490996e109_12
                value_16 = _storage._read_tag_798546d244897c(value_14, _stmt_stack[-1])
                value_17 = value_16 == 6
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1197_7d28133d04_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l1199_490996e109_12
                        if value_21.tag != 6:
                            raise PortableFault(1, None)
                        value_22 = value_21.cells[0].get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = fn_t2p_rt_core_ts_jsInstanceOf_80655____f08139ec0b(state, value_20, value_24)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l1198_5d4ea10ee2_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_28)
                value_30 = not (value_29)
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = _Cell("Right-hand side of 'instanceof' is not callable")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_31)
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
                value_33 = local_t2p_l1197_7d28133d04_0.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _storage._read_tag_37f69ecb266d05(value_33, _roots.operands[-1])
                value_35 = value_34 != 6
                if value_35:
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
                value_36 = local_t2p_l1198_5d4ea10ee2_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("prototype")
                _stmt_stack[-1].append(value_39)
                value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l1200_450631a926_40 = value_40
                _roots.scopes[-1].append(local_t2p_l1200_450631a926_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l1200_450631a926_40
                value_43 = _storage._read_tag_37f69ecb266d05(value_42, _roots.operands[-1])
                value_44 = value_43 != 6
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l1200_450631a926_40
                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_47)
                        value_49 = "Function has non-object prototype '" + value_48
                        value_50 = value_49 + "' in instanceof check"
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_51)
                        _stmt_stack[-1].append(value_52)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_53 = local_t2p_l1197_7d28133d04_0.get()
                _stmt_stack[-1].append(value_53)
                if value_53.tag != 6:
                    raise PortableFault(1, None)
                value_54 = value_53._read(0)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_55)
                _stmt_stack[-1].append(value_56)
                local_t2p_l1201_bfcf2f5176_56 = _roots.bind(_Cell(value_56))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_58 = local_t2p_l1201_bfcf2f5176_56.get()
                        value_59 = _storage._read_tag_37f69ecb266d05(value_58, None)
                        value_60 = value_59 == 6
                        value_61 = value_60
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_61:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_62 = local_t2p_l1201_bfcf2f5176_56.get()
                            _stmt_stack[-1].append(value_62)
                            if value_62.tag != 6:
                                raise PortableFault(1, None)
                            value_63 = value_62._read(0)
                            _stmt_stack[-1].append(value_63)
                            value_64 = local_t2p_l1200_450631a926_40
                            if value_64.tag != 6:
                                raise PortableFault(1, None)
                            value_65 = value_64._read(0)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _reference_identity(value_63) == _reference_identity(value_65)
                            if value_66:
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
                            value_67 = local_t2p_l1201_bfcf2f5176_56.get()
                            _stmt_stack[-1].append(value_67)
                            if value_67.tag != 6:
                                raise PortableFault(1, None)
                            value_68 = value_67._read(0)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_69)
                            _stmt_stack[-1].append(value_70)
                            local_t2p_l1201_bfcf2f5176_56.value = _storage._store_37f69ecb266d05(local_t2p_l1201_bfcf2f5176_56.value, value_70)
                        except (_Return, _Thrown) as _stmt_error:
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
                return False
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

_linked_fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf = False
def fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, local_t2p_l1303_885e366366_0):
    "Generated function: fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf"
    global _linked_fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf, unit_73e301235121, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _value = _descriptor_index.own_key(local_t2p_l1303_885e366366_0)
            if _value is not None:
                _result = _value
                state._heap.poll((state, local_t2p_l1303_885e366366_0, _result))
                return _result
    with state._heap.frame(state, (local_t2p_l1303_885e366366_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1303_885e366366_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 4
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l1303_885e366366_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                    value_8 = value_7 == 5
                    value_5 = value_8
                if value_5:
                    try:
                        value_9 = local_t2p_l1303_885e366366_0.get()
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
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
                value_11 = local_t2p_l1303_885e366366_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("string")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsToPrimitive_96803____c2a367de56(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1304_72c49bd72d_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1304_72c49bd72d_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1304_72c49bd72d_15
                value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                value_19 = value_18 == 5
                if value_19:
                    value_21 = local_t2p_l1304_72c49bd72d_15
                    value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                    _stmt_stack[-1].append(value_22)
                    value_20 = value_22
                else:
                    value_23 = local_t2p_l1304_72c49bd72d_15
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_25)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_27)
                    _stmt_stack[-1].append(value_28)
                    value_20 = value_28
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

def fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, local_t2p_l1305_e2e8581b30_0, local_t2p_l1306_3a991e7162_1):
    "Generated function: fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb"
    with state._heap.frame(state, (local_t2p_l1305_e2e8581b30_0, local_t2p_l1306_3a991e7162_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1305_e2e8581b30_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1306_3a991e7162_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_core_ts_requirePropertyBase_25600_b6c08c22cf(state, value_5, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1306_3a991e7162_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_13)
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

_linked_fn_t2p_rt_core_ts_objectOwnNames_102424____dd63de3f9c = False
def fn_t2p_rt_core_ts_objectOwnNames_102424____dd63de3f9c(state, local_t2p_l1349_ff749b0420_0, local_t2p_l1350_ddfdc68450_1):
    "Generated function: fn_t2p_rt_core_ts_objectOwnNames_102424____dd63de3f9c"
    global _linked_fn_t2p_rt_core_ts_objectOwnNames_102424____dd63de3f9c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectOwnNames_102424____dd63de3f9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectOwnNames_102424____dd63de3f9c = True
    with state._heap.frame(state, (local_t2p_l1349_ff749b0420_0, local_t2p_l1350_ddfdc68450_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1350_ddfdc68450_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_ownStringKeys_226778____f6d885a5e6(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1351_23c3010850_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1351_23c3010850_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l1352_e7558644dc_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l1352_e7558644dc_13)
                    value_16 = value_15
                local_t2p_l1353_bd557e7b70_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1353_bd557e7b70_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1354_a2d2b0bb8e_17 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_19 = local_t2p_l1354_a2d2b0bb8e_17
                            value_20 = local_t2p_l1351_23c3010850_11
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
                                value_27 = local_t2p_l1353_bd557e7b70_16
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l1351_23c3010850_11
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l1354_a2d2b0bb8e_17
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
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_35)
                                _stmt_stack[-1].append(value_36)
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
                                value_39 = local_t2p_l1354_a2d2b0bb8e_17
                                value_40 = value_39 + 1.0
                                local_t2p_l1354_a2d2b0bb8e_17 = value_40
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
                value_41 = local_t2p_l1353_bd557e7b70_16
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_42)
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

_linked_fn_t2p_rt_core_ts_booleanToString_105785____7d9ab59bb6 = False
def fn_t2p_rt_core_ts_booleanToString_105785____7d9ab59bb6(state, local_t2p_l1378_074fdf6454_0, local_t2p_l1379_4a04cc4616_1):
    "Generated function: fn_t2p_rt_core_ts_booleanToString_105785____7d9ab59bb6"
    global _linked_fn_t2p_rt_core_ts_booleanToString_105785____7d9ab59bb6, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_booleanToString_105785____7d9ab59bb6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_booleanToString_105785____7d9ab59bb6 = True
    with state._heap.frame(state, (local_t2p_l1378_074fdf6454_0, local_t2p_l1379_4a04cc4616_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1378_074fdf6454_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("toString")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_booleanValue_105301____8477b54d7a(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1380_0cf11bbdad_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1380_0cf11bbdad_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1380_0cf11bbdad_7
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 2
                if value_11:
                    value_13 = local_t2p_l1380_0cf11bbdad_7
                    if value_13.tag != 2:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    if value_14:
                        value_15 = "true"
                    else:
                        value_15 = "false"
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_16)
                    _stmt_stack[-1].append(value_17)
                    value_12 = value_17
                else:
                    value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _stmt_stack[-1].append(value_18)
                    value_12 = value_18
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

_linked_fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec = False
def fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, local_t2p_l1389_9c7da1fcaa_0, local_t2p_l1390_68d6b882e2_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec"
    global _linked_fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _value = _key_comparison.equal(local_t2p_l1389_9c7da1fcaa_0.get(), local_t2p_l1390_68d6b882e2_1, 'same')
            if _value is not None:
                _result = _value
                state._heap.poll((state, local_t2p_l1389_9c7da1fcaa_0, local_t2p_l1390_68d6b882e2_1, _result))
                return _result
    with state._heap.frame(state, (local_t2p_l1389_9c7da1fcaa_0, local_t2p_l1390_68d6b882e2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1389_9c7da1fcaa_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 3
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l1390_68d6b882e2_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                    value_9 = value_8 == 3
                    value_6 = value_9
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1389_9c7da1fcaa_0.get()
                        _stmt_stack[-1].append(value_10)
                        if value_10.tag != 3:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        value_12 = local_t2p_l1389_9c7da1fcaa_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12.tag != 3:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        value_14 = value_11 != value_13
                        if value_14:
                            try:
                                value_15 = local_t2p_l1390_68d6b882e2_1.get()
                                if value_15.tag != 3:
                                    raise PortableFault(1, None)
                                value_16 = value_15._read(0)
                                value_17 = local_t2p_l1390_68d6b882e2_1.get()
                                if value_17.tag != 3:
                                    raise PortableFault(1, None)
                                value_18 = value_17._read(0)
                                value_19 = value_16 != value_18
                                return value_19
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
                        value_20 = local_t2p_l1389_9c7da1fcaa_0.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20.tag != 3:
                            raise PortableFault(1, None)
                        value_21 = value_20._read(0)
                        value_22 = value_21 == 0.0
                        value_23 = value_22
                        if value_22:
                            value_24 = local_t2p_l1390_68d6b882e2_1.get()
                            _stmt_stack[-1].append(value_24)
                            if value_24.tag != 3:
                                raise PortableFault(1, None)
                            value_25 = value_24._read(0)
                            value_26 = value_25 == 0.0
                            value_23 = value_26
                        if value_23:
                            try:
                                value_27 = local_t2p_l1389_9c7da1fcaa_0.get()
                                if value_27.tag != 3:
                                    raise PortableFault(1, None)
                                value_28 = value_27._read(0)
                                if value_28 == 0.0:
                                    value_29 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_28))
                                else:
                                    value_29 = 1.0 / value_28
                                value_30 = local_t2p_l1390_68d6b882e2_1.get()
                                if value_30.tag != 3:
                                    raise PortableFault(1, None)
                                value_31 = value_30._read(0)
                                if value_31 == 0.0:
                                    value_32 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_31))
                                else:
                                    value_32 = 1.0 / value_31
                                value_33 = value_29 == value_32
                                return value_33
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
                value_34 = local_t2p_l1389_9c7da1fcaa_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l1390_68d6b882e2_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsPrimitiveEqual_89150____3f83554c32(state, value_36, value_39)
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

_linked_fn_t2p_rt_core_ts_unitsIndexOf_112853____798238ba66 = False
def fn_t2p_rt_core_ts_unitsIndexOf_112853____798238ba66(state, local_t2p_l1430_1111e09a5c_0, local_t2p_l1431_9c67c33386_1, local_t2p_l1432_f66f0d12da_2) -> float:
    "Generated function: fn_t2p_rt_core_ts_unitsIndexOf_112853____798238ba66"
    global _linked_fn_t2p_rt_core_ts_unitsIndexOf_112853____798238ba66, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_unitsIndexOf_112853____798238ba66:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_unitsIndexOf_112853____798238ba66 = True
    with state._heap.frame(state, (local_t2p_l1430_1111e09a5c_0, local_t2p_l1431_9c67c33386_1, local_t2p_l1432_f66f0d12da_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    value_4 = local_t2p_l1432_f66f0d12da_2.get()
                    local_t2p_l1433_0edc1c16a8_4 = value_4
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l1433_0edc1c16a8_4
                            value_7 = local_t2p_l1431_9c67c33386_1.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_6 + value_11
                            value_13 = local_t2p_l1430_1111e09a5c_0.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = len(value_14.cells)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            value_17 = float(value_16)
                            value_18 = value_12 <= value_17
                            value_19 = value_18
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_19:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l1430_1111e09a5c_0.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l1431_9c67c33386_1.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l1433_0edc1c16a8_4
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_unitsMatchAt_112626____90ed18f2fb(state, value_21, value_23, value_25)
                                if value_26:
                                    try:
                                        value_27 = local_t2p_l1433_0edc1c16a8_4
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_28 = local_t2p_l1433_0edc1c16a8_4
                                value_29 = value_28 + 1.0
                                local_t2p_l1433_0edc1c16a8_4 = value_29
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
                value_30 = -(1.0)
                return value_30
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

_linked_fn_t2p_rt_core_ts_stringCodePointAt_114123__aa99eaf51d = False
def fn_t2p_rt_core_ts_stringCodePointAt_114123__aa99eaf51d(state, local_t2p_l1449_bccc8241d6_0, local_t2p_l1450_b5967a632e_1):
    "Generated function: fn_t2p_rt_core_ts_stringCodePointAt_114123__aa99eaf51d"
    global _linked_fn_t2p_rt_core_ts_stringCodePointAt_114123__aa99eaf51d, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringCodePointAt_114123__aa99eaf51d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringCodePointAt_114123__aa99eaf51d = True
    with state._heap.frame(state, (local_t2p_l1449_bccc8241d6_0, local_t2p_l1450_b5967a632e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1449_bccc8241d6_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("codePointAt")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1451_1d76c18c75_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1451_1d76c18c75_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1450_b5967a632e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_13)
                local_t2p_l1452_e5cf3b933a_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1452_e5cf3b933a_14
                value_17 = value_16 < 0.0
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l1452_e5cf3b933a_14
                    value_20 = local_t2p_l1451_1d76c18c75_7
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_25 = value_19 >= value_24
                    value_18 = value_25
                if value_18:
                    try:
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[0].append(value_26)
                        return value_26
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
                value_27 = local_t2p_l1451_1d76c18c75_7
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                value_29 = local_t2p_l1452_e5cf3b933a_14
                value_30 = value_29
                if math.isnan(value_30):
                    value_30 = 0
                elif math.isinf(value_30):
                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                else:
                    value_30 = int(value_30)
                value_31 = int(value_30) & ((1 << 64) - 1)
                if value_31 < 0 or value_31 >= len(value_28.cells):
                    raise PortableFault(1, None)
                value_32 = value_28.cells[value_31].get()
                local_t2p_l1453_f235627b99_32 = value_32
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l1453_f235627b99_32
                value_35 = value_34 >= 55296.0
                value_36 = value_35
                if value_35:
                    value_37 = local_t2p_l1453_f235627b99_32
                    value_38 = value_37 <= 56319.0
                    value_36 = value_38
                value_39 = value_36
                if value_36:
                    value_40 = local_t2p_l1452_e5cf3b933a_14
                    value_41 = value_40 + 1.0
                    value_42 = local_t2p_l1451_1d76c18c75_7
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = len(value_43.cells)
                    value_45 = int(value_44) & ((1 << 64) - 1)
                    value_46 = float(value_45)
                    value_47 = value_41 < value_46
                    value_39 = value_47
                if value_39:
                    try:
                        value_48 = local_t2p_l1451_1d76c18c75_7
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        value_50 = local_t2p_l1452_e5cf3b933a_14
                        value_51 = value_50 + 1.0
                        value_52 = value_51
                        if math.isnan(value_52):
                            value_52 = 0
                        elif math.isinf(value_52):
                            value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                        else:
                            value_52 = int(value_52)
                        value_53 = int(value_52) & ((1 << 64) - 1)
                        if value_53 < 0 or value_53 >= len(value_49.cells):
                            raise PortableFault(1, None)
                        value_54 = value_49.cells[value_53].get()
                        local_t2p_l1454_ea662182fb_54 = value_54
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l1454_ea662182fb_54
                        value_57 = value_56 >= 56320.0
                        value_58 = value_57
                        if value_57:
                            value_59 = local_t2p_l1454_ea662182fb_54
                            value_60 = value_59 <= 57343.0
                            value_58 = value_60
                        if value_58:
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l1453_f235627b99_32
                                value_62 = value_61 - 55296.0
                                value_63 = value_62 * 1024.0
                                value_64 = local_t2p_l1454_ea662182fb_54
                                value_65 = value_64 - 56320.0
                                value_66 = value_63 + value_65
                                value_67 = value_66 + 65536.0
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_num_110405____fbf3510578(state, value_68)
                                _stmt_stack[-1].append(value_69)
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
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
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
                value_70 = local_t2p_l1453_f235627b99_32
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_num_110405____fbf3510578(state, value_71)
                _stmt_stack[-1].append(value_72)
                _roots.operands[0].append(value_72)
                return value_72
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_trimUnits_118170____58182d8be4 = False
def fn_t2p_rt_core_ts_trimUnits_118170____58182d8be4(state, local_t2p_l1506_64be332e84_0, local_t2p_l1507_9728d5a870_1, local_t2p_l1508_b6b480bde9_2, local_t2p_l1509_b53483743d_3):
    "Generated function: fn_t2p_rt_core_ts_trimUnits_118170____58182d8be4"
    global _linked_fn_t2p_rt_core_ts_trimUnits_118170____58182d8be4, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_trimUnits_118170____58182d8be4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_trimUnits_118170____58182d8be4 = True
    with state._heap.frame(state, (local_t2p_l1506_64be332e84_0, local_t2p_l1507_9728d5a870_1, local_t2p_l1508_b6b480bde9_2, local_t2p_l1509_b53483743d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1506_64be332e84_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1507_9728d5a870_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1510_6138a3bfe8_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1510_6138a3bfe8_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1511_ccf4a2c3c8_11 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l1510_6138a3bfe8_10
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = len(value_14.cells)
                value_16 = int(value_15) & ((1 << 64) - 1)
                value_17 = float(value_16)
                local_t2p_l1512_9bdb08a4b7_17 = value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l1508_b6b480bde9_2.get()
                if value_19:
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l1511_ccf4a2c3c8_11
                                value_21 = local_t2p_l1512_9bdb08a4b7_17
                                value_22 = value_20 < value_21
                                value_23 = value_22
                                if value_22:
                                    value_24 = local_t2p_l1510_6138a3bfe8_10
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l1511_ccf4a2c3c8_11
                                    value_27 = value_26
                                    if math.isnan(value_27):
                                        value_27 = 0
                                    elif math.isinf(value_27):
                                        value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                                    else:
                                        value_27 = int(value_27)
                                    value_28 = int(value_27) & ((1 << 64) - 1)
                                    if value_28 < 0 or value_28 >= len(value_25.cells):
                                        raise PortableFault(1, None)
                                    value_29 = value_25.cells[value_28].get()
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_isTrimmed_117873____436bf08725(state, value_30)
                                    value_23 = value_31
                                value_32 = value_23
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_32:
                                break
                            try:
                                try:
                                    value_33 = local_t2p_l1511_ccf4a2c3c8_11
                                    value_34 = value_33 + 1.0
                                    local_t2p_l1511_ccf4a2c3c8_11 = value_34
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l1509_b53483743d_3.get()
                if value_35:
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_36 = local_t2p_l1512_9bdb08a4b7_17
                                value_37 = local_t2p_l1511_ccf4a2c3c8_11
                                value_38 = value_36 > value_37
                                value_39 = value_38
                                if value_38:
                                    value_40 = local_t2p_l1510_6138a3bfe8_10
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l1512_9bdb08a4b7_17
                                    value_43 = value_42 - 1.0
                                    value_44 = value_43
                                    if math.isnan(value_44):
                                        value_44 = 0
                                    elif math.isinf(value_44):
                                        value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                    else:
                                        value_44 = int(value_44)
                                    value_45 = int(value_44) & ((1 << 64) - 1)
                                    if value_45 < 0 or value_45 >= len(value_41.cells):
                                        raise PortableFault(1, None)
                                    value_46 = value_41.cells[value_45].get()
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_isTrimmed_117873____436bf08725(state, value_47)
                                    value_39 = value_48
                                value_49 = value_39
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_49:
                                break
                            try:
                                try:
                                    value_50 = local_t2p_l1512_9bdb08a4b7_17
                                    value_51 = value_50 - 1.0
                                    local_t2p_l1512_9bdb08a4b7_17 = value_51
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l1510_6138a3bfe8_10
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l1511_ccf4a2c3c8_11
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l1512_9bdb08a4b7_17
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, value_53, value_55, value_57)
                _stmt_stack[-1].append(value_58)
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

_linked_fn_t2p_rt_core_ts_stringToString_120826____97a1871636 = False
def fn_t2p_rt_core_ts_stringToString_120826____97a1871636(state, local_t2p_l1553_65593a3de1_0, local_t2p_l1554_cf2f9aaa97_1):
    "Generated function: fn_t2p_rt_core_ts_stringToString_120826____97a1871636"
    global _linked_fn_t2p_rt_core_ts_stringToString_120826____97a1871636, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_stringToString_120826____97a1871636:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_stringToString_120826____97a1871636 = True
    with state._heap.frame(state, (local_t2p_l1553_65593a3de1_0, local_t2p_l1554_cf2f9aaa97_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1553_65593a3de1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 4
                if value_5:
                    try:
                        value_6 = local_t2p_l1553_65593a3de1_0.get()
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
                value_8 = local_t2p_l1553_65593a3de1_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 6
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l1553_65593a3de1_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12.tag != 6:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
                    _stmt_stack[-1].append(value_15)
                    value_17 = _storage._read_tag_798546d244897c(value_15, _stmt_stack[-1])
                    value_18 = value_17 == 21
                    value_11 = value_18
                if value_11:
                    with _roots.heap.scope_context:
                        try:
                            value_19 = local_t2p_l1553_65593a3de1_0.get()
                            if value_19.tag != 6:
                                raise PortableFault(1, None)
                            value_20 = value_19._read(0)
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                            if value_22.tag != 21:
                                raise PortableFault(1, None)
                            value_23 = value_22.cells[0].get()
                            value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                            local_t2p_l1555_c640b6518d_24 = value_24
                            _roots.scopes[-1].append(local_t2p_l1555_c640b6518d_24)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l1555_c640b6518d_24
                            value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                            value_28 = value_27 == 4
                            if value_28:
                                try:
                                    value_29 = local_t2p_l1555_c640b6518d_24
                                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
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
                value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_31)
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

def fn_t2p_rt_core_ts_substitution_122638____17de6d5121(state, local_t2p_l1574_538c9becae_0, local_t2p_l1575_20a0f2bf0e_1, local_t2p_l1576_0335a5efcf_2, local_t2p_l1577_59efa7a20f_3, local_t2p_l1578_7ac6d9586f_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_substitution_122638____17de6d5121"
    with state._heap.frame(state, (local_t2p_l1574_538c9becae_0, local_t2p_l1575_20a0f2bf0e_1, local_t2p_l1576_0335a5efcf_2, local_t2p_l1577_59efa7a20f_3, local_t2p_l1578_7ac6d9586f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l1576_0335a5efcf_2.get()
                value_7 = local_t2p_l1574_538c9becae_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = len(value_8.cells)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_6 + value_11
                local_t2p_l1579_8206e46504_12 = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l1580_1909955480_13 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_15 = local_t2p_l1580_1909955480_13
                            value_16 = local_t2p_l1577_59efa7a20f_3.get()
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_15 < value_20
                            value_22 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            try:
                                value_23 = local_t2p_l1577_59efa7a20f_3.get()
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                value_25 = local_t2p_l1580_1909955480_13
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
                                local_t2p_l1581_2d87df055c_28 = value_28
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_30 = local_t2p_l1581_2d87df055c_28
                                value_31 = value_30 == 36.0
                                value_32 = value_31
                                if value_31:
                                    value_33 = local_t2p_l1580_1909955480_13
                                    value_34 = value_33 + 1.0
                                    value_35 = local_t2p_l1577_59efa7a20f_3.get()
                                    _stmt_stack[-1].append(value_35)
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = len(value_36.cells)
                                    value_38 = int(value_37) & ((1 << 64) - 1)
                                    value_39 = float(value_38)
                                    value_40 = value_34 < value_39
                                    value_32 = value_40
                                if value_32:
                                    try:
                                        value_41 = local_t2p_l1577_59efa7a20f_3.get()
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        value_43 = local_t2p_l1580_1909955480_13
                                        value_44 = value_43 + 1.0
                                        value_45 = value_44
                                        if math.isnan(value_45):
                                            value_45 = 0
                                        elif math.isinf(value_45):
                                            value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                        else:
                                            value_45 = int(value_45)
                                        value_46 = int(value_45) & ((1 << 64) - 1)
                                        if value_46 < 0 or value_46 >= len(value_42.cells):
                                            raise PortableFault(1, None)
                                        value_47 = value_42.cells[value_46].get()
                                        local_t2p_l1582_c8f5bd2fef_47 = value_47
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_49 = local_t2p_l1582_c8f5bd2fef_47
                                        value_50 = value_49 == 36.0
                                        if value_50:
                                            def value_51():
                                                nonlocal local_t2p_l1579_8206e46504_12, local_t2p_l1580_1909955480_13, local_t2p_l1581_2d87df055c_28, local_t2p_l1582_c8f5bd2fef_47
                                                with _roots.heap.statement_context:
                                                    value_52 = local_t2p_l1578_7ac6d9586f_4.get()
                                                    _stmt_stack[-1].append(value_52)
                                                    if value_52 is None:
                                                        raise PortableFault(1, None)
                                                    value_53 = value_52.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = value_53.capacity
                                                    try:
                                                        value_53.cells.append(_Cell(36.0))
                                                        value_55 = len(value_53.cells)
                                                        value_53.capacity = value_54 if value_55 <= value_54 else max(value_55, max(1, value_54 * 2))
                                                        if value_53.capacity != value_54:
                                                            value_53.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                try:
                                                    value_56 = local_t2p_l1580_1909955480_13
                                                    value_57 = value_56 + 1.0
                                                    local_t2p_l1580_1909955480_13 = value_57
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Continue()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_51()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_58 = local_t2p_l1582_c8f5bd2fef_47
                                        value_59 = value_58 == 38.0
                                        if value_59:
                                            def value_60():
                                                nonlocal local_t2p_l1579_8206e46504_12, local_t2p_l1580_1909955480_13, local_t2p_l1581_2d87df055c_28, local_t2p_l1582_c8f5bd2fef_47
                                                with _roots.heap.statement_context:
                                                    try:
                                                        local_t2p_l1583_a645ce4491_60 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_62 = local_t2p_l1583_a645ce4491_60
                                                                value_63 = local_t2p_l1574_538c9becae_0.get()
                                                                if value_63 is None:
                                                                    raise PortableFault(1, None)
                                                                value_64 = value_63.get()
                                                                value_65 = len(value_64.cells)
                                                                value_66 = int(value_65) & ((1 << 64) - 1)
                                                                value_67 = float(value_66)
                                                                value_68 = value_62 < value_67
                                                                value_69 = value_68
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_69:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_70 = local_t2p_l1578_7ac6d9586f_4.get()
                                                                    _stmt_stack[-1].append(value_70)
                                                                    if value_70 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_71 = value_70.get()
                                                                    _stmt_stack[-1].append(value_71)
                                                                    value_72 = local_t2p_l1574_538c9becae_0.get()
                                                                    _stmt_stack[-1].append(value_72)
                                                                    if value_72 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_73 = value_72.get()
                                                                    _stmt_stack[-1].append(value_73)
                                                                    value_74 = local_t2p_l1583_a645ce4491_60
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
                                                                    value_78 = value_71.capacity
                                                                    try:
                                                                        value_71.cells.append(_Cell(value_77))
                                                                        value_79 = len(value_71.cells)
                                                                        value_71.capacity = value_78 if value_79 <= value_78 else max(value_79, max(1, value_78 * 2))
                                                                        if value_71.capacity != value_78:
                                                                            value_71.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_80 = local_t2p_l1583_a645ce4491_60
                                                                    value_81 = value_80 + 1.0
                                                                    local_t2p_l1583_a645ce4491_60 = value_81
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
                                                    value_82 = local_t2p_l1580_1909955480_13
                                                    value_83 = value_82 + 1.0
                                                    local_t2p_l1580_1909955480_13 = value_83
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Continue()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_60()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_84 = local_t2p_l1582_c8f5bd2fef_47
                                        value_85 = value_84 == 96.0
                                        if value_85:
                                            def value_86():
                                                nonlocal local_t2p_l1579_8206e46504_12, local_t2p_l1580_1909955480_13, local_t2p_l1581_2d87df055c_28, local_t2p_l1582_c8f5bd2fef_47
                                                with _roots.heap.statement_context:
                                                    try:
                                                        local_t2p_l1584_dc044e874b_86 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_88 = local_t2p_l1584_dc044e874b_86
                                                                value_89 = local_t2p_l1576_0335a5efcf_2.get()
                                                                value_90 = value_88 < value_89
                                                                value_91 = value_90
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_91:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_92 = local_t2p_l1578_7ac6d9586f_4.get()
                                                                    _stmt_stack[-1].append(value_92)
                                                                    if value_92 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_93 = value_92.get()
                                                                    _stmt_stack[-1].append(value_93)
                                                                    value_94 = local_t2p_l1575_20a0f2bf0e_1.get()
                                                                    _stmt_stack[-1].append(value_94)
                                                                    if value_94 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_95 = value_94.get()
                                                                    _stmt_stack[-1].append(value_95)
                                                                    value_96 = local_t2p_l1584_dc044e874b_86
                                                                    value_97 = value_96
                                                                    if math.isnan(value_97):
                                                                        value_97 = 0
                                                                    elif math.isinf(value_97):
                                                                        value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                                                    else:
                                                                        value_97 = int(value_97)
                                                                    value_98 = int(value_97) & ((1 << 64) - 1)
                                                                    if value_98 < 0 or value_98 >= len(value_95.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_99 = value_95.cells[value_98].get()
                                                                    value_100 = value_93.capacity
                                                                    try:
                                                                        value_93.cells.append(_Cell(value_99))
                                                                        value_101 = len(value_93.cells)
                                                                        value_93.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                                                                        if value_93.capacity != value_100:
                                                                            value_93.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_102 = local_t2p_l1584_dc044e874b_86
                                                                    value_103 = value_102 + 1.0
                                                                    local_t2p_l1584_dc044e874b_86 = value_103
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
                                                    value_104 = local_t2p_l1580_1909955480_13
                                                    value_105 = value_104 + 1.0
                                                    local_t2p_l1580_1909955480_13 = value_105
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Continue()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_86()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_106 = local_t2p_l1582_c8f5bd2fef_47
                                        value_107 = value_106 == 39.0
                                        if value_107:
                                            def value_108():
                                                nonlocal local_t2p_l1579_8206e46504_12, local_t2p_l1580_1909955480_13, local_t2p_l1581_2d87df055c_28, local_t2p_l1582_c8f5bd2fef_47
                                                with _roots.heap.statement_context:
                                                    try:
                                                        value_109 = local_t2p_l1579_8206e46504_12
                                                        local_t2p_l1585_321631bf4c_109 = value_109
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_111 = local_t2p_l1585_321631bf4c_109
                                                                value_112 = local_t2p_l1575_20a0f2bf0e_1.get()
                                                                if value_112 is None:
                                                                    raise PortableFault(1, None)
                                                                value_113 = value_112.get()
                                                                value_114 = len(value_113.cells)
                                                                value_115 = int(value_114) & ((1 << 64) - 1)
                                                                value_116 = float(value_115)
                                                                value_117 = value_111 < value_116
                                                                value_118 = value_117
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_118:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_119 = local_t2p_l1578_7ac6d9586f_4.get()
                                                                    _stmt_stack[-1].append(value_119)
                                                                    if value_119 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_120 = value_119.get()
                                                                    _stmt_stack[-1].append(value_120)
                                                                    value_121 = local_t2p_l1575_20a0f2bf0e_1.get()
                                                                    _stmt_stack[-1].append(value_121)
                                                                    if value_121 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_122 = value_121.get()
                                                                    _stmt_stack[-1].append(value_122)
                                                                    value_123 = local_t2p_l1585_321631bf4c_109
                                                                    value_124 = value_123
                                                                    if math.isnan(value_124):
                                                                        value_124 = 0
                                                                    elif math.isinf(value_124):
                                                                        value_124 = ((1 << 64) - 1) if value_124 > 0 else 0
                                                                    else:
                                                                        value_124 = int(value_124)
                                                                    value_125 = int(value_124) & ((1 << 64) - 1)
                                                                    if value_125 < 0 or value_125 >= len(value_122.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_126 = value_122.cells[value_125].get()
                                                                    value_127 = value_120.capacity
                                                                    try:
                                                                        value_120.cells.append(_Cell(value_126))
                                                                        value_128 = len(value_120.cells)
                                                                        value_120.capacity = value_127 if value_128 <= value_127 else max(value_128, max(1, value_127 * 2))
                                                                        if value_120.capacity != value_127:
                                                                            value_120.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_129 = local_t2p_l1585_321631bf4c_109
                                                                    value_130 = value_129 + 1.0
                                                                    local_t2p_l1585_321631bf4c_109 = value_130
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
                                                    value_131 = local_t2p_l1580_1909955480_13
                                                    value_132 = value_131 + 1.0
                                                    local_t2p_l1580_1909955480_13 = value_132
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Continue()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_108()
                                        else:
                                            pass
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                value_133 = local_t2p_l1578_7ac6d9586f_4.get()
                                _stmt_stack[-1].append(value_133)
                                if value_133 is None:
                                    raise PortableFault(1, None)
                                value_134 = value_133.get()
                                _stmt_stack[-1].append(value_134)
                                value_135 = local_t2p_l1581_2d87df055c_28
                                value_136 = value_134.capacity
                                try:
                                    value_134.cells.append(_Cell(value_135))
                                    value_137 = len(value_134.cells)
                                    value_134.capacity = value_136 if value_137 <= value_136 else max(value_137, max(1, value_136 * 2))
                                    if value_134.capacity != value_136:
                                        value_134.owner = object()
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
                                value_138 = local_t2p_l1580_1909955480_13
                                value_139 = value_138 + 1.0
                                local_t2p_l1580_1909955480_13 = value_139
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_reflectHas_166971____fda67664b9 = False
def fn_t2p_rt_core_ts_reflectHas_166971____fda67664b9(state, local_t2p_l2057_144e9cf091_0, local_t2p_l2058_19d22b17ee_1):
    "Generated function: fn_t2p_rt_core_ts_reflectHas_166971____fda67664b9"
    global _linked_fn_t2p_rt_core_ts_reflectHas_166971____fda67664b9, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_reflectHas_166971____fda67664b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_reflectHas_166971____fda67664b9 = True
    with state._heap.frame(state, (local_t2p_l2057_144e9cf091_0, local_t2p_l2058_19d22b17ee_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2058_19d22b17ee_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2059_8a28fed5bd_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2059_8a28fed5bd_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2059_8a28fed5bd_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 != 6
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.has called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_11)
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
                value_13 = local_t2p_l2059_8a28fed5bd_6
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2058_19d22b17ee_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47(state, value_15, value_22)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_24)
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

_linked_fn_t2p_rt_core_ts_proxyCreateWithTarget_177_53ecb207ea = False
def fn_t2p_rt_core_ts_proxyCreateWithTarget_177_53ecb207ea(state, local_t2p_l2177_1529e6bfb8_0, local_t2p_l2178_38b58ab1e0_1):
    "Generated function: fn_t2p_rt_core_ts_proxyCreateWithTarget_177_53ecb207ea"
    global _linked_fn_t2p_rt_core_ts_proxyCreateWithTarget_177_53ecb207ea, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_proxyCreateWithTarget_177_53ecb207ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_proxyCreateWithTarget_177_53ecb207ea = True
    with state._heap.frame(state, (local_t2p_l2177_1529e6bfb8_0, local_t2p_l2178_38b58ab1e0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2178_38b58ab1e0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_createProxy_176237____10f51ecc38(state, value_4)
                _stmt_stack[-1].append(value_5)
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

_linked_fn_t2p_rt_core_ts_t2p_top_185067____336daf7a48 = False
def fn_t2p_rt_core_ts_t2p_top_185067____336daf7a48(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185067____336daf7a48"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185067____336daf7a48, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185067____336daf7a48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_185067____336daf7a48 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_installRestrictedFunction_9a9a24b72e(state)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_185390____b20b2c6e79 = False
def fn_t2p_rt_core_ts_t2p_top_185390____b20b2c6e79(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185390____b20b2c6e79"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185390____b20b2c6e79, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185390____b20b2c6e79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_185390____b20b2c6e79 = True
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
                value_3 = _Cell("shift")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arrayShift_149891____13d4b988a1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arrayShift_149891____13d4b988a1, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arrayShift_149891____13d4b988a1), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_185807____1022abb769 = False
def fn_t2p_rt_core_ts_t2p_top_185807____1022abb769(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185807____1022abb769"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185807____1022abb769, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185807____1022abb769:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_185807____1022abb769 = True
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
                value_3 = _Cell("every")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayEvery_145971____82b017173a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayEvery_145971____82b017173a, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayEvery_145971____82b017173a), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_187175____0323ec832c = False
def fn_t2p_rt_core_ts_t2p_top_187175____0323ec832c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187175____0323ec832c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187175____0323ec832c, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187175____0323ec832c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_187175____0323ec832c = True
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
                value_3 = _Cell("padEnd")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_stringPadEnd_119923____1a2d9ae026(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_stringPadEnd_119923____1a2d9ae026, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_stringPadEnd_119923____1a2d9ae026), (state, ))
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

_linked_fn_t2p_rt_core_ts_setIteratorNext_193822____4e742771d0 = False
def fn_t2p_rt_core_ts_setIteratorNext_193822____4e742771d0(state, local_t2p_l2245_ae922251fc_0, local_t2p_l2246_14a87b5388_1):
    "Generated function: fn_t2p_rt_core_ts_setIteratorNext_193822____4e742771d0"
    global _linked_fn_t2p_rt_core_ts_setIteratorNext_193822____4e742771d0, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_setIteratorNext_193822____4e742771d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_setIteratorNext_193822____4e742771d0 = True
    with state._heap.frame(state, (local_t2p_l2245_ae922251fc_0, local_t2p_l2246_14a87b5388_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2245_ae922251fc_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("Set")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_builtinNext_190822____aa51696e34(state, value_5, value_6)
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

_linked_fn_t2p_rt_core_ts_collectionInitialize_2100_933044938f = False
def fn_t2p_rt_core_ts_collectionInitialize_2100_933044938f(state, local_t2p_l2358_8bcb59057d_0, local_t2p_l2359_55f99c0315_1, local_t2p_l2360_42eff40e7e_2):
    "Generated function: fn_t2p_rt_core_ts_collectionInitialize_2100_933044938f"
    global _linked_fn_t2p_rt_core_ts_collectionInitialize_2100_933044938f, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_collectionInitialize_2100_933044938f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_collectionInitialize_2100_933044938f = True
    with state._heap.frame(state, (local_t2p_l2358_8bcb59057d_0, local_t2p_l2359_55f99c0315_1, local_t2p_l2360_42eff40e7e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2359_55f99c0315_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(0.0)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2361_adc6937367_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2361_adc6937367_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2361_adc6937367_7
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 0
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l2361_adc6937367_7
                    value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                    value_15 = value_14 == 1
                    value_12 = value_15
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l2358_8bcb59057d_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        raise _Return(value_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l2360_42eff40e7e_2.get()
                if value_18:
                    value_19 = "add"
                else:
                    value_19 = "set"
                local_t2p_l2362_8e80d3f276_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l2358_8bcb59057d_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2362_8e80d3f276_19
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_23, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l2363_50fd08e87d_26 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l2363_50fd08e87d_26.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_30)
                value_32 = not (value_31)
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l2363_50fd08e87d_26.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_collectionAdderDiagnostic_4cba863b9a(state, value_35)
                        value_37 = "'" + value_36
                        value_38 = value_37 + "' returned for property '"
                        value_39 = local_t2p_l2362_8e80d3f276_19
                        value_40 = value_38 + value_39
                        value_41 = value_40 + "' of object '"
                        value_42 = local_t2p_l2358_8bcb59057d_0.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_73e301235121.fn_t2p_rt_core_ts_weakDiagnostic_203224____d2d8c75913(state, value_44)
                        value_46 = value_41 + value_45
                        value_47 = value_46 + "' is not a function"
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_48)
                        _stmt_stack[-1].append(value_49)
                        raise _Return(value_49)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l2361_adc6937367_7
                value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_collectionIteration_20755_2de1452fe4(state, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l2364_b0aa43fb22_53 = _roots.bind(_Cell(value_53))
            except (_Return, _Thrown) as _stmt_error:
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
                value_55 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_57 = local_t2p_l2364_b0aa43fb22_53.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(0.0)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_collectionNext_207997____91cd936762(state, value_59, value_60)
                            local_t2p_l2365_28709fb8c6_61 = value_61
                        except (_Return, _Thrown) as _stmt_error:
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
                            while True:
                                try:
                                    value_63 = local_t2p_l2365_28709fb8c6_61
                                    value_64 = value_63 >= 0.0
                                    value_65 = value_64
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_65:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_66 = local_t2p_l2364_b0aa43fb22_53.get()
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = _Cell(value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = local_t2p_l2365_28709fb8c6_61
                                            value_70 = _Cell(value_69)
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_68, value_70)
                                            _stmt_stack[-1].append(value_71)
                                            local_t2p_l2366_fa80a698da_71 = _roots.bind(_Cell(value_71))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_73 = local_t2p_l2360_42eff40e7e_2.get()
                                            if value_73:
                                                def value_74():
                                                    nonlocal local_t2p_l2362_8e80d3f276_19, local_t2p_l2365_28709fb8c6_61
                                                    with _roots.heap.statement_context:
                                                        value_75 = local_t2p_l2363_50fd08e87d_26.get()
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = _Cell(value_76)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = local_t2p_l2358_8bcb59057d_0.get()
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = _Cell(value_79)
                                                        _stmt_stack[-1].append(value_80)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_81 = local_t2p_l2366_fa80a698da_71.get()
                                                                value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                                                                value_83 = _Cell(value_82)
                                                                value_84 = _Vector([value_83], 1)
                                                                local_t2p_l2367_4ccd34bbf2_84 = _roots.bind(_Cell(value_84))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_86 = _roots.keep(local_t2p_l2367_4ccd34bbf2_84)
                                                            value_87 = value_86
                                                        value_88 = _Cell(value_87)
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_77, value_80, value_88)
                                                        _stmt_stack[-1].append(value_89)
                                                value_74()
                                            else:
                                                def value_90():
                                                    nonlocal local_t2p_l2362_8e80d3f276_19, local_t2p_l2365_28709fb8c6_61
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_91 = local_t2p_l2366_fa80a698da_71.get()
                                                            _stmt_stack[-1].append(value_91)
                                                            value_92 = _storage._read_tag_37f69ecb266d05(value_91, _roots.operands[-1])
                                                            value_93 = value_92 != 6
                                                            if value_93:
                                                                with _roots.heap.statement_context:
                                                                    value_94 = local_t2p_l2366_fa80a698da_71.get()
                                                                    _stmt_stack[-1].append(value_94)
                                                                    value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                                                                    _stmt_stack[-1].append(value_95)
                                                                    value_96 = _Cell(value_95)
                                                                    _stmt_stack[-1].append(value_96)
                                                                    value_97 = unit_73e301235121.fn_t2p_rt_core_ts_weakDiagnostic_203224____d2d8c75913(state, value_96)
                                                                    value_98 = "Iterator value " + value_97
                                                                    value_99 = value_98 + " is not an entry object"
                                                                    value_100 = _Cell(value_99)
                                                                    _stmt_stack[-1].append(value_100)
                                                                    value_101 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_100)
                                                                    _stmt_stack[-1].append(value_101)
                                                                    raise _Return(value_101)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_102 = local_t2p_l2366_fa80a698da_71.get()
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = _storage._copy_37f69ecb266d05(value_102, False)
                                                            _stmt_stack[-1].append(value_103)
                                                            value_104 = _Cell(value_103)
                                                            _stmt_stack[-1].append(value_104)
                                                            value_105 = _Cell("0")
                                                            _stmt_stack[-1].append(value_105)
                                                            value_106 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_104, value_105)
                                                            _stmt_stack[-1].append(value_106)
                                                            local_t2p_l2368_391cf6e2d5_106 = value_106
                                                            _roots.scopes[-1].append(local_t2p_l2368_391cf6e2d5_106)
                                                        with _roots.heap.statement_context:
                                                            value_108 = local_t2p_l2366_fa80a698da_71.get()
                                                            _stmt_stack[-1].append(value_108)
                                                            value_109 = _storage._copy_37f69ecb266d05(value_108, False)
                                                            _stmt_stack[-1].append(value_109)
                                                            value_110 = _Cell(value_109)
                                                            _stmt_stack[-1].append(value_110)
                                                            value_111 = _Cell("1")
                                                            _stmt_stack[-1].append(value_111)
                                                            value_112 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_110, value_111)
                                                            _stmt_stack[-1].append(value_112)
                                                            local_t2p_l2369_25b630f2fa_112 = value_112
                                                            _roots.scopes[-1].append(local_t2p_l2369_25b630f2fa_112)
                                                        with _roots.heap.statement_context:
                                                            value_114 = local_t2p_l2363_50fd08e87d_26.get()
                                                            _stmt_stack[-1].append(value_114)
                                                            value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                                                            _stmt_stack[-1].append(value_115)
                                                            value_116 = _Cell(value_115)
                                                            _stmt_stack[-1].append(value_116)
                                                            value_117 = local_t2p_l2358_8bcb59057d_0.get()
                                                            _stmt_stack[-1].append(value_117)
                                                            value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                                                            _stmt_stack[-1].append(value_118)
                                                            value_119 = _Cell(value_118)
                                                            _stmt_stack[-1].append(value_119)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_120 = local_t2p_l2368_391cf6e2d5_106
                                                                    value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                                                                    value_122 = _Cell(value_121)
                                                                    value_123 = local_t2p_l2369_25b630f2fa_112
                                                                    value_124 = _storage._copy_37f69ecb266d05(value_123, False)
                                                                    value_125 = _Cell(value_124)
                                                                    value_126 = _Vector([value_122, value_125], 2)
                                                                    local_t2p_l2370_461196f39a_126 = _roots.bind(_Cell(value_126))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_128 = _roots.keep(local_t2p_l2370_461196f39a_126)
                                                                value_129 = value_128
                                                            value_130 = _Cell(value_129)
                                                            _stmt_stack[-1].append(value_130)
                                                            value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_116, value_119, value_130)
                                                            _stmt_stack[-1].append(value_131)
                                                value_90()
                                        _stmt_stack.append([])
                                        try:
                                            value_132 = local_t2p_l2364_b0aa43fb22_53.get()
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = _Cell(value_133)
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = local_t2p_l2365_28709fb8c6_61
                                            value_136 = value_135 + 1.0
                                            value_137 = _Cell(value_136)
                                            _stmt_stack[-1].append(value_137)
                                            value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_collectionNext_207997____91cd936762(state, value_134, value_137)
                                            local_t2p_l2365_28709fb8c6_61 = value_138
                                        except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_56:
                        if value_56.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l2371_133c64f571_138 = _roots.bind(_Cell(value_56.value))
                                _stmt_stack.append([])
                                try:
                                    value_140 = None
                                    try:
                                        try:
                                            def value_142():
                                                nonlocal local_t2p_l2362_8e80d3f276_19
                                                _stmt_stack.append([])
                                                try:
                                                    value_143 = local_t2p_l2364_b0aa43fb22_53.get()
                                                    _stmt_stack[-1].append(value_143)
                                                    value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = _Cell(value_144)
                                                    _stmt_stack[-1].append(value_145)
                                                    value_146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_145)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_142()
                                        except _Thrown as value_141:
                                            if value_141.type_key == "_exception_37f69ecb266d05":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l2372_3a7d05a3f5_146 = _roots.bind(_Cell(value_141.value))
                                            else:
                                                raise
                                    except BaseException as value_141:
                                        value_140 = value_141
                                    if not isinstance(value_140, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_140):
                                                pass
                                        except BaseException as value_141:
                                            value_140 = value_141
                                    if value_140 is not None:
                                        raise value_140
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_148 = local_t2p_l2371_133c64f571_138.get()
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _storage._copy_37f69ecb266d05(value_148, False)
                                    _stmt_stack[-1].append(value_149)
                                    raise _Thrown("_exception_37f69ecb266d05", value_149, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_56:
                    value_55 = value_56
                if not isinstance(value_55, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_55):
                            pass
                    except BaseException as value_56:
                        value_55 = value_56
                if value_55 is not None:
                    raise value_55
            _stmt_stack.append([])
            try:
                value_150 = local_t2p_l2358_8bcb59057d_0.get()
                _stmt_stack[-1].append(value_150)
                value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                _stmt_stack[-1].append(value_151)
                raise _Return(value_151)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_newEntries_213671____3b9fe190a4 = False
def fn_t2p_rt_core_ts_newEntries_213671____3b9fe190a4(state):
    "Generated function: fn_t2p_rt_core_ts_newEntries_213671____3b9fe190a4"
    global _linked_fn_t2p_rt_core_ts_newEntries_213671____3b9fe190a4, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_newEntries_213671____3b9fe190a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_newEntries_213671____3b9fe190a4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = _Vector([], 0)
                                local_t2p_l2389_f3d10a2b0c_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l2389_f3d10a2b0c_1)
                            value_4 = value_3
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l2390_aae3da418d_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l2390_aae3da418d_5)
                            value_8 = value_7
                        with _roots.heap.scope_context:
                            try:
                                value_9 = _Vector([], 0)
                                local_t2p_l2391_aae9182ef0_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_11 = _roots.keep(local_t2p_l2391_aae9182ef0_9)
                            value_12 = value_11
                        value_13 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_11580____7c46eda274(value_4, value_8, value_12, 0.0))
                        local_t2p_l2392_573713d5e5_13 = _roots.bind(_Cell(value_13))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l2392_573713d5e5_13)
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

_linked_fn_t2p_rt_core_ts_mapClear_216674____b451c89b5f = False
def fn_t2p_rt_core_ts_mapClear_216674____b451c89b5f(state, local_t2p_l2428_80b17c7690_0, local_t2p_l2429_f0a598bf9f_1):
    "Generated function: fn_t2p_rt_core_ts_mapClear_216674____b451c89b5f"
    global _linked_fn_t2p_rt_core_ts_mapClear_216674____b451c89b5f, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_mapClear_216674____b451c89b5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_mapClear_216674____b451c89b5f = True
    with state._heap.frame(state, (local_t2p_l2428_80b17c7690_0, local_t2p_l2429_f0a598bf9f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2428_80b17c7690_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("clear")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_mapData_214148____46e846afd2(state, value_5, value_6)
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

_linked_fn_t2p_rt_core_ts_jsForInNext_225572____5f7225dcd0 = False
def fn_t2p_rt_core_ts_jsForInNext_225572____5f7225dcd0(state, local_t2p_l2510_bf52f78d02_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsForInNext_225572____5f7225dcd0"
    global _linked_fn_t2p_rt_core_ts_jsForInNext_225572____5f7225dcd0, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsForInNext_225572____5f7225dcd0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsForInNext_225572____5f7225dcd0 = True
    with state._heap.frame(state, (local_t2p_l2510_bf52f78d02_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l2510_bf52f78d02_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l2510_bf52f78d02_0.get()
                            if value_5.tag != 6:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_798546d244897c(value_8, False)
                            local_t2p_l2511_967afc32c6_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l2511_967afc32c6_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_11 = local_t2p_l2511_967afc32c6_9
                            value_13 = _storage._read_tag_798546d244897c(value_11, _stmt_stack[-1])
                            value_14 = value_13 == 28
                            if value_14:
                                with _roots.heap.scope_context:
                                    try:
                                        value_15 = local_t2p_l2511_967afc32c6_9
                                        if value_15.tag != 28:
                                            raise PortableFault(1, None)
                                        value_16 = value_15.cells[0].get()
                                        local_t2p_l2512_7a89aa214d_16 = _roots.bind(_Cell(value_16))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_18 = local_t2p_l2512_7a89aa214d_16.get()
                                                if value_18 is None:
                                                    raise PortableFault(1, None)
                                                value_19 = value_18.get()
                                                value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                                                value_21 = local_t2p_l2512_7a89aa214d_16.get()
                                                if value_21 is None:
                                                    raise PortableFault(1, None)
                                                value_22 = value_21.get()
                                                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                                                if value_23 is None:
                                                    raise PortableFault(1, None)
                                                value_24 = value_23.get()
                                                value_25 = len(value_24.cells)
                                                value_26 = int(value_25) & ((1 << 64) - 1)
                                                value_27 = float(value_26)
                                                value_28 = value_20 < value_27
                                                value_29 = value_28
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_29:
                                                break
                                            try:
                                                def value_30():
                                                    try:
                                                        value_31 = local_t2p_l2512_7a89aa214d_16.get()
                                                        if value_31 is None:
                                                            raise PortableFault(1, None)
                                                        value_32 = value_31.get()
                                                        value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                                                        if value_33 is None:
                                                            raise PortableFault(1, None)
                                                        value_34 = value_33.get()
                                                        value_35 = local_t2p_l2512_7a89aa214d_16.get()
                                                        if value_35 is None:
                                                            raise PortableFault(1, None)
                                                        value_36 = value_35.get()
                                                        value_37 = (value_36._fields[2].get() if value_36._addressed & (1 << 2) else value_36._fields[2])
                                                        value_38 = value_37
                                                        if math.isnan(value_38):
                                                            value_38 = 0
                                                        elif math.isinf(value_38):
                                                            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                                        else:
                                                            value_38 = int(value_38)
                                                        value_39 = int(value_38) & ((1 << 64) - 1)
                                                        if value_39 < 0 or value_39 >= len(value_34.cells):
                                                            raise PortableFault(1, None)
                                                        value_40 = value_34.cells[value_39].get()
                                                        local_t2p_l2513_fb6ed2aafc_40 = value_40
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_42 = None
                                                        try:
                                                            value_44 = local_t2p_l2512_7a89aa214d_16.get()
                                                            if value_44 is None:
                                                                raise PortableFault(1, None)
                                                            value_45 = value_44.get()
                                                            value_43 = value_45
                                                        except PortableFault as value_46:
                                                            value_42 = value_46
                                                            value_43 = None
                                                        value_47 = local_t2p_l2512_7a89aa214d_16.get()
                                                        if value_47 is None:
                                                            raise PortableFault(1, None)
                                                        value_48 = value_47.get()
                                                        value_49 = (value_48._fields[2].get() if value_48._addressed & (1 << 2) else value_48._fields[2])
                                                        value_50 = value_49 + 1.0
                                                        if value_42 is not None:
                                                            raise value_42
                                                        value_43._cell(2).value = value_50
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_51 = local_t2p_l2512_7a89aa214d_16.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        if value_51 is None:
                                                            raise PortableFault(1, None)
                                                        value_52 = value_51.get()
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = _Cell(value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = local_t2p_l2513_fb6ed2aafc_40
                                                        value_57 = _Cell(value_56)
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_enumerationPresent_225318_10fafcce7f(state, value_55, value_57)
                                                        if value_58:
                                                            with _roots.heap.statement_context:
                                                                value_59 = None
                                                                try:
                                                                    value_61 = local_t2p_l2512_7a89aa214d_16.get()
                                                                    _stmt_stack[-1].append(value_61)
                                                                    if value_61 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_62 = value_61.get()
                                                                    _stmt_stack[-1].append(value_62)
                                                                    value_60 = value_62
                                                                except PortableFault as value_63:
                                                                    value_59 = value_63
                                                                    value_60 = None
                                                                value_64 = local_t2p_l2513_fb6ed2aafc_40
                                                                value_65 = _Cell(value_64)
                                                                _stmt_stack[-1].append(value_65)
                                                                value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_65)
                                                                _stmt_stack[-1].append(value_66)
                                                                if value_59 is not None:
                                                                    raise value_59
                                                                value_60._cell(3).value = _storage._store_37f69ecb266d05(value_60._cell(3).value, value_66)
                                                            with _roots.heap.statement_context:
                                                                raise _Return(True)
                                                        else:
                                                            pass
                                                value_30()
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
                                        value_67 = None
                                        try:
                                            value_69 = local_t2p_l2512_7a89aa214d_16.get()
                                            _stmt_stack[-1].append(value_69)
                                            if value_69 is None:
                                                raise PortableFault(1, None)
                                            value_70 = value_69.get()
                                            _stmt_stack[-1].append(value_70)
                                            value_68 = value_70
                                        except PortableFault as value_71:
                                            value_67 = value_71
                                            value_68 = None
                                        value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _stmt_stack[-1].append(value_72)
                                        if value_67 is not None:
                                            raise value_67
                                        value_68._cell(3).value = _storage._store_37f69ecb266d05(value_68._cell(3).value, value_72)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_73 = _Cell("t2p: invalid private for-in state")
                _stmt_stack[-1].append(value_73)
                value_74 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_73)
                _stmt_stack[-1].append(value_74)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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

_linked_fn_t2p_rt_core_ts_objectHasOwnProperty_2329_c456f5e47e = False
def fn_t2p_rt_core_ts_objectHasOwnProperty_2329_c456f5e47e(state, local_t2p_l2588_fa62c119a8_0, local_t2p_l2589_df2f43f6e6_1):
    "Generated function: fn_t2p_rt_core_ts_objectHasOwnProperty_2329_c456f5e47e"
    global _linked_fn_t2p_rt_core_ts_objectHasOwnProperty_2329_c456f5e47e, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectHasOwnProperty_2329_c456f5e47e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectHasOwnProperty_2329_c456f5e47e = True
    with state._heap.frame(state, (local_t2p_l2588_fa62c119a8_0, local_t2p_l2589_df2f43f6e6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2589_df2f43f6e6_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2590_bb4a26d32c_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2590_bb4a26d32c_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2588_fa62c119a8_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2590_bb4a26d32c_8
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasOwnPropertyKey_23172_29c82bd76c(state, value_12, value_15)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_17)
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

_linked_fn_t2p_rt_core_ts_prototypeArgumentFault_23_5e2de29fd0 = False
def fn_t2p_rt_core_ts_prototypeArgumentFault_23_5e2de29fd0(state, local_t2p_l2622_3b5bba7ef5_0):
    "Generated function: fn_t2p_rt_core_ts_prototypeArgumentFault_23_5e2de29fd0"
    global _linked_fn_t2p_rt_core_ts_prototypeArgumentFault_23_5e2de29fd0, unit_ac2a4879f67a, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_prototypeArgumentFault_23_5e2de29fd0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_prototypeArgumentFault_23_5e2de29fd0 = True
    with state._heap.frame(state, (local_t2p_l2622_3b5bba7ef5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2622_3b5bba7ef5_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 5
                if value_4:
                    value_6 = local_t2p_l2622_3b5bba7ef5_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 5:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    if value_9:
                        value_11 = local_t2p_l2622_3b5bba7ef5_0.get()
                        _stmt_stack[-1].append(value_11)
                        if value_11.tag != 5:
                            raise PortableFault(1, None)
                        value_12 = value_11._read(0)
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                        value_10 = value_14
                    else:
                        value_10 = ""
                    value_15 = "Symbol(" + value_10
                    value_16 = value_15 + ")"
                    value_5 = value_16
                else:
                    value_17 = local_t2p_l2622_3b5bba7ef5_0.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_19)
                    value_5 = value_20
                local_t2p_l2623_4d66d539eb_20 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l2623_4d66d539eb_20
                value_23 = "Object prototype may only be an Object or null: " + value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_24)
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

_linked_fn_t2p_rt_core_ts_objectDefineProperty_2406_3773c732b0 = False
def fn_t2p_rt_core_ts_objectDefineProperty_2406_3773c732b0(state, local_t2p_l2641_2af6a898cf_0, local_t2p_l2642_8807389f7f_1):
    "Generated function: fn_t2p_rt_core_ts_objectDefineProperty_2406_3773c732b0"
    global _linked_fn_t2p_rt_core_ts_objectDefineProperty_2406_3773c732b0, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_objectDefineProperty_2406_3773c732b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_objectDefineProperty_2406_3773c732b0 = True
    with state._heap.frame(state, (local_t2p_l2641_2af6a898cf_0, local_t2p_l2642_8807389f7f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2642_8807389f7f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2643_b630276fe1_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2643_b630276fe1_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2643_b630276fe1_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 != 6
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Object.defineProperty called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_11)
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
                value_13 = local_t2p_l2642_8807389f7f_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2644_0ead6f4b59_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2644_0ead6f4b59_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2642_8807389f7f_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(2.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_normalizedDescriptor_1608_ff40170993(state, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l2645_da16324bab_25 = value_25
                _roots.scopes[-1].append(local_t2p_l2645_da16324bab_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l2645_da16324bab_25
                value_28 = _storage._read_tag_37f69ecb266d05(value_27, _roots.operands[-1])
                value_29 = value_28 != 6
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("Property description must be an object")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_30)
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
                value_32 = local_t2p_l2645_da16324bab_25
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("enumerable")
                _stmt_stack[-1].append(value_35)
                value_36 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_34, value_35)
                local_t2p_l2646_8ecc23b773_36 = value_36
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l2646_8ecc23b773_36
                if value_38:
                    value_40 = local_t2p_l2645_da16324bab_25
                    value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = _Cell("enumerable")
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_42, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_45)
                    value_39 = value_46
                else:
                    value_39 = False
                local_t2p_l2647_a934dd05c8_46 = value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l2645_da16324bab_25
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("configurable")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_50, value_51)
                local_t2p_l2648_5156f2e91c_52 = value_52
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l2648_5156f2e91c_52
                if value_54:
                    value_56 = local_t2p_l2645_da16324bab_25
                    value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                    _stmt_stack[-1].append(value_57)
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = _Cell("configurable")
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_58, value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_61)
                    value_55 = value_62
                else:
                    value_55 = False
                local_t2p_l2649_3240fbff18_62 = value_55
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l2645_da16324bab_25
                value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("value")
                _stmt_stack[-1].append(value_67)
                value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_66, value_67)
                local_t2p_l2650_281953fed8_68 = value_68
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l2650_281953fed8_68
                if value_70:
                    value_72 = local_t2p_l2645_da16324bab_25
                    value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                    _stmt_stack[-1].append(value_73)
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = _Cell("value")
                    _stmt_stack[-1].append(value_75)
                    value_76 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_74, value_75)
                    _stmt_stack[-1].append(value_76)
                    value_71 = value_76
                else:
                    value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _stmt_stack[-1].append(value_77)
                    value_71 = value_77
                local_t2p_l2651_f2b469e316_77 = value_71
                _roots.scopes[-1].append(local_t2p_l2651_f2b469e316_77)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l2645_da16324bab_25
                value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("writable")
                _stmt_stack[-1].append(value_82)
                value_83 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_81, value_82)
                local_t2p_l2652_4b7793be90_83 = value_83
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = local_t2p_l2652_4b7793be90_83
                if value_85:
                    value_87 = local_t2p_l2645_da16324bab_25
                    value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                    _stmt_stack[-1].append(value_88)
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = _Cell("writable")
                    _stmt_stack[-1].append(value_90)
                    value_91 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_89, value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_92)
                    value_86 = value_93
                else:
                    value_86 = False
                local_t2p_l2653_ba879553c1_93 = value_86
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = local_t2p_l2645_da16324bab_25
                value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell("get")
                _stmt_stack[-1].append(value_98)
                value_99 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_97, value_98)
                local_t2p_l2654_20bcddf4ad_99 = value_99
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_101 = local_t2p_l2654_20bcddf4ad_99
                if value_101:
                    value_103 = local_t2p_l2645_da16324bab_25
                    value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                    _stmt_stack[-1].append(value_104)
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = _Cell("get")
                    _stmt_stack[-1].append(value_106)
                    value_107 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_105, value_106)
                    _stmt_stack[-1].append(value_107)
                    value_102 = value_107
                else:
                    value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _stmt_stack[-1].append(value_108)
                    value_102 = value_108
                local_t2p_l2655_b827e3bef0_108 = value_102
                _roots.scopes[-1].append(local_t2p_l2655_b827e3bef0_108)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_110 = local_t2p_l2654_20bcddf4ad_99
                value_111 = value_110
                if value_110:
                    value_112 = local_t2p_l2655_b827e3bef0_108
                    value_113 = _storage._read_tag_37f69ecb266d05(value_112, _roots.operands[-1])
                    value_114 = value_113 != 0
                    value_111 = value_114
                value_115 = value_111
                if value_111:
                    value_116 = local_t2p_l2655_b827e3bef0_108
                    value_117 = _storage._copy_37f69ecb266d05(value_116, False)
                    _stmt_stack[-1].append(value_117)
                    value_118 = _Cell(value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_118)
                    value_120 = not (value_119)
                    value_115 = value_120
                if value_115:
                    _stmt_stack.append([])
                    try:
                        value_121 = _Cell("Getter must be a function")
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_121)
                        _stmt_stack[-1].append(value_122)
                        _roots.operands[0].append(value_122)
                        return value_122
                    except (_Return, _Thrown) as _stmt_error:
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
                value_123 = local_t2p_l2645_da16324bab_25
                value_124 = _storage._copy_37f69ecb266d05(value_123, False)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell("set")
                _stmt_stack[-1].append(value_126)
                value_127 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_125, value_126)
                local_t2p_l2656_ad7650555a_127 = value_127
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_129 = local_t2p_l2656_ad7650555a_127
                if value_129:
                    value_131 = local_t2p_l2645_da16324bab_25
                    value_132 = _storage._copy_37f69ecb266d05(value_131, False)
                    _stmt_stack[-1].append(value_132)
                    value_133 = _Cell(value_132)
                    _stmt_stack[-1].append(value_133)
                    value_134 = _Cell("set")
                    _stmt_stack[-1].append(value_134)
                    value_135 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_133, value_134)
                    _stmt_stack[-1].append(value_135)
                    value_130 = value_135
                else:
                    value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _stmt_stack[-1].append(value_136)
                    value_130 = value_136
                local_t2p_l2657_81f0b54e1b_136 = value_130
                _roots.scopes[-1].append(local_t2p_l2657_81f0b54e1b_136)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_138 = local_t2p_l2656_ad7650555a_127
                value_139 = value_138
                if value_138:
                    value_140 = local_t2p_l2657_81f0b54e1b_136
                    value_141 = _storage._read_tag_37f69ecb266d05(value_140, _roots.operands[-1])
                    value_142 = value_141 != 0
                    value_139 = value_142
                value_143 = value_139
                if value_139:
                    value_144 = local_t2p_l2657_81f0b54e1b_136
                    value_145 = _storage._copy_37f69ecb266d05(value_144, False)
                    _stmt_stack[-1].append(value_145)
                    value_146 = _Cell(value_145)
                    _stmt_stack[-1].append(value_146)
                    value_147 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_146)
                    value_148 = not (value_147)
                    value_143 = value_148
                if value_143:
                    _stmt_stack.append([])
                    try:
                        value_149 = _Cell("Setter must be a function")
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_149)
                        _stmt_stack[-1].append(value_150)
                        _roots.operands[0].append(value_150)
                        return value_150
                    except (_Return, _Thrown) as _stmt_error:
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
                value_151 = local_t2p_l2654_20bcddf4ad_99
                value_152 = value_151
                if not value_151:
                    value_153 = local_t2p_l2656_ad7650555a_127
                    value_152 = value_153
                local_t2p_l2658_93bafbe743_153 = value_152
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_155 = local_t2p_l2650_281953fed8_68
                value_156 = value_155
                if not value_155:
                    value_157 = local_t2p_l2652_4b7793be90_83
                    value_156 = value_157
                local_t2p_l2659_61be9619bc_157 = value_156
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_159 = local_t2p_l2658_93bafbe743_153
                value_160 = value_159
                if value_159:
                    value_161 = local_t2p_l2659_61be9619bc_157
                    value_160 = value_161
                if value_160:
                    _stmt_stack.append([])
                    try:
                        value_162 = _Cell("Invalid property descriptor. Cannot both specify accessors and a value or writable attribute, #<Object>")
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_162)
                        _stmt_stack[-1].append(value_163)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_164 = local_t2p_l2643_b630276fe1_6
                if value_164.tag != 6:
                    raise PortableFault(1, None)
                value_165 = value_164._read(0)
                if value_165 is None:
                    raise PortableFault(1, None)
                value_166 = value_165.get()
                value_167 = (value_166._fields[5].get() if value_166._addressed & (1 << 5) else value_166._fields[5])
                value_168 = _storage._copy_798546d244897c(value_167, False)
                local_t2p_l2660_ddefda8e71_168 = value_168
                _roots.scopes[-1].append(local_t2p_l2660_ddefda8e71_168)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_170 = local_t2p_l2660_ddefda8e71_168
                value_172 = _storage._read_tag_798546d244897c(value_170, _stmt_stack[-1])
                value_173 = value_172 == 1
                if value_173:
                    _stmt_stack.append([])
                    try:
                        value_174 = local_t2p_l2641_2af6a898cf_0.get()
                        _stmt_stack[-1].append(value_174)
                        value_175 = _storage._copy_37f69ecb266d05(value_174, False)
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_177 = local_t2p_l2643_b630276fe1_6
                                value_178 = _storage._copy_37f69ecb266d05(value_177, False)
                                _stmt_stack[-1].append(value_178)
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell("defineProperty")
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_8bbb157562b1.fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753(state, value_179, value_180)
                                _stmt_stack[-1].append(value_181)
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = local_t2p_l2644_0ead6f4b59_18
                                value_184 = _storage._copy_37f69ecb266d05(value_183, False)
                                _stmt_stack[-1].append(value_184)
                                value_185 = _Cell(value_184)
                                _stmt_stack[-1].append(value_185)
                                value_186 = local_t2p_l2645_da16324bab_25
                                value_187 = _storage._copy_37f69ecb266d05(value_186, False)
                                _stmt_stack[-1].append(value_187)
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = _roots.keep(_Vector([value_182, value_185, value_188], 3))
                                local_t2p_l2661_654e6cf3ca_189 = _roots.bind(_Cell(value_189))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_191 = _roots.keep(local_t2p_l2661_654e6cf3ca_189)
                            value_192 = value_191
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = fn_t2p_rt_core_ts_objectDefineProperty_2406_3773c732b0(state, value_176, value_193)
                        _stmt_stack[-1].append(value_194)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_195 = local_t2p_l2643_b630276fe1_6
                        value_196 = _storage._copy_37f69ecb266d05(value_195, False)
                        _roots.operands[0].append(value_196)
                        return value_196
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
                value_197 = local_t2p_l2660_ddefda8e71_168
                value_199 = _storage._read_tag_798546d244897c(value_197, _stmt_stack[-1])
                value_200 = value_199 == 34
                value_201 = value_200
                if value_200:
                    value_202 = local_t2p_l2644_0ead6f4b59_18
                    value_203 = _storage._read_tag_37f69ecb266d05(value_202, _roots.operands[-1])
                    value_204 = value_203 == 4
                    value_201 = value_204
                if value_201:
                    _stmt_stack.append([])
                    try:
                        value_205 = local_t2p_l2658_93bafbe743_153
                        value_206 = value_205
                        if not value_205:
                            value_207 = local_t2p_l2650_281953fed8_68
                            value_208 = not (value_207)
                            value_206 = value_208
                        if value_206:
                            _stmt_stack.append([])
                            try:
                                value_209 = _Cell("t2p: Window named-property descriptor needs its document protocol")
                                _stmt_stack[-1].append(value_209)
                                value_210 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_209)
                                _stmt_stack[-1].append(value_210)
                                _roots.operands[0].append(value_210)
                                return value_210
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_211 = local_t2p_l2644_0ead6f4b59_18
                        if value_211.tag != 4:
                            raise PortableFault(1, None)
                        value_212 = value_211._read(0)
                        value_213 = "Failed to set a named property '" + value_212
                        value_214 = value_213 + "' on 'WindowProperties': Named property setter is not supported."
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_215)
                        _stmt_stack[-1].append(value_216)
                        _roots.operands[0].append(value_216)
                        return value_216
                    except (_Return, _Thrown) as _stmt_error:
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
                value_217 = local_t2p_l2660_ddefda8e71_168
                value_219 = _storage._read_tag_798546d244897c(value_217, _stmt_stack[-1])
                value_220 = value_219 == 16
                if value_220:
                    _stmt_stack.append([])
                    try:
                        value_221 = local_t2p_l2660_ddefda8e71_168
                        if value_221.tag != 16:
                            raise PortableFault(1, None)
                        value_222 = value_221.cells[4].get()
                        _stmt_stack[-1].append(value_222)
                        value_223 = local_t2p_l2644_0ead6f4b59_18
                        value_224 = _storage._copy_37f69ecb266d05(value_223, False)
                        _stmt_stack[-1].append(value_224)
                        value_225 = local_t2p_l2651_f2b469e316_77
                        value_226 = _storage._copy_37f69ecb266d05(value_225, False)
                        _stmt_stack[-1].append(value_226)
                        value_227 = local_t2p_l2650_281953fed8_68
                        value_228 = value_227
                        if value_227:
                            value_229 = local_t2p_l2653_ba879553c1_93
                            value_228 = value_229
                        value_230 = value_228
                        if value_228:
                            value_231 = local_t2p_l2647_a934dd05c8_46
                            value_230 = value_231
                        value_232 = value_230
                        if value_230:
                            value_233 = local_t2p_l2649_3240fbff18_62
                            value_232 = value_233
                        value_234 = local_t2p_l2658_93bafbe743_153
                        if value_222 is None:
                            raise PortableFault(1, None)
                        value_235 = value_222.invoke(value_224, value_226, value_232, value_234)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_236 = local_t2p_l2643_b630276fe1_6
                        value_237 = _storage._copy_37f69ecb266d05(value_236, False)
                        _roots.operands[0].append(value_237)
                        return value_237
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
                value_238 = local_t2p_l2660_ddefda8e71_168
                value_240 = _storage._read_tag_798546d244897c(value_238, _stmt_stack[-1])
                value_241 = value_240 == 30
                value_242 = value_241
                if value_241:
                    value_243 = local_t2p_l2644_0ead6f4b59_18
                    value_244 = _storage._read_tag_37f69ecb266d05(value_243, _roots.operands[-1])
                    value_245 = value_244 == 4
                    value_242 = value_245
                if value_242:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_246 = local_t2p_l2660_ddefda8e71_168
                            if value_246.tag != 30:
                                raise PortableFault(1, None)
                            value_247 = value_246.cells[0].get()
                            _stmt_stack[-1].append(value_247)
                            value_248 = _Cell(value_247)
                            _stmt_stack[-1].append(value_248)
                            value_249 = local_t2p_l2644_0ead6f4b59_18
                            if value_249.tag != 4:
                                raise PortableFault(1, None)
                            value_250 = value_249._read(0)
                            value_251 = _Cell(value_250)
                            _stmt_stack[-1].append(value_251)
                            value_252 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceIndex_16678____db11a43ba0(state, value_248, value_251)
                            local_t2p_l2662_8ee177aea1_252 = value_252
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_254 = local_t2p_l2662_8ee177aea1_252
                            value_255 = value_254 < 0.0
                            if value_255:
                                _stmt_stack.append([])
                                try:
                                    value_256 = local_t2p_l2644_0ead6f4b59_18
                                    value_257 = _storage._copy_37f69ecb266d05(value_256, False)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = _Cell(value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_258)
                                    value_260 = "Cannot redefine property: " + value_259
                                    value_261 = value_260 + ""
                                    value_262 = _Cell(value_261)
                                    _stmt_stack[-1].append(value_262)
                                    value_263 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_262)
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
                        _stmt_stack.append([])
                        try:
                            value_264 = local_t2p_l2660_ddefda8e71_168
                            if value_264.tag != 30:
                                raise PortableFault(1, None)
                            value_265 = value_264.cells[0].get()
                            _stmt_stack[-1].append(value_265)
                            if value_265 is None:
                                raise PortableFault(1, None)
                            value_266 = value_265.get()
                            _stmt_stack[-1].append(value_266)
                            value_267 = local_t2p_l2662_8ee177aea1_252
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
                            _stmt_stack[-1].append(value_270)
                            value_271 = _Cell(value_270)
                            _stmt_stack[-1].append(value_271)
                            value_272 = _Cell(True)
                            _stmt_stack[-1].append(value_272)
                            value_273 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_namespaceValue_16854____c7179fa7fd(state, value_271, value_272)
                            _stmt_stack[-1].append(value_273)
                            local_t2p_l2663_5073f6205c_273 = value_273
                            _roots.scopes[-1].append(local_t2p_l2663_5073f6205c_273)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_275 = local_t2p_l2648_5156f2e91c_52
                            value_276 = value_275
                            if value_275:
                                value_277 = local_t2p_l2649_3240fbff18_62
                                value_276 = value_277
                            value_278 = value_276
                            if not value_276:
                                value_279 = local_t2p_l2646_8ecc23b773_36
                                value_280 = value_279
                                if value_279:
                                    value_281 = local_t2p_l2647_a934dd05c8_46
                                    value_282 = not (value_281)
                                    value_280 = value_282
                                value_278 = value_280
                            value_283 = value_278
                            if not value_278:
                                value_284 = local_t2p_l2658_93bafbe743_153
                                value_283 = value_284
                            value_285 = value_283
                            if not value_283:
                                value_286 = local_t2p_l2652_4b7793be90_83
                                value_287 = value_286
                                if value_286:
                                    value_288 = local_t2p_l2653_ba879553c1_93
                                    value_289 = not (value_288)
                                    value_287 = value_289
                                value_285 = value_287
                            value_290 = value_285
                            if not value_285:
                                value_291 = local_t2p_l2650_281953fed8_68
                                value_292 = value_291
                                if value_291:
                                    value_293 = local_t2p_l2663_5073f6205c_273
                                    value_294 = _storage._copy_37f69ecb266d05(value_293, False)
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = _Cell(value_294)
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = local_t2p_l2651_f2b469e316_77
                                    value_297 = _storage._copy_37f69ecb266d05(value_296, False)
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = _Cell(value_297)
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_295, value_298)
                                    value_300 = not (value_299)
                                    value_292 = value_300
                                value_290 = value_292
                            if value_290:
                                _stmt_stack.append([])
                                try:
                                    value_301 = local_t2p_l2644_0ead6f4b59_18
                                    value_302 = _storage._copy_37f69ecb266d05(value_301, False)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = _Cell(value_302)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_303)
                                    value_305 = "Cannot redefine property: " + value_304
                                    value_306 = value_305 + ""
                                    value_307 = _Cell(value_306)
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_307)
                                    _stmt_stack[-1].append(value_308)
                                    _roots.operands[0].append(value_308)
                                    return value_308
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_309 = local_t2p_l2643_b630276fe1_6
                            value_310 = _storage._copy_37f69ecb266d05(value_309, False)
                            _roots.operands[0].append(value_310)
                            return value_310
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
                value_311 = local_t2p_l2660_ddefda8e71_168
                value_313 = _storage._read_tag_798546d244897c(value_311, _stmt_stack[-1])
                value_314 = value_313 == 3
                value_315 = value_314
                if value_314:
                    value_316 = local_t2p_l2644_0ead6f4b59_18
                    value_317 = _storage._copy_37f69ecb266d05(value_316, False)
                    _stmt_stack[-1].append(value_317)
                    value_318 = _Cell(value_317)
                    _stmt_stack[-1].append(value_318)
                    value_319 = _Cell("length")
                    _stmt_stack[-1].append(value_319)
                    value_320 = unit_73e301235121.fn_t2p_rt_core_ts_jsKeyIs_88715____70b4387257(state, value_318, value_319)
                    value_315 = value_320
                if value_315:
                    _stmt_stack.append([])
                    try:
                        value_321 = local_t2p_l2643_b630276fe1_6
                        value_322 = _storage._copy_37f69ecb266d05(value_321, False)
                        _stmt_stack[-1].append(value_322)
                        value_323 = _Cell(value_322)
                        _stmt_stack[-1].append(value_323)
                        value_324 = local_t2p_l2650_281953fed8_68
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = local_t2p_l2651_f2b469e316_77
                        value_327 = _storage._copy_37f69ecb266d05(value_326, False)
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = local_t2p_l2652_4b7793be90_83
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = local_t2p_l2653_ba879553c1_93
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = local_t2p_l2647_a934dd05c8_46
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = local_t2p_l2649_3240fbff18_62
                        value_336 = _Cell(value_335)
                        _stmt_stack[-1].append(value_336)
                        value_337 = local_t2p_l2658_93bafbe743_153
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayDefineLength_49755___126691a9c7(state, value_323, value_325, value_328, value_330, value_332, value_334, value_336, value_338)
                        _stmt_stack[-1].append(value_339)
                        _roots.operands[0].append(value_339)
                        return value_339
                    except (_Return, _Thrown) as _stmt_error:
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
                value_340 = local_t2p_l2660_ddefda8e71_168
                value_342 = _storage._read_tag_798546d244897c(value_340, _stmt_stack[-1])
                value_343 = value_342 == 3
                value_344 = value_343
                if value_343:
                    value_345 = local_t2p_l2644_0ead6f4b59_18
                    value_346 = _storage._read_tag_37f69ecb266d05(value_345, _roots.operands[-1])
                    value_347 = value_346 == 4
                    value_344 = value_347
                if value_344:
                    value_349 = local_t2p_l2644_0ead6f4b59_18
                    if value_349.tag != 4:
                        raise PortableFault(1, None)
                    value_350 = value_349._read(0)
                    value_351 = _Cell(value_350)
                    _stmt_stack[-1].append(value_351)
                    value_352 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_351)
                    value_348 = value_352
                else:
                    value_353 = -(1.0)
                    value_348 = value_353
                local_t2p_l2664_55074d5486_353 = value_348
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_355 = local_t2p_l2660_ddefda8e71_168
                value_357 = _storage._read_tag_798546d244897c(value_355, _stmt_stack[-1])
                value_358 = value_357 == 3
                value_359 = value_358
                if value_358:
                    value_360 = local_t2p_l2664_55074d5486_353
                    value_361 = local_t2p_l2660_ddefda8e71_168
                    if value_361.tag != 3:
                        raise PortableFault(1, None)
                    value_362 = value_361.cells[2].get()
                    _stmt_stack[-1].append(value_362)
                    if value_362 is None:
                        raise PortableFault(1, None)
                    value_363 = value_362.get()
                    _stmt_stack[-1].append(value_363)
                    value_364 = (value_363._fields[0].get() if value_363._addressed & (1 << 0) else value_363._fields[0])
                    value_365 = value_360 >= value_364
                    value_359 = value_365
                value_366 = value_359
                if value_359:
                    value_367 = local_t2p_l2660_ddefda8e71_168
                    if value_367.tag != 3:
                        raise PortableFault(1, None)
                    value_368 = value_367.cells[2].get()
                    _stmt_stack[-1].append(value_368)
                    if value_368 is None:
                        raise PortableFault(1, None)
                    value_369 = value_368.get()
                    _stmt_stack[-1].append(value_369)
                    value_370 = (value_369._fields[4].get() if value_369._addressed & (1 << 4) else value_369._fields[4])
                    value_371 = not (value_370)
                    value_366 = value_371
                if value_366:
                    _stmt_stack.append([])
                    try:
                        value_372 = local_t2p_l2644_0ead6f4b59_18
                        value_373 = _storage._copy_37f69ecb266d05(value_372, False)
                        _stmt_stack[-1].append(value_373)
                        value_374 = _Cell(value_373)
                        _stmt_stack[-1].append(value_374)
                        value_375 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_374)
                        value_376 = "Cannot define property " + value_375
                        value_377 = value_376 + ", object is not extensible"
                        value_378 = _Cell(value_377)
                        _stmt_stack[-1].append(value_378)
                        value_379 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_378)
                        _stmt_stack[-1].append(value_379)
                        _roots.operands[0].append(value_379)
                        return value_379
                    except (_Return, _Thrown) as _stmt_error:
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
                value_380 = local_t2p_l2660_ddefda8e71_168
                value_382 = _storage._read_tag_798546d244897c(value_380, None)
                value_383 = value_382 == 3
                value_384 = value_383
                if value_383:
                    value_385 = local_t2p_l2664_55074d5486_353
                    value_386 = value_385 >= 0.0
                    value_384 = value_386
                value_387 = value_384
                if value_384:
                    value_388 = local_t2p_l2664_55074d5486_353
                    value_389 = local_t2p_l2660_ddefda8e71_168
                    if value_389.tag != 3:
                        raise PortableFault(1, None)
                    value_390 = value_389.cells[0].get()
                    if value_390 is None:
                        raise PortableFault(1, None)
                    value_391 = value_390.get()
                    value_392 = len(value_391.cells)
                    value_393 = int(value_392) & ((1 << 64) - 1)
                    value_394 = float(value_393)
                    value_395 = value_388 < value_394
                    value_387 = value_395
                value_396 = value_387
                if value_387:
                    value_397 = local_t2p_l2660_ddefda8e71_168
                    if value_397.tag != 3:
                        raise PortableFault(1, None)
                    value_398 = value_397.cells[1].get()
                    if value_398 is None:
                        raise PortableFault(1, None)
                    value_399 = value_398.get()
                    value_400 = local_t2p_l2664_55074d5486_353
                    value_401 = value_400
                    if math.isnan(value_401):
                        value_401 = 0
                    elif math.isinf(value_401):
                        value_401 = ((1 << 64) - 1) if value_401 > 0 else 0
                    else:
                        value_401 = int(value_401)
                    value_402 = int(value_401) & ((1 << 64) - 1)
                    if value_402 < 0 or value_402 >= len(value_399.cells):
                        raise PortableFault(1, None)
                    value_403 = value_399.cells[value_402].get()
                    value_396 = value_403
                local_t2p_l2665_801c35dd20_403 = value_396
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_405 = local_t2p_l2643_b630276fe1_6
                if value_405.tag != 6:
                    raise PortableFault(1, None)
                value_406 = value_405._read(0)
                _stmt_stack[-1].append(value_406)
                value_407 = _Cell(value_406)
                _stmt_stack[-1].append(value_407)
                value_408 = local_t2p_l2644_0ead6f4b59_18
                value_409 = _storage._copy_37f69ecb266d05(value_408, False)
                _stmt_stack[-1].append(value_409)
                value_410 = _Cell(value_409)
                _stmt_stack[-1].append(value_410)
                value_411 = unit_73e301235121.fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5(state, value_407, value_410)
                local_t2p_l2666_8a1fe421eb_411 = value_411
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_413 = local_t2p_l2665_801c35dd20_403
                value_414 = not (value_413)
                value_415 = value_414
                if value_414:
                    value_416 = local_t2p_l2666_8a1fe421eb_411
                    value_417 = value_416 < 0.0
                    value_415 = value_417
                value_418 = value_415
                if value_415:
                    value_419 = local_t2p_l2643_b630276fe1_6
                    if value_419.tag != 6:
                        raise PortableFault(1, None)
                    value_420 = value_419._read(0)
                    _stmt_stack[-1].append(value_420)
                    if value_420 is None:
                        raise PortableFault(1, None)
                    value_421 = value_420.get()
                    _stmt_stack[-1].append(value_421)
                    value_422 = (value_421._fields[8].get() if value_421._addressed & (1 << 8) else value_421._fields[8])
                    value_423 = not (value_422)
                    value_418 = value_423
                if value_418:
                    _stmt_stack.append([])
                    try:
                        value_424 = local_t2p_l2644_0ead6f4b59_18
                        value_425 = _storage._copy_37f69ecb266d05(value_424, False)
                        _stmt_stack[-1].append(value_425)
                        value_426 = _Cell(value_425)
                        _stmt_stack[-1].append(value_426)
                        value_427 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_426)
                        value_428 = "Cannot define property " + value_427
                        value_429 = value_428 + ", object is not extensible"
                        value_430 = _Cell(value_429)
                        _stmt_stack[-1].append(value_430)
                        value_431 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_430)
                        _stmt_stack[-1].append(value_431)
                        _roots.operands[0].append(value_431)
                        return value_431
                    except (_Return, _Thrown) as _stmt_error:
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
                value_432 = local_t2p_l2660_ddefda8e71_168
                value_434 = _storage._read_tag_798546d244897c(value_432, _stmt_stack[-1])
                value_435 = value_434 == 3
                value_436 = value_435
                if value_435:
                    value_437 = local_t2p_l2665_801c35dd20_403
                    value_436 = value_437
                if value_436:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_439 = local_t2p_l2644_0ead6f4b59_18
                            value_440 = _storage._copy_37f69ecb266d05(value_439, False)
                            _stmt_stack[-1].append(value_440)
                            value_441 = local_t2p_l2660_ddefda8e71_168
                            if value_441.tag != 3:
                                raise PortableFault(1, None)
                            value_442 = value_441.cells[0].get()
                            _stmt_stack[-1].append(value_442)
                            if value_442 is None:
                                raise PortableFault(1, None)
                            value_443 = value_442.get()
                            _stmt_stack[-1].append(value_443)
                            value_444 = local_t2p_l2664_55074d5486_353
                            value_445 = value_444
                            if math.isnan(value_445):
                                value_445 = 0
                            elif math.isinf(value_445):
                                value_445 = ((1 << 64) - 1) if value_445 > 0 else 0
                            else:
                                value_445 = int(value_445)
                            value_446 = int(value_445) & ((1 << 64) - 1)
                            if value_446 < 0 or value_446 >= len(value_443.cells):
                                raise PortableFault(1, None)
                            value_447 = value_443.cells[value_446].get()
                            _stmt_stack[-1].append(value_447)
                            value_448 = _storage._copy_37f69ecb266d05(value_447, False)
                            _stmt_stack[-1].append(value_448)
                            value_449 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _stmt_stack[-1].append(value_449)
                            value_450 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _stmt_stack[-1].append(value_450)
                            value_451 = local_t2p_l2660_ddefda8e71_168
                            if value_451.tag != 3:
                                raise PortableFault(1, None)
                            value_452 = value_451.cells[2].get()
                            _stmt_stack[-1].append(value_452)
                            if value_452 is None:
                                raise PortableFault(1, None)
                            value_453 = value_452.get()
                            _stmt_stack[-1].append(value_453)
                            value_454 = (value_453._fields[2].get() if value_453._addressed & (1 << 2) else value_453._fields[2])
                            value_455 = not (value_454)
                            value_456 = local_t2p_l2660_ddefda8e71_168
                            if value_456.tag != 3:
                                raise PortableFault(1, None)
                            value_457 = value_456.cells[2].get()
                            _stmt_stack[-1].append(value_457)
                            if value_457 is None:
                                raise PortableFault(1, None)
                            value_458 = value_457.get()
                            _stmt_stack[-1].append(value_458)
                            value_459 = (value_458._fields[3].get() if value_458._addressed & (1 << 3) else value_458._fields[3])
                            value_460 = not (value_459)
                            value_461 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_440, value_448, value_449, value_450, False, True, value_455, value_460, ""))
                            local_t2p_l2667_ed06f3093e_461 = _roots.bind(_Cell(value_461))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_463 = _roots.keep(local_t2p_l2667_ed06f3093e_461)
                        value_464 = value_463
                    value_438 = value_464
                else:
                    value_465 = local_t2p_l2666_8a1fe421eb_411
                    value_466 = value_465 >= 0.0
                    if value_466:
                        value_468 = local_t2p_l2643_b630276fe1_6
                        if value_468.tag != 6:
                            raise PortableFault(1, None)
                        value_469 = value_468._read(0)
                        _stmt_stack[-1].append(value_469)
                        if value_469 is None:
                            raise PortableFault(1, None)
                        value_470 = value_469.get()
                        _stmt_stack[-1].append(value_470)
                        value_471 = (value_470._fields[3].get() if value_470._addressed & (1 << 3) else value_470._fields[3])
                        _stmt_stack[-1].append(value_471)
                        if value_471 is None:
                            raise PortableFault(1, None)
                        value_472 = value_471.get()
                        _stmt_stack[-1].append(value_472)
                        value_473 = local_t2p_l2666_8a1fe421eb_411
                        value_474 = value_473
                        if math.isnan(value_474):
                            value_474 = 0
                        elif math.isinf(value_474):
                            value_474 = ((1 << 64) - 1) if value_474 > 0 else 0
                        else:
                            value_474 = int(value_474)
                        value_475 = int(value_474) & ((1 << 64) - 1)
                        if value_475 < 0 or value_475 >= len(value_472.cells):
                            raise PortableFault(1, None)
                        value_476 = value_472.cells[value_475].get()
                        _stmt_stack[-1].append(value_476)
                        value_467 = value_476
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_477 = local_t2p_l2644_0ead6f4b59_18
                                value_478 = _storage._copy_37f69ecb266d05(value_477, False)
                                value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                value_480 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                value_481 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_478, value_479, value_480, value_481, False, False, False, False, "")
                                local_t2p_l2668_88db75a495_482 = _roots.bind(_Cell(value_482))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_484 = _roots.keep(local_t2p_l2668_88db75a495_482)
                            value_485 = value_484
                        value_467 = value_485
                    value_438 = value_467
                local_t2p_l2669_51c0d98159_485 = value_438
                _roots.scopes[-1].append(local_t2p_l2669_51c0d98159_485)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_487 = local_t2p_l2669_51c0d98159_485
                if value_487 is None:
                    raise PortableFault(1, None)
                value_488 = value_487.get()
                _stmt_stack[-1].append(value_488)
                value_489 = (value_488._fields[4].get() if value_488._addressed & (1 << 4) else value_488._fields[4])
                value_490 = value_489
                if not value_489:
                    value_491 = local_t2p_l2669_51c0d98159_485
                    if value_491 is None:
                        raise PortableFault(1, None)
                    value_492 = value_491.get()
                    _stmt_stack[-1].append(value_492)
                    value_493 = (value_492._fields[8].get() if value_492._addressed & (1 << 8) else value_492._fields[8])
                    value_494 = value_493 != ""
                    value_490 = value_494
                if value_490:
                    value_496 = local_t2p_l2669_51c0d98159_485
                    if value_496 is None:
                        raise PortableFault(1, None)
                    value_497 = value_496.get()
                    _stmt_stack[-1].append(value_497)
                    value_498 = (value_497._fields[1].get() if value_497._addressed & (1 << 1) else value_497._fields[1])
                    _stmt_stack[-1].append(value_498)
                    value_499 = _storage._copy_37f69ecb266d05(value_498, False)
                    _stmt_stack[-1].append(value_499)
                    value_495 = value_499
                else:
                    value_500 = local_t2p_l2643_b630276fe1_6
                    if value_500.tag != 6:
                        raise PortableFault(1, None)
                    value_501 = value_500._read(0)
                    _stmt_stack[-1].append(value_501)
                    value_502 = _Cell(value_501)
                    _stmt_stack[-1].append(value_502)
                    value_503 = local_t2p_l2669_51c0d98159_485
                    value_504 = _Cell(value_503)
                    _stmt_stack[-1].append(value_504)
                    value_505 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_ownDataValue_25504____8f5a90a91d(state, value_502, value_504)
                    _stmt_stack[-1].append(value_505)
                    value_495 = value_505
                local_t2p_l2670_63dc496705_505 = value_495
                _roots.scopes[-1].append(local_t2p_l2670_63dc496705_505)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_507 = local_t2p_l2658_93bafbe743_153
                value_508 = value_507
                if not value_507:
                    value_509 = local_t2p_l2659_61be9619bc_157
                    value_510 = not (value_509)
                    value_511 = value_510
                    if value_510:
                        value_512 = local_t2p_l2669_51c0d98159_485
                        if value_512 is None:
                            raise PortableFault(1, None)
                        value_513 = value_512.get()
                        value_514 = (value_513._fields[4].get() if value_513._addressed & (1 << 4) else value_513._fields[4])
                        value_511 = value_514
                    value_508 = value_511
                local_t2p_l2671_a152dd866f_514 = value_508
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2672_71cba14d80_515 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_517 = local_t2p_l2665_801c35dd20_403
                value_518 = value_517
                if not value_517:
                    value_519 = local_t2p_l2666_8a1fe421eb_411
                    value_520 = value_519 >= 0.0
                    value_518 = value_520
                value_521 = value_518
                if value_518:
                    value_522 = local_t2p_l2669_51c0d98159_485
                    if value_522 is None:
                        raise PortableFault(1, None)
                    value_523 = value_522.get()
                    _stmt_stack[-1].append(value_523)
                    value_524 = (value_523._fields[7].get() if value_523._addressed & (1 << 7) else value_523._fields[7])
                    value_525 = not (value_524)
                    value_521 = value_525
                if value_521:
                    _stmt_stack.append([])
                    try:
                        value_526 = local_t2p_l2669_51c0d98159_485
                        if value_526 is None:
                            raise PortableFault(1, None)
                        value_527 = value_526.get()
                        _stmt_stack[-1].append(value_527)
                        value_528 = (value_527._fields[8].get() if value_527._addressed & (1 << 8) else value_527._fields[8])
                        value_529 = value_528 != ""
                        value_530 = value_529
                        if value_529:
                            value_531 = local_t2p_l2669_51c0d98159_485
                            if value_531 is None:
                                raise PortableFault(1, None)
                            value_532 = value_531.get()
                            _stmt_stack[-1].append(value_532)
                            value_533 = (value_532._fields[4].get() if value_532._addressed & (1 << 4) else value_532._fields[4])
                            value_534 = value_533
                            if value_533:
                                value_535 = local_t2p_l2654_20bcddf4ad_99
                                value_536 = value_535
                                if not value_535:
                                    value_537 = local_t2p_l2656_ad7650555a_127
                                    value_536 = value_537
                                value_534 = value_536
                            value_538 = value_534
                            if not value_534:
                                value_539 = local_t2p_l2669_51c0d98159_485
                                if value_539 is None:
                                    raise PortableFault(1, None)
                                value_540 = value_539.get()
                                _stmt_stack[-1].append(value_540)
                                value_541 = (value_540._fields[4].get() if value_540._addressed & (1 << 4) else value_540._fields[4])
                                value_542 = not (value_541)
                                value_543 = value_542
                                if value_542:
                                    value_544 = local_t2p_l2669_51c0d98159_485
                                    if value_544 is None:
                                        raise PortableFault(1, None)
                                    value_545 = value_544.get()
                                    _stmt_stack[-1].append(value_545)
                                    value_546 = (value_545._fields[6].get() if value_545._addressed & (1 << 6) else value_545._fields[6])
                                    value_547 = not (value_546)
                                    value_543 = value_547
                                value_548 = value_543
                                if value_543:
                                    value_549 = local_t2p_l2650_281953fed8_68
                                    value_548 = value_549
                                value_538 = value_548
                            value_530 = value_538
                        if value_530:
                            _stmt_stack.append([])
                            try:
                                value_550 = local_t2p_l2669_51c0d98159_485
                                if value_550 is None:
                                    raise PortableFault(1, None)
                                value_551 = value_550.get()
                                _stmt_stack[-1].append(value_551)
                                value_552 = (value_551._fields[8].get() if value_551._addressed & (1 << 8) else value_551._fields[8])
                                value_553 = "t2p: " + value_552
                                value_554 = value_553 + " needs its original readonly descriptor value"
                                value_555 = _Cell(value_554)
                                _stmt_stack[-1].append(value_555)
                                value_556 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_555)
                                _stmt_stack[-1].append(value_556)
                                _roots.operands[0].append(value_556)
                                return value_556
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_557 = local_t2p_l2648_5156f2e91c_52
                        value_558 = value_557
                        if value_557:
                            value_559 = local_t2p_l2649_3240fbff18_62
                            value_558 = value_559
                        value_560 = value_558
                        if not value_558:
                            value_561 = local_t2p_l2646_8ecc23b773_36
                            value_562 = value_561
                            if value_561:
                                value_563 = local_t2p_l2647_a934dd05c8_46
                                value_564 = local_t2p_l2669_51c0d98159_485
                                if value_564 is None:
                                    raise PortableFault(1, None)
                                value_565 = value_564.get()
                                _stmt_stack[-1].append(value_565)
                                value_566 = (value_565._fields[5].get() if value_565._addressed & (1 << 5) else value_565._fields[5])
                                value_567 = value_563 != value_566
                                value_562 = value_567
                            value_560 = value_562
                        value_568 = value_560
                        if not value_560:
                            value_569 = local_t2p_l2671_a152dd866f_514
                            value_570 = local_t2p_l2669_51c0d98159_485
                            if value_570 is None:
                                raise PortableFault(1, None)
                            value_571 = value_570.get()
                            _stmt_stack[-1].append(value_571)
                            value_572 = (value_571._fields[4].get() if value_571._addressed & (1 << 4) else value_571._fields[4])
                            value_573 = value_569 != value_572
                            value_568 = value_573
                        if value_568:
                            try:
                                local_t2p_l2672_71cba14d80_515 = False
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
                        value_574 = local_t2p_l2669_51c0d98159_485
                        if value_574 is None:
                            raise PortableFault(1, None)
                        value_575 = value_574.get()
                        _stmt_stack[-1].append(value_575)
                        value_576 = (value_575._fields[4].get() if value_575._addressed & (1 << 4) else value_575._fields[4])
                        if value_576:
                            _stmt_stack.append([])
                            try:
                                value_577 = local_t2p_l2654_20bcddf4ad_99
                                value_578 = value_577
                                if value_577:
                                    value_579 = local_t2p_l2655_b827e3bef0_108
                                    value_580 = _storage._copy_37f69ecb266d05(value_579, False)
                                    _stmt_stack[-1].append(value_580)
                                    value_581 = _Cell(value_580)
                                    _stmt_stack[-1].append(value_581)
                                    value_582 = local_t2p_l2669_51c0d98159_485
                                    if value_582 is None:
                                        raise PortableFault(1, None)
                                    value_583 = value_582.get()
                                    _stmt_stack[-1].append(value_583)
                                    value_584 = (value_583._fields[2].get() if value_583._addressed & (1 << 2) else value_583._fields[2])
                                    _stmt_stack[-1].append(value_584)
                                    value_585 = _storage._copy_37f69ecb266d05(value_584, False)
                                    _stmt_stack[-1].append(value_585)
                                    value_586 = _Cell(value_585)
                                    _stmt_stack[-1].append(value_586)
                                    value_587 = fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_581, value_586)
                                    value_588 = not (value_587)
                                    value_578 = value_588
                                value_589 = value_578
                                if not value_578:
                                    value_590 = local_t2p_l2656_ad7650555a_127
                                    value_591 = value_590
                                    if value_590:
                                        value_592 = local_t2p_l2657_81f0b54e1b_136
                                        value_593 = _storage._copy_37f69ecb266d05(value_592, False)
                                        _stmt_stack[-1].append(value_593)
                                        value_594 = _Cell(value_593)
                                        _stmt_stack[-1].append(value_594)
                                        value_595 = local_t2p_l2669_51c0d98159_485
                                        if value_595 is None:
                                            raise PortableFault(1, None)
                                        value_596 = value_595.get()
                                        _stmt_stack[-1].append(value_596)
                                        value_597 = (value_596._fields[3].get() if value_596._addressed & (1 << 3) else value_596._fields[3])
                                        _stmt_stack[-1].append(value_597)
                                        value_598 = _storage._copy_37f69ecb266d05(value_597, False)
                                        _stmt_stack[-1].append(value_598)
                                        value_599 = _Cell(value_598)
                                        _stmt_stack[-1].append(value_599)
                                        value_600 = fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_594, value_599)
                                        value_601 = not (value_600)
                                        value_591 = value_601
                                    value_589 = value_591
                                if value_589:
                                    try:
                                        local_t2p_l2672_71cba14d80_515 = False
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
                            _stmt_stack.append([])
                            try:
                                value_602 = local_t2p_l2669_51c0d98159_485
                                if value_602 is None:
                                    raise PortableFault(1, None)
                                value_603 = value_602.get()
                                _stmt_stack[-1].append(value_603)
                                value_604 = (value_603._fields[6].get() if value_603._addressed & (1 << 6) else value_603._fields[6])
                                value_605 = not (value_604)
                                if value_605:
                                    with _roots.heap.statement_context:
                                        value_606 = local_t2p_l2652_4b7793be90_83
                                        value_607 = value_606
                                        if value_606:
                                            value_608 = local_t2p_l2653_ba879553c1_93
                                            value_607 = value_608
                                        value_609 = value_607
                                        if not value_607:
                                            value_610 = local_t2p_l2650_281953fed8_68
                                            value_611 = value_610
                                            if value_610:
                                                value_612 = local_t2p_l2651_f2b469e316_77
                                                value_613 = _storage._copy_37f69ecb266d05(value_612, False)
                                                _stmt_stack[-1].append(value_613)
                                                value_614 = _Cell(value_613)
                                                _stmt_stack[-1].append(value_614)
                                                value_615 = local_t2p_l2670_63dc496705_505
                                                value_616 = _storage._copy_37f69ecb266d05(value_615, False)
                                                _stmt_stack[-1].append(value_616)
                                                value_617 = _Cell(value_616)
                                                _stmt_stack[-1].append(value_617)
                                                value_618 = fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_614, value_617)
                                                value_619 = not (value_618)
                                                value_611 = value_619
                                            value_609 = value_611
                                        if value_609:
                                            def value_620():
                                                nonlocal local_t2p_l2646_8ecc23b773_36, local_t2p_l2647_a934dd05c8_46, local_t2p_l2648_5156f2e91c_52, local_t2p_l2649_3240fbff18_62, local_t2p_l2650_281953fed8_68, local_t2p_l2652_4b7793be90_83, local_t2p_l2653_ba879553c1_93, local_t2p_l2654_20bcddf4ad_99, local_t2p_l2656_ad7650555a_127, local_t2p_l2658_93bafbe743_153, local_t2p_l2659_61be9619bc_157, local_t2p_l2664_55074d5486_353, local_t2p_l2665_801c35dd20_403, local_t2p_l2666_8a1fe421eb_411, local_t2p_l2671_a152dd866f_514, local_t2p_l2672_71cba14d80_515
                                                try:
                                                    local_t2p_l2672_71cba14d80_515 = False
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_620()
                                        else:
                                            pass
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                value_621 = local_t2p_l2672_71cba14d80_515
                value_622 = not (value_621)
                if value_622:
                    _stmt_stack.append([])
                    try:
                        value_623 = local_t2p_l2644_0ead6f4b59_18
                        value_624 = _storage._copy_37f69ecb266d05(value_623, False)
                        _stmt_stack[-1].append(value_624)
                        value_625 = _Cell(value_624)
                        _stmt_stack[-1].append(value_625)
                        value_626 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_625)
                        value_627 = "Cannot redefine property: " + value_626
                        value_628 = value_627 + ""
                        value_629 = _Cell(value_628)
                        _stmt_stack[-1].append(value_629)
                        value_630 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_629)
                        _stmt_stack[-1].append(value_630)
                        _roots.operands[0].append(value_630)
                        return value_630
                    except (_Return, _Thrown) as _stmt_error:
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
                value_631 = local_t2p_l2671_a152dd866f_514
                value_632 = local_t2p_l2669_51c0d98159_485
                if value_632 is None:
                    raise PortableFault(1, None)
                value_633 = value_632.get()
                value_634 = (value_633._fields[4].get() if value_633._addressed & (1 << 4) else value_633._fields[4])
                value_635 = value_631 == value_634
                local_t2p_l2673_d95e56851b_635 = value_635
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_637 = local_t2p_l2644_0ead6f4b59_18
                        value_638 = _storage._copy_37f69ecb266d05(value_637, False)
                        _stmt_stack[-1].append(value_638)
                        value_639 = local_t2p_l2671_a152dd866f_514
                        value_640 = local_t2p_l2673_d95e56851b_635
                        value_641 = not (value_640)
                        value_642 = value_641
                        if not value_641:
                            value_643 = local_t2p_l2671_a152dd866f_514
                            value_644 = not (value_643)
                            value_645 = value_644
                            if value_644:
                                value_646 = local_t2p_l2650_281953fed8_68
                                value_645 = value_646
                            value_642 = value_645
                        value_647 = value_642
                        if not value_642:
                            value_648 = local_t2p_l2671_a152dd866f_514
                            value_649 = value_648
                            if value_648:
                                value_650 = local_t2p_l2654_20bcddf4ad_99
                                value_649 = value_650
                            value_651 = value_649
                            if value_649:
                                value_652 = local_t2p_l2656_ad7650555a_127
                                value_651 = value_652
                            value_647 = value_651
                        if value_647:
                            value_653 = ""
                        else:
                            value_654 = local_t2p_l2669_51c0d98159_485
                            if value_654 is None:
                                raise PortableFault(1, None)
                            value_655 = value_654.get()
                            _stmt_stack[-1].append(value_655)
                            value_656 = (value_655._fields[8].get() if value_655._addressed & (1 << 8) else value_655._fields[8])
                            value_653 = value_656
                        value_657 = local_t2p_l2650_281953fed8_68
                        if value_657:
                            value_659 = local_t2p_l2651_f2b469e316_77
                            value_660 = _storage._copy_37f69ecb266d05(value_659, False)
                            _stmt_stack[-1].append(value_660)
                            value_658 = value_660
                        else:
                            value_661 = local_t2p_l2673_d95e56851b_635
                            if value_661:
                                value_663 = local_t2p_l2670_63dc496705_505
                                value_664 = _storage._copy_37f69ecb266d05(value_663, False)
                                _stmt_stack[-1].append(value_664)
                                value_662 = value_664
                            else:
                                value_665 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _stmt_stack[-1].append(value_665)
                                value_662 = value_665
                            value_658 = value_662
                        value_666 = local_t2p_l2654_20bcddf4ad_99
                        if value_666:
                            value_668 = local_t2p_l2655_b827e3bef0_108
                            value_669 = _storage._copy_37f69ecb266d05(value_668, False)
                            _stmt_stack[-1].append(value_669)
                            value_667 = value_669
                        else:
                            value_670 = local_t2p_l2673_d95e56851b_635
                            if value_670:
                                value_672 = local_t2p_l2669_51c0d98159_485
                                if value_672 is None:
                                    raise PortableFault(1, None)
                                value_673 = value_672.get()
                                _stmt_stack[-1].append(value_673)
                                value_674 = (value_673._fields[2].get() if value_673._addressed & (1 << 2) else value_673._fields[2])
                                _stmt_stack[-1].append(value_674)
                                value_675 = _storage._copy_37f69ecb266d05(value_674, False)
                                _stmt_stack[-1].append(value_675)
                                value_671 = value_675
                            else:
                                value_676 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _stmt_stack[-1].append(value_676)
                                value_671 = value_676
                            value_667 = value_671
                        value_677 = local_t2p_l2656_ad7650555a_127
                        if value_677:
                            value_679 = local_t2p_l2657_81f0b54e1b_136
                            value_680 = _storage._copy_37f69ecb266d05(value_679, False)
                            _stmt_stack[-1].append(value_680)
                            value_678 = value_680
                        else:
                            value_681 = local_t2p_l2673_d95e56851b_635
                            if value_681:
                                value_683 = local_t2p_l2669_51c0d98159_485
                                if value_683 is None:
                                    raise PortableFault(1, None)
                                value_684 = value_683.get()
                                _stmt_stack[-1].append(value_684)
                                value_685 = (value_684._fields[3].get() if value_684._addressed & (1 << 3) else value_684._fields[3])
                                _stmt_stack[-1].append(value_685)
                                value_686 = _storage._copy_37f69ecb266d05(value_685, False)
                                _stmt_stack[-1].append(value_686)
                                value_682 = value_686
                            else:
                                value_687 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _stmt_stack[-1].append(value_687)
                                value_682 = value_687
                            value_678 = value_682
                        value_688 = local_t2p_l2652_4b7793be90_83
                        if value_688:
                            value_690 = local_t2p_l2653_ba879553c1_93
                            value_689 = value_690
                        else:
                            value_691 = local_t2p_l2673_d95e56851b_635
                            if value_691:
                                value_693 = local_t2p_l2669_51c0d98159_485
                                if value_693 is None:
                                    raise PortableFault(1, None)
                                value_694 = value_693.get()
                                _stmt_stack[-1].append(value_694)
                                value_695 = (value_694._fields[6].get() if value_694._addressed & (1 << 6) else value_694._fields[6])
                                value_692 = value_695
                            else:
                                value_692 = False
                            value_689 = value_692
                        value_696 = local_t2p_l2646_8ecc23b773_36
                        if value_696:
                            value_698 = local_t2p_l2647_a934dd05c8_46
                            value_697 = value_698
                        else:
                            value_699 = local_t2p_l2669_51c0d98159_485
                            if value_699 is None:
                                raise PortableFault(1, None)
                            value_700 = value_699.get()
                            _stmt_stack[-1].append(value_700)
                            value_701 = (value_700._fields[5].get() if value_700._addressed & (1 << 5) else value_700._fields[5])
                            value_697 = value_701
                        value_702 = local_t2p_l2648_5156f2e91c_52
                        if value_702:
                            value_704 = local_t2p_l2649_3240fbff18_62
                            value_703 = value_704
                        else:
                            value_705 = local_t2p_l2669_51c0d98159_485
                            if value_705 is None:
                                raise PortableFault(1, None)
                            value_706 = value_705.get()
                            _stmt_stack[-1].append(value_706)
                            value_707 = (value_706._fields[7].get() if value_706._addressed & (1 << 7) else value_706._fields[7])
                            value_703 = value_707
                        value_708 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_638, value_658, value_667, value_678, value_639, value_697, value_689, value_703, value_653))
                        local_t2p_l2674_2ea4419074_708 = _roots.bind(_Cell(value_708))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_710 = _roots.keep(local_t2p_l2674_2ea4419074_708)
                    value_711 = value_710
                local_t2p_l2675_9c086e6359_711 = value_711
                _roots.scopes[-1].append(local_t2p_l2675_9c086e6359_711)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_713 = local_t2p_l2660_ddefda8e71_168
                value_715 = _storage._read_tag_798546d244897c(value_713, _stmt_stack[-1])
                value_716 = value_715 == 3
                value_717 = value_716
                if value_716:
                    value_718 = local_t2p_l2664_55074d5486_353
                    value_719 = value_718 >= 0.0
                    value_717 = value_719
                if value_717:
                    _stmt_stack.append([])
                    try:
                        value_720 = local_t2p_l2643_b630276fe1_6
                        if value_720.tag != 6:
                            raise PortableFault(1, None)
                        value_721 = value_720._read(0)
                        _stmt_stack[-1].append(value_721)
                        value_722 = _Cell(value_721)
                        _stmt_stack[-1].append(value_722)
                        value_723 = local_t2p_l2664_55074d5486_353
                        value_724 = _Cell(value_723)
                        _stmt_stack[-1].append(value_724)
                        value_725 = local_t2p_l2675_9c086e6359_711
                        value_726 = _Cell(value_725)
                        _stmt_stack[-1].append(value_726)
                        value_727 = unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayStoreDescriptor_5078_285c64cb17(state, value_722, value_724, value_726)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_728 = local_t2p_l2666_8a1fe421eb_411
                        value_729 = value_728 >= 0.0
                        if value_729:
                            try:
                                value_730 = None
                                try:
                                    value_732 = local_t2p_l2643_b630276fe1_6
                                    if value_732.tag != 6:
                                        raise PortableFault(1, None)
                                    value_733 = value_732._read(0)
                                    if value_733 is None:
                                        raise PortableFault(1, None)
                                    value_734 = value_733.get()
                                    value_735 = (value_734._fields[3].get() if value_734._addressed & (1 << 3) else value_734._fields[3])
                                    if value_735 is None:
                                        raise PortableFault(1, None)
                                    value_736 = value_735.get()
                                    value_731 = value_736
                                except PortableFault as value_737:
                                    value_730 = value_737
                                    value_731 = None
                                value_738 = local_t2p_l2666_8a1fe421eb_411
                                value_739 = value_738
                                if math.isnan(value_739):
                                    value_739 = 0
                                elif math.isinf(value_739):
                                    value_739 = ((1 << 64) - 1) if value_739 > 0 else 0
                                else:
                                    value_739 = int(value_739)
                                value_740 = int(value_739) & ((1 << 64) - 1)
                                value_741 = local_t2p_l2675_9c086e6359_711
                                if value_730 is not None:
                                    raise value_730
                                if value_740 < 0 or value_740 >= len(value_731.cells):
                                    raise PortableFault(1, None)
                                value_731.cells[value_740].value = value_741
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_742 = local_t2p_l2643_b630276fe1_6
                                if value_742.tag != 6:
                                    raise PortableFault(1, None)
                                value_743 = value_742._read(0)
                                _stmt_stack[-1].append(value_743)
                                if value_743 is None:
                                    raise PortableFault(1, None)
                                value_744 = value_743.get()
                                _stmt_stack[-1].append(value_744)
                                value_745 = (value_744._fields[3].get() if value_744._addressed & (1 << 3) else value_744._fields[3])
                                _stmt_stack[-1].append(value_745)
                                if value_745 is None:
                                    raise PortableFault(1, None)
                                value_746 = value_745.get()
                                _stmt_stack[-1].append(value_746)
                                value_747 = local_t2p_l2675_9c086e6359_711
                                value_748 = value_746.capacity
                                try:
                                    value_746.cells.append(_Cell(value_747))
                                    value_749 = len(value_746.cells)
                                    value_746.capacity = value_748 if value_749 <= value_748 else max(value_749, max(1, value_748 * 2))
                                    if value_746.capacity != value_748:
                                        value_746.owner = object()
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
                    except (_Return, _Thrown) as _stmt_error:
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
                value_750 = local_t2p_l2658_93bafbe743_153
                if value_750:
                    _stmt_stack.append([])
                    try:
                        value_751 = local_t2p_l2644_0ead6f4b59_18
                        value_752 = _storage._read_tag_37f69ecb266d05(value_751, _roots.operands[-1])
                        value_753 = value_752 == 4
                        if value_753:
                            _stmt_stack.append([])
                            try:
                                value_754 = local_t2p_l2643_b630276fe1_6
                                if value_754.tag != 6:
                                    raise PortableFault(1, None)
                                value_755 = value_754._read(0)
                                _stmt_stack[-1].append(value_755)
                                value_756 = _Cell(value_755)
                                _stmt_stack[-1].append(value_756)
                                value_757 = local_t2p_l2644_0ead6f4b59_18
                                if value_757.tag != 4:
                                    raise PortableFault(1, None)
                                value_758 = value_757._read(0)
                                value_759 = _Cell(value_758)
                                _stmt_stack[-1].append(value_759)
                                value_760 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_disconnectArgumentAlias_2_378a27326c(state, value_756, value_759)
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_761 = local_t2p_l2650_281953fed8_68
                        value_762 = value_761
                        if value_761:
                            value_763 = local_t2p_l2644_0ead6f4b59_18
                            value_764 = _storage._read_tag_37f69ecb266d05(value_763, _roots.operands[-1])
                            value_765 = value_764 == 4
                            value_762 = value_765
                        if value_762:
                            _stmt_stack.append([])
                            try:
                                value_766 = local_t2p_l2643_b630276fe1_6
                                if value_766.tag != 6:
                                    raise PortableFault(1, None)
                                value_767 = value_766._read(0)
                                _stmt_stack[-1].append(value_767)
                                value_768 = _Cell(value_767)
                                _stmt_stack[-1].append(value_768)
                                value_769 = local_t2p_l2644_0ead6f4b59_18
                                if value_769.tag != 4:
                                    raise PortableFault(1, None)
                                value_770 = value_769._read(0)
                                value_771 = _Cell(value_770)
                                _stmt_stack[-1].append(value_771)
                                value_772 = local_t2p_l2651_f2b469e316_77
                                value_773 = _storage._copy_37f69ecb266d05(value_772, False)
                                _stmt_stack[-1].append(value_773)
                                value_774 = _Cell(value_773)
                                _stmt_stack[-1].append(value_774)
                                value_775 = unit_8bbb157562b1.fn_t2p_rt_core_ts_writeArgumentAlias_26349__b545442277(state, value_768, value_771, value_774)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_776 = local_t2p_l2652_4b7793be90_83
                        value_777 = value_776
                        if value_776:
                            value_778 = local_t2p_l2653_ba879553c1_93
                            value_779 = not (value_778)
                            value_777 = value_779
                        value_780 = value_777
                        if value_777:
                            value_781 = local_t2p_l2644_0ead6f4b59_18
                            value_782 = _storage._read_tag_37f69ecb266d05(value_781, _roots.operands[-1])
                            value_783 = value_782 == 4
                            value_780 = value_783
                        if value_780:
                            _stmt_stack.append([])
                            try:
                                value_784 = local_t2p_l2643_b630276fe1_6
                                if value_784.tag != 6:
                                    raise PortableFault(1, None)
                                value_785 = value_784._read(0)
                                _stmt_stack[-1].append(value_785)
                                value_786 = _Cell(value_785)
                                _stmt_stack[-1].append(value_786)
                                value_787 = local_t2p_l2644_0ead6f4b59_18
                                if value_787.tag != 4:
                                    raise PortableFault(1, None)
                                value_788 = value_787._read(0)
                                value_789 = _Cell(value_788)
                                _stmt_stack[-1].append(value_789)
                                value_790 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_disconnectArgumentAlias_2_378a27326c(state, value_786, value_789)
                            except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_791 = local_t2p_l2643_b630276fe1_6
                value_792 = _storage._copy_37f69ecb266d05(value_791, False)
                _roots.operands[0].append(value_792)
                return value_792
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

_linked_fn_t2p_rt_core_ts_preventObjectExtensions_2_c4443a181e = False
def fn_t2p_rt_core_ts_preventObjectExtensions_2_c4443a181e(state, local_t2p_l2688_9dd6769180_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_preventObjectExtensions_2_c4443a181e"
    global _linked_fn_t2p_rt_core_ts_preventObjectExtensions_2_c4443a181e, unit_73e301235121, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_preventObjectExtensions_2_c4443a181e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_preventObjectExtensions_2_c4443a181e = True
    with state._heap.frame(state, (local_t2p_l2688_9dd6769180_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2688_9dd6769180_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 6
                if value_4:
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
                value_5 = local_t2p_l2688_9dd6769180_0.get()
                if value_5.tag != 6:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                value_9 = _storage._copy_798546d244897c(value_8, False)
                local_t2p_l2689_4888c41ba6_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2689_4888c41ba6_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l2689_4888c41ba6_9
                value_13 = _storage._read_tag_798546d244897c(value_11, _stmt_stack[-1])
                value_14 = value_13 == 1
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l2688_9dd6769180_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyPreventExtensions_17_8b0cf2340e(state, value_17)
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
                value_19 = local_t2p_l2689_4888c41ba6_9
                value_21 = _storage._read_tag_798546d244897c(value_19, _stmt_stack[-1])
                value_22 = value_21 == 16
                if value_22:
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
                value_23 = local_t2p_l2689_4888c41ba6_9
                value_25 = _storage._read_tag_798546d244897c(value_23, _stmt_stack[-1])
                value_26 = value_25 == 33
                if value_26:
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
                value_27 = local_t2p_l2689_4888c41ba6_9
                value_29 = _storage._read_tag_798546d244897c(value_27, _stmt_stack[-1])
                value_30 = value_29 == 34
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = _Cell("t2p: Window named-property integrity needs its document protocol")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_31)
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
                value_33 = local_t2p_l2689_4888c41ba6_9
                value_35 = _storage._read_tag_798546d244897c(value_33, _stmt_stack[-1])
                value_36 = value_35 == 32
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_37 = _Cell("t2p: preventing extensions needs the original native host-object protocol")
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_37)
                        _stmt_stack[-1].append(value_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
            try:
                value_39 = None
                try:
                    value_41 = local_t2p_l2688_9dd6769180_0.get()
                    if value_41.tag != 6:
                        raise PortableFault(1, None)
                    value_42 = value_41._read(0)
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    value_40 = value_43
                except PortableFault as value_44:
                    value_39 = value_44
                    value_40 = None
                if value_39 is not None:
                    raise value_39
                value_40._cell(8).value = False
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

_linked_fn_t2p_rt_core_ts_jsEnumerableOwnEntries_25_40bddd32da = False
def fn_t2p_rt_core_ts_jsEnumerableOwnEntries_25_40bddd32da(state, local_t2p_l2740_876a097b68_0):
    "Generated function: fn_t2p_rt_core_ts_jsEnumerableOwnEntries_25_40bddd32da"
    global _linked_fn_t2p_rt_core_ts_jsEnumerableOwnEntries_25_40bddd32da, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsEnumerableOwnEntries_25_40bddd32da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsEnumerableOwnEntries_25_40bddd32da = True
    with state._heap.frame(state, (local_t2p_l2740_876a097b68_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l2740_876a097b68_0.get()
                        value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                        value_6 = _Cell(value_5)
                        value_7 = _Vector([value_6], 1)
                        local_t2p_l2741_3ccf936f28_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l2741_3ccf936f28_7)
                    value_10 = value_9
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectEntries_252929____d8b1b36f1a(state, value_3, value_11)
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

_linked_fn_t2p_rt_core_ts_requirePropertyBase_25600_b6c08c22cf = False
def fn_t2p_rt_core_ts_requirePropertyBase_25600_b6c08c22cf(state, local_t2p_l2772_2f3dbbb2c9_0, local_t2p_l2773_6a20345c5f_1, local_t2p_l2774_9c6f0d3278_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_requirePropertyBase_25600_b6c08c22cf"
    global _linked_fn_t2p_rt_core_ts_requirePropertyBase_25600_b6c08c22cf, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_requirePropertyBase_25600_b6c08c22cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_requirePropertyBase_25600_b6c08c22cf = True
    with state._heap.frame(state, (local_t2p_l2772_2f3dbbb2c9_0, local_t2p_l2773_6a20345c5f_1, local_t2p_l2774_9c6f0d3278_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2772_2f3dbbb2c9_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 0
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l2772_2f3dbbb2c9_0.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                    value_10 = value_9 != 1
                    value_7 = value_10
                if value_7:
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
                value_11 = local_t2p_l2774_9c6f0d3278_2.get()
                if value_11:
                    value_12 = "read"
                else:
                    value_12 = "set"
                local_t2p_l2775_f58ca8aef3_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2773_6a20345c5f_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                value_16 = value_15 == 6
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l2773_6a20345c5f_1.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18.tag != 6:
                        raise PortableFault(1, None)
                    value_19 = value_18._read(0)
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
                    _stmt_stack[-1].append(value_21)
                    value_23 = _storage._read_tag_798546d244897c(value_21, _stmt_stack[-1])
                    value_24 = value_23 == 0
                    value_17 = value_24
                value_25 = value_17
                if value_17:
                    value_26 = local_t2p_l2773_6a20345c5f_1.get()
                    _stmt_stack[-1].append(value_26)
                    if value_26.tag != 6:
                        raise PortableFault(1, None)
                    value_27 = value_26._read(0)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_30, value_34)
                    value_25 = value_35
                local_t2p_l2776_5b73c7619d_35 = value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l2773_6a20345c5f_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _storage._read_tag_37f69ecb266d05(value_37, _roots.operands[-1])
                value_39 = value_38 == 6
                if value_39:
                    value_41 = local_t2p_l2776_5b73c7619d_35
                    if value_41:
                        value_43 = local_t2p_l2774_9c6f0d3278_2.get()
                        if value_43:
                            value_44 = " (reading '#<Object>')"
                        else:
                            value_44 = " (setting '#<Object>')"
                        value_42 = value_44
                    else:
                        value_42 = ""
                    value_40 = value_42
                else:
                    value_45 = local_t2p_l2774_9c6f0d3278_2.get()
                    if value_45:
                        value_47 = local_t2p_l2773_6a20345c5f_1.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_49)
                        value_51 = " (reading '" + value_50
                        value_52 = value_51 + "')"
                        value_46 = value_52
                    else:
                        value_53 = local_t2p_l2773_6a20345c5f_1.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_55)
                        value_57 = " (setting '" + value_56
                        value_58 = value_57 + "')"
                        value_46 = value_58
                    value_40 = value_46
                local_t2p_l2777_fe9804094c_58 = value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l2775_f58ca8aef3_12
                value_61 = "Cannot " + value_60
                value_62 = value_61 + " properties of "
                value_63 = local_t2p_l2772_2f3dbbb2c9_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_65)
                value_67 = value_62 + value_66
                value_68 = value_67 + ""
                value_69 = local_t2p_l2777_fe9804094c_58
                value_70 = value_68 + value_69
                value_71 = value_70 + ""
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_72)
                _stmt_stack[-1].append(value_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsPrepareReadKey_256744___b48ee3c552 = False
def fn_t2p_rt_core_ts_jsPrepareReadKey_256744___b48ee3c552(state, local_t2p_l2778_f72c3ae2ed_0, local_t2p_l2779_f1688a00a4_1) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsPrepareReadKey_256744___b48ee3c552"
    global _linked_fn_t2p_rt_core_ts_jsPrepareReadKey_256744___b48ee3c552, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsPrepareReadKey_256744___b48ee3c552:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsPrepareReadKey_256744___b48ee3c552 = True
    with state._heap.frame(state, (local_t2p_l2778_f72c3ae2ed_0, local_t2p_l2779_f1688a00a4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2778_f72c3ae2ed_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2779_f1688a00a4_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_core_ts_requirePropertyBase_25600_b6c08c22cf(state, value_5, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l2779_f1688a00a4_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsToPropertyKey_257676____e841c4dd07(state, value_13)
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

_linked_fn_t2p_rt_core_ts_jsUpdateKeyMode_257350____908faade01 = False
def fn_t2p_rt_core_ts_jsUpdateKeyMode_257350____908faade01(state, local_t2p_l2786_55dffeaa26_0, local_t2p_l2787_f079a6e465_1, local_t2p_l2788_78c6117885_2, local_t2p_l2789_79f1c14a75_3, local_t2p_l2790_2097b847f2_4) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsUpdateKeyMode_257350____908faade01"
    global _linked_fn_t2p_rt_core_ts_jsUpdateKeyMode_257350____908faade01, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsUpdateKeyMode_257350____908faade01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsUpdateKeyMode_257350____908faade01 = True
    with state._heap.frame(state, (local_t2p_l2786_55dffeaa26_0, local_t2p_l2787_f079a6e465_1, local_t2p_l2788_78c6117885_2, local_t2p_l2789_79f1c14a75_3, local_t2p_l2790_2097b847f2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2786_55dffeaa26_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2787_f079a6e465_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_13)
                local_t2p_l2791_6cf931f913_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_16 = local_t2p_l2791_6cf931f913_14
                value_17 = local_t2p_l2788_78c6117885_2.get()
                value_18 = value_16 + value_17
                local_t2p_l2792_6d9003f2f5_18 = value_18
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2786_55dffeaa26_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l2787_f079a6e465_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2792_6d9003f2f5_18
                value_27 = value_26
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_27,))
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l2790_2097b847f2_4.get()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_22, value_25, value_29, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l2789_79f1c14a75_3.get()
                if value_33:
                    value_35 = local_t2p_l2791_6cf931f913_14
                    value_34 = value_35
                else:
                    value_36 = local_t2p_l2792_6d9003f2f5_18
                    value_34 = value_36
                return value_34
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_isFiniteNumber_271502____db499e2b9d(state, local_t2p_l2913_c9cf728e16_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isFiniteNumber_271502____db499e2b9d"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l2913_c9cf728e16_0.get()
            value_3 = local_t2p_l2913_c9cf728e16_0.get()
            value_4 = value_2 == value_3
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l2913_c9cf728e16_0.get()
                if 0.0 == 0.0:
                    value_7 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_7 = 1.0 / 0.0
                value_8 = value_6 != value_7
                value_5 = value_8
            value_9 = value_5
            if value_5:
                value_10 = local_t2p_l2913_c9cf728e16_0.get()
                value_11 = -(1.0)
                if 0.0 == 0.0:
                    value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 0.0))
                else:
                    value_12 = value_11 / 0.0
                value_13 = value_10 != value_12
                value_9 = value_13
            _leaf_result = value_9
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l2913_c9cf728e16_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_mathAbs_272918____839dbe9cdf = False
def fn_t2p_rt_core_ts_mathAbs_272918____839dbe9cdf(state, local_t2p_l2930_23167ebdff_0, local_t2p_l2931_cfb537b207_1):
    "Generated function: fn_t2p_rt_core_ts_mathAbs_272918____839dbe9cdf"
    global _linked_fn_t2p_rt_core_ts_mathAbs_272918____839dbe9cdf, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_mathAbs_272918____839dbe9cdf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_mathAbs_272918____839dbe9cdf = True
    with state._heap.frame(state, (local_t2p_l2930_23167ebdff_0, local_t2p_l2931_cfb537b207_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2931_cfb537b207_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_numberArg_272292____73249199c5(state, value_4, value_5)
                local_t2p_l2932_cf62b6983c_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2932_cf62b6983c_6
                value_9 = value_8 < 0.0
                if value_9:
                    try:
                        value_10 = local_t2p_l2932_cf62b6983c_6
                        value_11 = -(value_10)
                        value_12 = value_11
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_12,))
                        _roots.operands[0].append(value_13)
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
                value_14 = local_t2p_l2932_cf62b6983c_6
                value_15 = value_14 == 0.0
                if value_15:
                    try:
                        value_16 = 0.0
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_16,))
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
            try:
                value_18 = local_t2p_l2932_cf62b6983c_6
                value_19 = value_18
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_19,))
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_t2p_rt_core_ts_jsNumberGlobal_279877____87da951b25 = False
def fn_t2p_rt_core_ts_jsNumberGlobal_279877____87da951b25(state):
    "Generated function: fn_t2p_rt_core_ts_jsNumberGlobal_279877____87da951b25"
    global _linked_fn_t2p_rt_core_ts_jsNumberGlobal_279877____87da951b25, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsNumberGlobal_279877____87da951b25:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsNumberGlobal_279877____87da951b25 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_numberGlobalCache_12442___114071cdbd.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("Number")
                            _stmt_stack[-1].append(value_4)
                            def value_5():
                                def invoke(argument0, argument1):
                                    return unit_978244ecfe9e.fn_t2p_rt_core_ts_numberCall_278135____ba23c33532(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_5()
                                return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_numberCall_278135____ba23c33532, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_numberCall_278135____ba23c33532), (state, ))
                            value_6 = _roots.keep(value_5())
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86(state, value_4, value_7)
                            _stmt_stack[-1].append(value_8)
                            local_t2p_l2995_862335a8ef_8 = value_8
                            _roots.scopes[-1].append(local_t2p_l2995_862335a8ef_8)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l2995_862335a8ef_8
                            value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                            value_12 = value_11 == 6
                            if value_12:
                                _stmt_stack.append([])
                                try:
                                    value_13 = local_t2p_l2995_862335a8ef_8
                                    if value_13.tag != 6:
                                        raise PortableFault(1, None)
                                    value_14 = value_13._read(0)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell("parseInt")
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsParseIntFunction_278993_936a98901c(state)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell(value_17)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(False)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(True)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(True)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_15, value_16, value_18, value_19, value_20, value_21)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l2995_862335a8ef_8
                                    if value_23.tag != 6:
                                        raise PortableFault(1, None)
                                    value_24 = value_23._read(0)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell("parseFloat")
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsParseFloatFunction_2792_e363beab95(state)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(False)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(True)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(True)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_25, value_26, value_28, value_29, value_30, value_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l2995_862335a8ef_8
                                    if value_33.tag != 6:
                                        raise PortableFault(1, None)
                                    value_34 = value_33._read(0)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("isInteger")
                                    _stmt_stack[-1].append(value_36)
                                    def value_37():
                                        def invoke(argument0, argument1):
                                            return unit_ac2a4879f67a.fn_t2p_rt_core_ts_numberIsInteger_276216____e481c578e2(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_37()
                                        return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_numberIsInteger_276216____e481c578e2, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_numberIsInteger_276216____e481c578e2), (state, ))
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
                                    value_41 = local_t2p_l2995_862335a8ef_8
                                    if value_41.tag != 6:
                                        raise PortableFault(1, None)
                                    value_42 = value_41._read(0)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell("isSafeInteger")
                                    _stmt_stack[-1].append(value_44)
                                    def value_45():
                                        def invoke(argument0, argument1):
                                            return unit_51fda80c043a.fn_t2p_rt_core_ts_numberIsSafeInteger_27746_5b05125a99(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_45()
                                        return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_numberIsSafeInteger_27746_5b05125a99, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_numberIsSafeInteger_27746_5b05125a99), (state, ))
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
                                    value_49 = local_t2p_l2995_862335a8ef_8
                                    if value_49.tag != 6:
                                        raise PortableFault(1, None)
                                    value_50 = value_49._read(0)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell("isFinite")
                                    _stmt_stack[-1].append(value_52)
                                    def value_53():
                                        def invoke(argument0, argument1):
                                            return unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberIsFinite_277731____15fcd1e2fc(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_53()
                                        return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberIsFinite_277731____15fcd1e2fc, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberIsFinite_277731____15fcd1e2fc), (state, ))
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
                                    value_57 = local_t2p_l2995_862335a8ef_8
                                    if value_57.tag != 6:
                                        raise PortableFault(1, None)
                                    value_58 = value_57._read(0)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell("isNaN")
                                    _stmt_stack[-1].append(value_60)
                                    def value_61():
                                        def invoke(argument0, argument1):
                                            return unit_73e301235121.fn_t2p_rt_core_ts_numberIsNaN_277912____84e3d264a2(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_61()
                                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_numberIsNaN_277912____84e3d264a2, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_numberIsNaN_277912____84e3d264a2), (state, ))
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
                                    value_65 = local_t2p_l2995_862335a8ef_8
                                    if value_65.tag != 6:
                                        raise PortableFault(1, None)
                                    value_66 = value_65._read(0)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell("MAX_SAFE_INTEGER")
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = 9007199254740991.0
                                    value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_69,))
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(False)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(False)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(False)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_67, value_68, value_71, value_72, value_73, value_74)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_76 = local_t2p_l2995_862335a8ef_8
                                    if value_76.tag != 6:
                                        raise PortableFault(1, None)
                                    value_77 = value_76._read(0)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell("MIN_SAFE_INTEGER")
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = -(9007199254740991.0)
                                    value_81 = value_80
                                    value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_81,))
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(False)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(False)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(False)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_78, value_79, value_83, value_84, value_85, value_86)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_88 = local_t2p_l2995_862335a8ef_8
                                    if value_88.tag != 6:
                                        raise PortableFault(1, None)
                                    value_89 = value_88._read(0)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell("EPSILON")
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = 2.220446049250313e-16
                                    value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_92,))
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(False)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(False)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(False)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_90, value_91, value_94, value_95, value_96, value_97)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_99 = local_t2p_l2995_862335a8ef_8
                                    if value_99.tag != 6:
                                        raise PortableFault(1, None)
                                    value_100 = value_99._read(0)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell("POSITIVE_INFINITY")
                                    _stmt_stack[-1].append(value_102)
                                    if 0.0 == 0.0:
                                        value_103 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                                    else:
                                        value_103 = 1.0 / 0.0
                                    value_104 = value_103
                                    value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_104,))
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(False)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(False)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(False)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_101, value_102, value_106, value_107, value_108, value_109)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l2995_862335a8ef_8
                                    if value_111.tag != 6:
                                        raise PortableFault(1, None)
                                    value_112 = value_111._read(0)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell("NEGATIVE_INFINITY")
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = -(1.0)
                                    if 0.0 == 0.0:
                                        value_116 = float('nan') if value_115 == 0.0 or math.isnan(value_115) else math.copysign(float('inf'), value_115 * math.copysign(1.0, 0.0))
                                    else:
                                        value_116 = value_115 / 0.0
                                    value_117 = value_116
                                    value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_117,))
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(False)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(False)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell(False)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_113, value_114, value_119, value_120, value_121, value_122)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_124 = local_t2p_l2995_862335a8ef_8
                                    if value_124.tag != 6:
                                        raise PortableFault(1, None)
                                    value_125 = value_124._read(0)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell("NaN")
                                    _stmt_stack[-1].append(value_127)
                                    if 0.0 == 0.0:
                                        value_128 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                    else:
                                        value_128 = 0.0 / 0.0
                                    value_129 = value_128
                                    value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_129,))
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(False)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _Cell(False)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell(False)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_126, value_127, value_131, value_132, value_133, value_134)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_136 = local_t2p_l2995_862335a8ef_8
                            value_137 = _storage._read_tag_37f69ecb266d05(value_136, _roots.operands[-1])
                            value_138 = value_137 == 6
                            if value_138:
                                _stmt_stack.append([])
                                try:
                                    value_139 = local_t2p_l2995_862335a8ef_8
                                    if value_139.tag != 6:
                                        raise PortableFault(1, None)
                                    value_140 = value_139._read(0)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = _Cell("Number")
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_141, value_142)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_144 = local_t2p_l2995_862335a8ef_8
                            value_145 = _storage._copy_37f69ecb266d05(value_144, False)
                            state.global_t2p_rt_core_ts_numberGlobalCache_12442___114071cdbd.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_numberGlobalCache_12442___114071cdbd.value, value_145)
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
                value_146 = state.global_t2p_rt_core_ts_numberGlobalCache_12442___114071cdbd.get()
                value_147 = _storage._copy_37f69ecb266d05(value_146, False)
                _roots.operands[0].append(value_147)
                return value_147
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

_linked_fn_t2p_rt_core_ts_jsCopyDataProperties_2813_f9cc4195ea = False
def fn_t2p_rt_core_ts_jsCopyDataProperties_2813_f9cc4195ea(state, local_t2p_l2996_476de69057_0, local_t2p_l2997_9edd02748a_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsCopyDataProperties_2813_f9cc4195ea"
    global _linked_fn_t2p_rt_core_ts_jsCopyDataProperties_2813_f9cc4195ea, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsCopyDataProperties_2813_f9cc4195ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsCopyDataProperties_2813_f9cc4195ea = True
    with state._heap.frame(state, (local_t2p_l2996_476de69057_0, local_t2p_l2997_9edd02748a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2997_9edd02748a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l2997_9edd02748a_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                    value_9 = value_8 == 1
                    value_6 = value_9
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
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2996_476de69057_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2997_9edd02748a_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = _Vector([], 0)
                        local_t2p_l2998_84fcc5a97f_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l2998_84fcc5a97f_16)
                    value_19 = value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_copyOwnEnumerable_287878__7590428c0c(state, value_12, value_15, value_20, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsDestructurable_284751___f723c11477 = False
def fn_t2p_rt_core_ts_jsDestructurable_284751___f723c11477(state, local_t2p_l3025_5a66676681_0):
    "Generated function: fn_t2p_rt_core_ts_jsDestructurable_284751___f723c11477"
    global _linked_fn_t2p_rt_core_ts_jsDestructurable_284751___f723c11477, unit_ac2a4879f67a, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsDestructurable_284751___f723c11477:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsDestructurable_284751___f723c11477 = True
    with state._heap.frame(state, (local_t2p_l3025_5a66676681_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3025_5a66676681_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l3025_5a66676681_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                    value_8 = value_7 == 1
                    value_5 = value_8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l3025_5a66676681_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_11)
                        value_13 = "Cannot destructure '" + value_12
                        value_14 = value_13 + "' as it is "
                        value_15 = local_t2p_l3025_5a66676681_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_17)
                        value_19 = value_14 + value_18
                        value_20 = value_19 + "."
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_21)
                        _stmt_stack[-1].append(value_22)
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
            try:
                value_23 = local_t2p_l3025_5a66676681_0.get()
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[0].append(value_24)
                return value_24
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

_linked_fn_t2p_rt_core_ts_jsInstallJobFinalizer_289_f24c2b0cb6 = False
def fn_t2p_rt_core_ts_jsInstallJobFinalizer_289_f24c2b0cb6(state, local_t2p_l3074_088d5522ce_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallJobFinalizer_289_f24c2b0cb6"
    global _linked_fn_t2p_rt_core_ts_jsInstallJobFinalizer_289_f24c2b0cb6, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallJobFinalizer_289_f24c2b0cb6:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallJobFinalizer_289_f24c2b0cb6 = True
    with state._heap.frame(state, (local_t2p_l3074_088d5522ce_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_core_ts_realmJobFinalizers_288905_c808a0b6ba.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l3074_088d5522ce_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_3.capacity
                try:
                    value_3.cells.append(_Cell(value_4))
                    value_6 = len(value_3.cells)
                    value_3.capacity = value_5 if value_6 <= value_5 else max(value_6, max(1, value_5 * 2))
                    if value_3.capacity != value_5:
                        value_3.owner = object()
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

_linked_fn_t2p_rt_core_ts_typeErrorClassCache_11942_b55a662292 = False
def fn_t2p_rt_core_ts_typeErrorClassCache_11942_b55a662292(state):
    "Generated function: fn_t2p_rt_core_ts_typeErrorClassCache_11942_b55a662292"
    global _linked_fn_t2p_rt_core_ts_typeErrorClassCache_11942_b55a662292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_typeErrorClassCache_11942_b55a662292:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_typeErrorClassCache_11942_b55a662292 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_isNaNCache_12712___initia_b633735656 = False
def fn_t2p_rt_core_ts_isNaNCache_12712___initia_b633735656(state):
    "Generated function: fn_t2p_rt_core_ts_isNaNCache_12712___initia_b633735656"
    global _linked_fn_t2p_rt_core_ts_isNaNCache_12712___initia_b633735656, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_isNaNCache_12712___initia_b633735656:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_isNaNCache_12712___initia_b633735656 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_b65445b412 = False
def fn_t2p_rt_core_ts_generatorFunctionPrototyp_b65445b412(state):
    "Generated function: fn_t2p_rt_core_ts_generatorFunctionPrototyp_b65445b412"
    global _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_b65445b412, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_b65445b412:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_b65445b412 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_iteratorPrototype_55699___b8b9a60edc = False
def fn_t2p_rt_core_ts_iteratorPrototype_55699___b8b9a60edc(state):
    "Generated function: fn_t2p_rt_core_ts_iteratorPrototype_55699___b8b9a60edc"
    global _linked_fn_t2p_rt_core_ts_iteratorPrototype_55699___b8b9a60edc, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_iteratorPrototype_55699___b8b9a60edc:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_iteratorPrototype_55699___b8b9a60edc = True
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

_linked_fn_t2p_rt_core_ts_stringPrototype_108905____b1c67c7d1a = False
def fn_t2p_rt_core_ts_stringPrototype_108905____b1c67c7d1a(state):
    "Generated function: fn_t2p_rt_core_ts_stringPrototype_108905____b1c67c7d1a"
    global _linked_fn_t2p_rt_core_ts_stringPrototype_108905____b1c67c7d1a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringPrototype_108905____b1c67c7d1a:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringPrototype_108905____b1c67c7d1a = True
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
                value_5 = ""
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(21, [value_7])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_4, value_9)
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

_linked_fn_t2p_rt_core_ts_t2p_top_185895_done___ini_775d1b31fe = False
def fn_t2p_rt_core_ts_t2p_top_185895_done___ini_775d1b31fe(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185895_done___ini_775d1b31fe"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185895_done___ini_775d1b31fe, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185895_done___ini_775d1b31fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_185895_done___ini_775d1b31fe = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_185895____f6d10e0fcd(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_186760_done___ini_ac95c918ad = False
def fn_t2p_rt_core_ts_t2p_top_186760_done___ini_ac95c918ad(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186760_done___ini_ac95c918ad"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186760_done___ini_ac95c918ad, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186760_done___ini_ac95c918ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_186760_done___ini_ac95c918ad = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_186760____287c9c7569(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_186909_done___ini_1726caf98b = False
def fn_t2p_rt_core_ts_t2p_top_186909_done___ini_1726caf98b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186909_done___ini_1726caf98b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186909_done___ini_1726caf98b, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186909_done___ini_1726caf98b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_186909_done___ini_1726caf98b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_186909____a6f3e1b331(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_188231_done___ini_25c608797a = False
def fn_t2p_rt_core_ts_t2p_top_188231_done___ini_25c608797a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_188231_done___ini_25c608797a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_188231_done___ini_25c608797a, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_188231_done___ini_25c608797a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_188231_done___ini_25c608797a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_188231____a16e7de353(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_188282_done___ini_5b61d25219 = False
def fn_t2p_rt_core_ts_t2p_top_188282_done___ini_5b61d25219(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_188282_done___ini_5b61d25219"
    global _linked_fn_t2p_rt_core_ts_t2p_top_188282_done___ini_5b61d25219, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_188282_done___ini_5b61d25219:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_188282_done___ini_5b61d25219 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_188282____a36881effa(state)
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

def fn_t2p_rt_core_ts_realmJobs_288823___initia_33abd4a919(state):
    "Generated function: fn_t2p_rt_core_ts_realmJobs_288823___initia_33abd4a919"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45804_3e34be1ad7_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l45804_3e34be1ad7_1)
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

_linked_fn_t2p_rt_core_ts_t2p_top_293300_done___ini_54756cff9d = False
def fn_t2p_rt_core_ts_t2p_top_293300_done___ini_54756cff9d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_293300_done___ini_54756cff9d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_293300_done___ini_54756cff9d, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_293300_done___ini_54756cff9d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_293300_done___ini_54756cff9d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_293300____9013f23b8d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b9b2434c14 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b9b2434c14(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b9b2434c14"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b9b2434c14, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b9b2434c14:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b9b2434c14 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayPrototype_53101___in_61c5a60563(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_082294503a = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_082294503a(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_082294503a"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_082294503a, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_082294503a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_082294503a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_joiningArrays_140394___in_75e19625a0(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f35f054b26 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f35f054b26(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f35f054b26"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f35f054b26, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f35f054b26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f35f054b26 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_184556_done___ini_b62af8682a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8acbc0981f = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8acbc0981f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8acbc0981f"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8acbc0981f, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8acbc0981f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8acbc0981f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_185341_done___ini_78677758b9(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bd8b1ce564 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bd8b1ce564(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bd8b1ce564"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bd8b1ce564, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bd8b1ce564:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bd8b1ce564 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_187420_done___ini_7c7a5b5704(state)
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
