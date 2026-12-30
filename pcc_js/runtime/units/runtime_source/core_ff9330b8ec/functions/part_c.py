# Generated Python functions and control flow; no executable IR payload.
from pcc_js.runtime import _descriptor_index
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961 = False
def fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961(state):
    "Generated function: fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961"
    global _linked_fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.get()
            value_2 = _storage._copy_722c8d56560652(value_1, False)
            _leaf_result = value_2
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3 = False
def fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, local_t2p_l856_5b0935ece8_0):
    "Generated function: fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3"
    global _linked_fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3 = True
    with state._heap.frame(state, (local_t2p_l856_5b0935ece8_0,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _descriptor_index.ordinary_prototype(local_t2p_l856_5b0935ece8_0)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l856_5b0935ece8_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_bd2038ed2e069f(value_4, _roots.operands[-1])
                value_6 = value_5 == 1
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l856_5b0935ece8_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_proxyPrototype_260648____45aa05a98a(state, value_10)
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
                value_12 = local_t2p_l856_5b0935ece8_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                value_15 = value_14 != ""
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l856_5b0935ece8_0.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                        value_19 = value_18 + " prototype identity is unproved"
                        value_20 = "t2p: " + value_19
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_21)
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
                value_23 = local_t2p_l856_5b0935ece8_0.get()
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                value_26 = _storage._copy_722c8d56560652(value_25, False)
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

_linked_fn_t2p_rt_core_ts_writeArgumentAlias_31640__e82919f517 = False
def fn_t2p_rt_core_ts_writeArgumentAlias_31640__e82919f517(state, local_t2p_l986_7abf4359b2_0, local_t2p_l987_128bf4d0e4_1, local_t2p_l988_22dce53925_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_writeArgumentAlias_31640__e82919f517"
    global _linked_fn_t2p_rt_core_ts_writeArgumentAlias_31640__e82919f517, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_writeArgumentAlias_31640__e82919f517:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_writeArgumentAlias_31640__e82919f517 = True
    with state._heap.frame(state, (local_t2p_l986_7abf4359b2_0, local_t2p_l987_128bf4d0e4_1, local_t2p_l988_22dce53925_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l986_7abf4359b2_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l987_128bf4d0e4_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_argumentAlias_30492____1d388848f6(state, value_5, value_7)
                local_t2p_l989_7163d6439f_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = local_t2p_l986_7abf4359b2_0.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
                value_13 = _storage._copy_bd2038ed2e069f(value_12, False)
                local_t2p_l990_71e5d6f3a1_13 = value_13
                _roots.scopes[-1].append(local_t2p_l990_71e5d6f3a1_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l989_7163d6439f_8
                value_16 = value_15 >= 0.0
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l990_71e5d6f3a1_13
                    value_19 = _storage._read_tag_bd2038ed2e069f(value_18, _roots.operands[-1])
                    value_20 = value_19 == 31
                    value_17 = value_20
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l990_71e5d6f3a1_13
                        if value_21.tag != 31:
                            raise PortableFault(1, None)
                        value_22 = value_21._read(0)
                        _stmt_stack[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l989_7163d6439f_8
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
                        value_30 = local_t2p_l988_22dce53925_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _storage._copy_722c8d56560652(value_30, False)
                        _stmt_stack[-1].append(value_31)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_32 = value_29.invoke(value_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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

_linked_fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd = False
def fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, local_t2p_l995_e0740b51c7_0, local_t2p_l996_fe74c5e2ac_1, local_t2p_l997_2b492acdb8_2, local_t2p_l998_cf72a4614e_3, local_t2p_l999_3cd42adecc_4, local_t2p_l1000_690feb8b54_5) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd"
    global _linked_fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd = True
    with state._heap.frame(state, (local_t2p_l995_e0740b51c7_0, local_t2p_l996_fe74c5e2ac_1, local_t2p_l997_2b492acdb8_2, local_t2p_l998_cf72a4614e_3, local_t2p_l999_3cd42adecc_4, local_t2p_l1000_690feb8b54_5,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _descriptor_index.define_data(local_t2p_l995_e0740b51c7_0, local_t2p_l996_fe74c5e2ac_1, local_t2p_l997_2b492acdb8_2, local_t2p_l998_cf72a4614e_3, local_t2p_l999_3cd42adecc_4, local_t2p_l1000_690feb8b54_5)
            if _bound_result is True:
                _roots.heap.poll((None,))
                return None
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l995_e0740b51c7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l996_fe74c5e2ac_1.get()
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                _stmt_stack[-1].append(value_11)
                state._heap.poll()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l997_2b492acdb8_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l998_cf72a4614e_3.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l999_3cd42adecc_4.get()
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1000_690feb8b54_5.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_8, value_12, value_15, value_17, value_19, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c = False
def fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, local_t2p_l1006_14395d4aad_0, local_t2p_l1007_cf393ce8a8_1, local_t2p_l1008_bf0a245b94_2, local_t2p_l1009_59750beb02_3, local_t2p_l1010_9d06159309_4, local_t2p_l1011_0b8148a55f_5) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c"
    global _linked_fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c = True
    with state._heap.frame(state, (local_t2p_l1006_14395d4aad_0, local_t2p_l1007_cf393ce8a8_1, local_t2p_l1008_bf0a245b94_2, local_t2p_l1009_59750beb02_3, local_t2p_l1010_9d06159309_4, local_t2p_l1011_0b8148a55f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1006_14395d4aad_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_bd2038ed2e069f(value_9, _roots.operands[-1])
                value_11 = value_10 == 36
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l1007_cf393ce8a8_1.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                    value_15 = value_14 == 4
                    value_12 = value_15
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l1007_cf393ce8a8_1.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16.tag != 4:
                            raise PortableFault(1, None)
                        value_17 = value_16._read(0)
                        value_18 = "Failed to set a named property '" + value_17
                        value_19 = value_18 + "' on 'WindowProperties': Named property setter is not supported."
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_20)
                        _stmt_stack[-1].append(value_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
            try:
                value_22 = local_t2p_l1006_14395d4aad_0.get()
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                value_24 = (value_23._fields[6].get() if value_23._addressed & (1 << 6) else value_23._fields[6])
                value_25 = _storage._copy_bd2038ed2e069f(value_24, False)
                local_t2p_l1012_d9641f60b9_25 = value_25
                _roots.scopes[-1].append(local_t2p_l1012_d9641f60b9_25)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l1012_d9641f60b9_25
                value_28 = _storage._read_tag_bd2038ed2e069f(value_27, _roots.operands[-1])
                value_29 = value_28 == 16
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l1012_d9641f60b9_25
                        if value_30.tag != 16:
                            raise PortableFault(1, None)
                        value_31 = value_30._read(4)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l1007_cf393ce8a8_1.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l1008_bf0a245b94_2.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _storage._copy_722c8d56560652(value_34, False)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l1009_59750beb02_3.get()
                        value_37 = value_36
                        if value_36:
                            value_38 = local_t2p_l1010_9d06159309_4.get()
                            value_37 = value_38
                        value_39 = value_37
                        if value_37:
                            value_40 = local_t2p_l1011_0b8148a55f_5.get()
                            value_39 = value_40
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_41 = value_31.invoke(value_33, value_35, value_39, False)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_42 = local_t2p_l1012_d9641f60b9_25
                value_43 = _storage._read_tag_bd2038ed2e069f(value_42, _roots.operands[-1])
                value_44 = value_43 == 3
                value_45 = value_44
                if value_44:
                    value_46 = local_t2p_l1007_cf393ce8a8_1.get()
                    _stmt_stack[-1].append(value_46)
                    value_47 = _storage._read_tag_722c8d56560652(value_46, _roots.operands[-1])
                    value_48 = value_47 == 4
                    value_45 = value_48
                value_49 = value_45
                if value_45:
                    value_50 = local_t2p_l1007_cf393ce8a8_1.get()
                    _stmt_stack[-1].append(value_50)
                    if value_50.tag != 4:
                        raise PortableFault(1, None)
                    value_51 = value_50._read(0)
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_52)
                    value_54 = value_53 >= 0.0
                    value_49 = value_54
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l1009_59750beb02_3.get()
                        value_56 = not (value_55)
                        value_57 = value_56
                        if not value_56:
                            value_58 = local_t2p_l1010_9d06159309_4.get()
                            value_59 = not (value_58)
                            value_57 = value_59
                        value_60 = value_57
                        if not value_57:
                            value_61 = local_t2p_l1011_0b8148a55f_5.get()
                            value_62 = not (value_61)
                            value_60 = value_62
                        if value_60:
                            _stmt_stack.append([])
                            try:
                                value_63 = _Cell("t2p: defining array exotic descriptors is not translated yet")
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_63)
                                _stmt_stack[-1].append(value_64)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        value_65 = local_t2p_l1006_14395d4aad_0.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l1007_cf393ce8a8_1.get()
                        _stmt_stack[-1].append(value_67)
                        if value_67.tag != 4:
                            raise PortableFault(1, None)
                        value_68 = value_67._read(0)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_69)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l1008_bf0a245b94_2.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _storage._copy_722c8d56560652(value_72, False)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = fn_t2p_rt_core_ts_arrayDefineData_56705____c2d54ae514(state, value_66, value_71, value_74)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_76 = local_t2p_l1012_d9641f60b9_25
                value_77 = _storage._read_tag_bd2038ed2e069f(value_76, _roots.operands[-1])
                value_78 = value_77 == 30
                value_79 = value_78
                if value_78:
                    value_80 = local_t2p_l1007_cf393ce8a8_1.get()
                    _stmt_stack[-1].append(value_80)
                    value_81 = _storage._read_tag_722c8d56560652(value_80, _roots.operands[-1])
                    value_82 = value_81 == 4
                    value_79 = value_82
                if value_79:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_83 = local_t2p_l1012_d9641f60b9_25
                            if value_83.tag != 30:
                                raise PortableFault(1, None)
                            value_84 = value_83._read(1)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = local_t2p_l1007_cf393ce8a8_1.get()
                            _stmt_stack[-1].append(value_86)
                            if value_86.tag != 4:
                                raise PortableFault(1, None)
                            value_87 = value_86._read(0)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_85, value_88)
                            local_t2p_l1013_78f7c393d1_89 = value_89
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_91 = local_t2p_l1013_78f7c393d1_89
                            value_92 = value_91 < 0.0
                            if value_92:
                                _stmt_stack.append([])
                                try:
                                    value_93 = local_t2p_l1007_cf393ce8a8_1.get()
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _storage._copy_722c8d56560652(value_93, False)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_95)
                                    value_97 = value_96 + ""
                                    value_98 = "Cannot redefine property: " + value_97
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_99)
                                    _stmt_stack[-1].append(value_100)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                            value_101 = local_t2p_l1012_d9641f60b9_25
                            if value_101.tag != 30:
                                raise PortableFault(1, None)
                            value_102 = value_101._read(0)
                            _stmt_stack[-1].append(value_102)
                            if value_102 is None:
                                raise PortableFault(1, None)
                            value_103 = value_102.get()
                            _stmt_stack[-1].append(value_103)
                            value_104 = local_t2p_l1013_78f7c393d1_89
                            value_105 = value_104
                            if math.isnan(value_105):
                                value_105 = 0
                            elif math.isinf(value_105):
                                value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
                            else:
                                value_105 = int(value_105)
                            value_106 = int(value_105) & ((1 << 64) - 1)
                            if value_106 < 0 or value_106 >= len(value_103.cells):
                                raise PortableFault(1, None)
                            value_107 = value_103.cells[value_106].get()
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(True)
                            _stmt_stack[-1].append(value_109)
                            value_110 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_108, value_109)
                            _stmt_stack[-1].append(value_110)
                            local_t2p_l1014_c613cca9a6_110 = value_110
                            _roots.scopes[-1].append(local_t2p_l1014_c613cca9a6_110)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_112 = local_t2p_l1009_59750beb02_3.get()
                            value_113 = not (value_112)
                            value_114 = value_113
                            if not value_113:
                                value_115 = local_t2p_l1010_9d06159309_4.get()
                                value_116 = not (value_115)
                                value_114 = value_116
                            value_117 = value_114
                            if not value_114:
                                value_118 = local_t2p_l1011_0b8148a55f_5.get()
                                value_117 = value_118
                            value_119 = value_117
                            if not value_117:
                                value_120 = local_t2p_l1008_bf0a245b94_2.get()
                                _stmt_stack[-1].append(value_120)
                                value_121 = _storage._copy_722c8d56560652(value_120, False)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = local_t2p_l1014_c613cca9a6_110
                                value_124 = _storage._copy_722c8d56560652(value_123, False)
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_122, value_125)
                                value_127 = not (value_126)
                                value_119 = value_127
                            if value_119:
                                _stmt_stack.append([])
                                try:
                                    value_128 = local_t2p_l1007_cf393ce8a8_1.get()
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _storage._copy_722c8d56560652(value_128, False)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_130)
                                    value_132 = value_131 + ""
                                    value_133 = "Cannot redefine property: " + value_132
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_134)
                                    _stmt_stack[-1].append(value_135)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_136 = local_t2p_l1006_14395d4aad_0.get()
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = local_t2p_l1007_cf393ce8a8_1.get()
                _stmt_stack[-1].append(value_138)
                value_139 = _storage._copy_722c8d56560652(value_138, False)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_137, value_140)
                local_t2p_l1015_0e45ce844a_141 = value_141
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_143 = local_t2p_l1015_0e45ce844a_141
                value_144 = value_143 < 0.0
                value_145 = value_144
                if value_144:
                    value_146 = local_t2p_l1006_14395d4aad_0.get()
                    _stmt_stack[-1].append(value_146)
                    if value_146 is None:
                        raise PortableFault(1, None)
                    value_147 = value_146.get()
                    _stmt_stack[-1].append(value_147)
                    value_148 = (value_147._fields[9].get() if value_147._addressed & (1 << 9) else value_147._fields[9])
                    value_149 = not (value_148)
                    value_145 = value_149
                if value_145:
                    _stmt_stack.append([])
                    try:
                        value_150 = local_t2p_l1007_cf393ce8a8_1.get()
                        _stmt_stack[-1].append(value_150)
                        value_151 = _storage._copy_722c8d56560652(value_150, False)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_152)
                        value_154 = value_153 + ", object is not extensible"
                        value_155 = "Cannot add property " + value_154
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_156)
                        _stmt_stack[-1].append(value_157)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                with _roots.heap.scope_context:
                    try:
                        value_158 = local_t2p_l1007_cf393ce8a8_1.get()
                        value_159 = _storage._copy_722c8d56560652(value_158, False)
                        value_160 = local_t2p_l1008_bf0a245b94_2.get()
                        value_161 = _storage._copy_722c8d56560652(value_160, False)
                        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_164 = local_t2p_l1009_59750beb02_3.get()
                        value_165 = local_t2p_l1010_9d06159309_4.get()
                        value_166 = local_t2p_l1011_0b8148a55f_5.get()
                        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_159, value_161, value_162, value_163, False, value_164, value_165, value_166, "")
                        local_t2p_l1016_c31e294762_167 = _roots.bind(_Cell(value_167))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_169 = _roots.keep(local_t2p_l1016_c31e294762_167)
                    value_170 = value_169
                local_t2p_l1017_9476119c8e_170 = value_170
                _roots.scopes[-1].append(local_t2p_l1017_9476119c8e_170)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_172 = local_t2p_l1015_0e45ce844a_141
                value_173 = value_172 >= 0.0
                if value_173:
                    try:
                        value_174 = None
                        try:
                            value_176 = local_t2p_l1006_14395d4aad_0.get()
                            if value_176 is None:
                                raise PortableFault(1, None)
                            value_177 = value_176.get()
                            value_178 = (value_177._fields[3].get() if value_177._addressed & (1 << 3) else value_177._fields[3])
                            if value_178 is None:
                                raise PortableFault(1, None)
                            value_179 = value_178.get()
                            value_175 = value_179
                        except PortableFault as value_180:
                            value_174 = value_180
                            value_175 = None
                        value_181 = local_t2p_l1015_0e45ce844a_141
                        value_182 = value_181
                        if math.isnan(value_182):
                            value_182 = 0
                        elif math.isinf(value_182):
                            value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
                        else:
                            value_182 = int(value_182)
                        value_183 = int(value_182) & ((1 << 64) - 1)
                        value_184 = local_t2p_l1017_9476119c8e_170
                        if value_174 is not None:
                            raise value_174
                        if value_183 < 0 or value_183 >= len(value_175.cells):
                            raise PortableFault(1, None)
                        value_175.cells[value_183].value = value_184
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_185 = local_t2p_l1006_14395d4aad_0.get()
                        _stmt_stack[-1].append(value_185)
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
                        value_189 = local_t2p_l1017_9476119c8e_170
                        value_190 = value_188.capacity
                        try:
                            value_188.cells.append(_Cell(value_189))
                            value_191 = len(value_188.cells)
                            value_188.capacity = value_190 if value_191 <= value_190 else max(value_191, max(1, value_190 * 2))
                            if value_188.capacity != value_190:
                                value_188.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c = False
def fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, local_t2p_l1069_35e641afb9_0, local_t2p_l1070_222e61ecf2_1):
    "Generated function: fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c"
    global _linked_fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c = True
    with state._heap.frame(state, (local_t2p_l1069_35e641afb9_0, local_t2p_l1070_222e61ecf2_1,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _descriptor_index.get_string(local_t2p_l1069_35e641afb9_0, local_t2p_l1070_222e61ecf2_1)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1069_35e641afb9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1069_35e641afb9_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l1070_222e61ecf2_1.get()
                        value_10 = value_9
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l1069_35e641afb9_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_8, value_12, value_15)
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
                value_17 = local_t2p_l1069_35e641afb9_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1070_222e61ecf2_1.get()
                value_21 = value_20
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                _stmt_stack[-1].append(value_22)
                state._heap.poll()
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_23)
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

_linked_fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587 = False
def fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, local_t2p_l1123_ac5b5e871f_0, local_t2p_l1124_23445257a5_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587"
    global _linked_fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587 = True
    with state._heap.frame(state, (local_t2p_l1123_ac5b5e871f_0, local_t2p_l1124_23445257a5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1124_23445257a5_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 4
                if value_5:
                    try:
                        value_6 = -(2.0)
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
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1124_23445257a5_1.get()
                _stmt_stack[-1].append(value_7)
                if value_7.tag != 4:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_9)
                local_t2p_l1125_d5b13939e9_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1125_d5b13939e9_10
                value_13 = value_12 >= 0.0
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1125_d5b13939e9_10
                        value_15 = local_t2p_l1123_ac5b5e871f_0.get()
                        _stmt_stack[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                        value_18 = value_14 < value_17
                        if value_18:
                            value_20 = local_t2p_l1125_d5b13939e9_10
                            value_19 = value_20
                        else:
                            value_21 = -(1.0)
                            value_19 = value_21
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
                    try:
                        value_22 = local_t2p_l1124_23445257a5_1.get()
                        if value_22.tag != 4:
                            raise PortableFault(1, None)
                        value_23 = value_22._read(0)
                        value_24 = value_23.encode('utf-16-le')
                        def value_25(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_26 = value_25(value_24)
                        local_t2p_l1126_0bb08889cf_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l1126_0bb08889cf_26)
                    value_29 = value_28
                local_t2p_l1127_4f25995696_29 = value_29
                _roots.scopes[-1].append(local_t2p_l1127_4f25995696_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l1127_4f25995696_29
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = len(value_32.cells)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = float(value_34)
                value_36 = value_35 == 0.0
                if value_36:
                    value_37 = 0.0
                else:
                    value_38 = local_t2p_l1127_4f25995696_29
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = 0.0
                    if math.isnan(value_40):
                        value_40 = 0
                    elif math.isinf(value_40):
                        value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                    else:
                        value_40 = int(value_40)
                    value_41 = int(value_40) & ((1 << 64) - 1)
                    if value_41 < 0 or value_41 >= len(value_39.cells):
                        raise PortableFault(1, None)
                    value_42 = value_39.cells[value_41].get()
                    value_37 = value_42
                local_t2p_l1128_a1f5f07b7e_42 = value_37
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l1128_a1f5f07b7e_42
                value_45 = value_44 < 48.0
                value_46 = value_45
                if not value_45:
                    value_47 = local_t2p_l1128_a1f5f07b7e_42
                    value_48 = value_47 > 57.0
                    value_46 = value_48
                value_49 = value_46
                if value_46:
                    value_50 = local_t2p_l1128_a1f5f07b7e_42
                    value_51 = value_50 != 45.0
                    value_49 = value_51
                value_52 = value_49
                if value_49:
                    value_53 = local_t2p_l1128_a1f5f07b7e_42
                    value_54 = value_53 != 73.0
                    value_52 = value_54
                value_55 = value_52
                if value_52:
                    value_56 = local_t2p_l1128_a1f5f07b7e_42
                    value_57 = value_56 != 78.0
                    value_55 = value_57
                if value_55:
                    try:
                        value_58 = -(2.0)
                        return value_58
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
                value_59 = local_t2p_l1124_23445257a5_1.get()
                _stmt_stack[-1].append(value_59)
                if value_59.tag != 4:
                    raise PortableFault(1, None)
                value_60 = value_59._read(0)
                value_61 = value_60 == "-0"
                value_62 = value_61
                if not value_61:
                    value_63 = local_t2p_l1124_23445257a5_1.get()
                    _stmt_stack[-1].append(value_63)
                    value_64 = _storage._copy_722c8d56560652(value_63, False)
                    _stmt_stack[-1].append(value_64)
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_65)
                    value_67 = value_66
                    value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_67,))
                    _stmt_stack[-1].append(value_68)
                    state._heap.poll()
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_69)
                    value_71 = local_t2p_l1124_23445257a5_1.get()
                    _stmt_stack[-1].append(value_71)
                    if value_71.tag != 4:
                        raise PortableFault(1, None)
                    value_72 = value_71._read(0)
                    value_73 = value_70 == value_72
                    value_62 = value_73
                if value_62:
                    value_75 = -(1.0)
                    value_74 = value_75
                else:
                    value_76 = -(2.0)
                    value_74 = value_76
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayDefineData_56705____c2d54ae514 = False
def fn_t2p_rt_core_ts_arrayDefineData_56705____c2d54ae514(state, local_t2p_l1182_251035fd7c_0, local_t2p_l1183_8fe28f77ba_1, local_t2p_l1184_b10d0301a2_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_arrayDefineData_56705____c2d54ae514"
    global _linked_fn_t2p_rt_core_ts_arrayDefineData_56705____c2d54ae514, unit_232313f05355, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayDefineData_56705____c2d54ae514:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayDefineData_56705____c2d54ae514 = True
    with state._heap.frame(state, (local_t2p_l1182_251035fd7c_0, local_t2p_l1183_8fe28f77ba_1, local_t2p_l1184_b10d0301a2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l1182_251035fd7c_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
                value_7 = _storage._copy_bd2038ed2e069f(value_6, False)
                local_t2p_l1185_7b73861719_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1185_7b73861719_7)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1185_7b73861719_7
                value_10 = _storage._read_tag_bd2038ed2e069f(value_9, _roots.operands[-1])
                value_11 = value_10 != 3
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: missing array storage")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_12)
                        _stmt_stack[-1].append(value_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
            try:
                value_14 = local_t2p_l1183_8fe28f77ba_1.get()
                value_15 = local_t2p_l1185_7b73861719_7
                if value_15.tag != 3:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                value_21 = value_14 < value_20
                value_22 = value_21
                if value_21:
                    value_23 = local_t2p_l1185_7b73861719_7
                    if value_23.tag != 3:
                        raise PortableFault(1, None)
                    value_24 = value_23._read(1)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    value_26 = local_t2p_l1183_8fe28f77ba_1.get()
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
                    value_22 = value_29
                local_t2p_l1186_950a6d2e5f_29 = value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l1182_251035fd7c_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                with _roots.heap.scope_context:
                    try:
                        value_33 = local_t2p_l1183_8fe28f77ba_1.get()
                        local_t2p_l1187_2a81d63ded_33 = value_33
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l1187_2a81d63ded_33
                    value_36 = value_35 == 0.0
                    if value_36:
                        value_37 = "0"
                    else:
                        value_38 = local_t2p_l1187_2a81d63ded_33
                        value_39 = _roots.keep(_t2p_float_text(value_38, 64, "Decimal"))
                        value_37 = value_39
                    value_40 = _roots.keep(value_37)
                value_41 = "" + value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_32, value_42)
                local_t2p_l1188_6e0034f751_43 = value_43
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l1186_950a6d2e5f_29
                value_46 = value_45
                if value_45:
                    value_47 = local_t2p_l1185_7b73861719_7
                    if value_47.tag != 3:
                        raise PortableFault(1, None)
                    value_48 = value_47._read(2)
                    _stmt_stack[-1].append(value_48)
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48.get()
                    _stmt_stack[-1].append(value_49)
                    value_50 = (value_49._fields[3].get() if value_49._addressed & (1 << 3) else value_49._fields[3])
                    value_46 = value_50
                value_51 = value_46
                if not value_46:
                    value_52 = local_t2p_l1188_6e0034f751_43
                    value_53 = value_52 >= 0.0
                    value_54 = value_53
                    if value_53:
                        value_55 = local_t2p_l1182_251035fd7c_0.get()
                        _stmt_stack[-1].append(value_55)
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
                        _stmt_stack[-1].append(value_57)
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_58 = value_57.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l1188_6e0034f751_43
                        value_60 = value_59
                        if math.isnan(value_60):
                            value_60 = 0
                        elif math.isinf(value_60):
                            value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                        else:
                            value_60 = int(value_60)
                        value_61 = int(value_60) & ((1 << 64) - 1)
                        if value_61 < 0 or value_61 >= len(value_58.cells):
                            raise PortableFault(1, None)
                        value_62 = value_58.cells[value_61].get()
                        _stmt_stack[-1].append(value_62)
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = (value_63._fields[7].get() if value_63._addressed & (1 << 7) else value_63._fields[7])
                        value_65 = not (value_64)
                        value_54 = value_65
                    value_51 = value_54
                if value_51:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_66 = local_t2p_l1183_8fe28f77ba_1.get()
                                local_t2p_l1189_3bb59b895a_66 = value_66
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = local_t2p_l1189_3bb59b895a_66
                            value_69 = value_68 == 0.0
                            if value_69:
                                value_70 = "0"
                            else:
                                value_71 = local_t2p_l1189_3bb59b895a_66
                                value_72 = _roots.keep(_t2p_float_text(value_71, 64, "Decimal"))
                                value_70 = value_72
                            value_73 = _roots.keep(value_70)
                        value_74 = value_73 + ""
                        value_75 = "Cannot redefine property: " + value_74
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_76)
                        _stmt_stack[-1].append(value_77)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_78 = local_t2p_l1183_8fe28f77ba_1.get()
                value_79 = local_t2p_l1185_7b73861719_7
                if value_79.tag != 3:
                    raise PortableFault(1, None)
                value_80 = value_79._read(2)
                _stmt_stack[-1].append(value_80)
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _stmt_stack[-1].append(value_81)
                value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                value_83 = value_78 >= value_82
                value_84 = value_83
                if value_83:
                    value_85 = local_t2p_l1185_7b73861719_7
                    if value_85.tag != 3:
                        raise PortableFault(1, None)
                    value_86 = value_85._read(2)
                    _stmt_stack[-1].append(value_86)
                    if value_86 is None:
                        raise PortableFault(1, None)
                    value_87 = value_86.get()
                    _stmt_stack[-1].append(value_87)
                    value_88 = (value_87._fields[4].get() if value_87._addressed & (1 << 4) else value_87._fields[4])
                    value_89 = not (value_88)
                    value_84 = value_89
                if value_84:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_90 = local_t2p_l1183_8fe28f77ba_1.get()
                                local_t2p_l1190_7168b3a1f4_90 = value_90
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_92 = local_t2p_l1190_7168b3a1f4_90
                            value_93 = value_92 == 0.0
                            if value_93:
                                value_94 = "0"
                            else:
                                value_95 = local_t2p_l1190_7168b3a1f4_90
                                value_96 = _roots.keep(_t2p_float_text(value_95, 64, "Decimal"))
                                value_94 = value_96
                            value_97 = _roots.keep(value_94)
                        value_98 = value_97 + ", object is not extensible"
                        value_99 = "Cannot define property " + value_98
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_100)
                        _stmt_stack[-1].append(value_101)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_102 = local_t2p_l1186_950a6d2e5f_29
                value_103 = not (value_102)
                value_104 = value_103
                if value_103:
                    value_105 = local_t2p_l1188_6e0034f751_43
                    value_106 = value_105 < 0.0
                    value_104 = value_106
                value_107 = value_104
                if value_104:
                    value_108 = local_t2p_l1182_251035fd7c_0.get()
                    _stmt_stack[-1].append(value_108)
                    if value_108 is None:
                        raise PortableFault(1, None)
                    value_109 = value_108.get()
                    _stmt_stack[-1].append(value_109)
                    value_110 = (value_109._fields[9].get() if value_109._addressed & (1 << 9) else value_109._fields[9])
                    value_111 = not (value_110)
                    value_107 = value_111
                if value_107:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_112 = local_t2p_l1183_8fe28f77ba_1.get()
                                local_t2p_l1191_f17017950f_112 = value_112
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_114 = local_t2p_l1191_f17017950f_112
                            value_115 = value_114 == 0.0
                            if value_115:
                                value_116 = "0"
                            else:
                                value_117 = local_t2p_l1191_f17017950f_112
                                value_118 = _roots.keep(_t2p_float_text(value_117, 64, "Decimal"))
                                value_116 = value_118
                            value_119 = _roots.keep(value_116)
                        value_120 = value_119 + ", object is not extensible"
                        value_121 = "Cannot define property " + value_120
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_122)
                        _stmt_stack[-1].append(value_123)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
            with _roots.heap.statement_context:
                value_124 = local_t2p_l1188_6e0034f751_43
                value_125 = value_124 >= 0.0
                if value_125:
                    _stmt_stack.append([])
                    try:
                        value_126 = None
                        try:
                            value_128 = local_t2p_l1182_251035fd7c_0.get()
                            _stmt_stack[-1].append(value_128)
                            if value_128 is None:
                                raise PortableFault(1, None)
                            value_129 = value_128.get()
                            _stmt_stack[-1].append(value_129)
                            value_130 = (value_129._fields[3].get() if value_129._addressed & (1 << 3) else value_129._fields[3])
                            _stmt_stack[-1].append(value_130)
                            if value_130 is None:
                                raise PortableFault(1, None)
                            value_131 = value_130.get()
                            _stmt_stack[-1].append(value_131)
                            value_127 = value_131
                        except PortableFault as value_132:
                            value_126 = value_132
                            value_127 = None
                        value_133 = local_t2p_l1188_6e0034f751_43
                        value_134 = value_133
                        if math.isnan(value_134):
                            value_134 = 0
                        elif math.isinf(value_134):
                            value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                        else:
                            value_134 = int(value_134)
                        value_135 = int(value_134) & ((1 << 64) - 1)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_136 = local_t2p_l1183_8fe28f77ba_1.get()
                                        local_t2p_l1192_c7aab0fa79_136 = value_136
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_138 = local_t2p_l1192_c7aab0fa79_136
                                    value_139 = value_138 == 0.0
                                    if value_139:
                                        value_140 = "0"
                                    else:
                                        value_141 = local_t2p_l1192_c7aab0fa79_136
                                        value_142 = _roots.keep(_t2p_float_text(value_141, 64, "Decimal"))
                                        value_140 = value_142
                                    value_143 = _roots.keep(value_140)
                                value_144 = "" + value_143
                                value_145 = value_144
                                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
                                _stmt_stack[-1].append(value_146)
                                state._heap.poll()
                                value_147 = local_t2p_l1184_b10d0301a2_2.get()
                                _stmt_stack[-1].append(value_147)
                                value_148 = _storage._copy_722c8d56560652(value_147, False)
                                _stmt_stack[-1].append(value_148)
                                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_149)
                                state._heap.poll()
                                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_150)
                                state._heap.poll()
                                value_151 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_146, value_148, value_149, value_150, False, True, True, True, ""))
                                local_t2p_l1193_dbd913d0dd_151 = _roots.bind(_Cell(value_151))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_153 = _roots.keep(local_t2p_l1193_dbd913d0dd_151)
                            value_154 = value_153
                        if value_126 is not None:
                            raise value_126
                        if value_135 < 0 or value_135 >= len(value_127.cells):
                            raise PortableFault(1, None)
                        value_127.cells[value_135].value = value_154
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        value_155 = local_t2p_l1183_8fe28f77ba_1.get()
                        value_156 = local_t2p_l1185_7b73861719_7
                        if value_156.tag != 3:
                            raise PortableFault(1, None)
                        value_157 = value_156._read(0)
                        _stmt_stack[-1].append(value_157)
                        if value_157 is None:
                            raise PortableFault(1, None)
                        value_158 = value_157.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = len(value_158.cells)
                        value_160 = int(value_159) & ((1 << 64) - 1)
                        value_161 = float(value_160)
                        value_162 = value_155 < value_161
                        if value_162:
                            try:
                                value_163 = None
                                try:
                                    value_165 = local_t2p_l1185_7b73861719_7
                                    if value_165.tag != 3:
                                        raise PortableFault(1, None)
                                    value_166 = value_165._read(0)
                                    if value_166 is None:
                                        raise PortableFault(1, None)
                                    value_167 = value_166.get()
                                    value_164 = value_167
                                except PortableFault as value_168:
                                    value_163 = value_168
                                    value_164 = None
                                value_169 = local_t2p_l1183_8fe28f77ba_1.get()
                                value_170 = value_169
                                if math.isnan(value_170):
                                    value_170 = 0
                                elif math.isinf(value_170):
                                    value_170 = ((1 << 64) - 1) if value_170 > 0 else 0
                                else:
                                    value_170 = int(value_170)
                                value_171 = int(value_170) & ((1 << 64) - 1)
                                value_172 = local_t2p_l1184_b10d0301a2_2.get()
                                value_173 = _storage._copy_722c8d56560652(value_172, False)
                                if value_163 is not None:
                                    raise value_163
                                if value_171 < 0 or value_171 >= len(value_164.cells):
                                    raise PortableFault(1, None)
                                value_164.cells[value_171].value = _storage._store_722c8d56560652(value_164.cells[value_171].value, value_173)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_174 = None
                                try:
                                    value_176 = local_t2p_l1185_7b73861719_7
                                    if value_176.tag != 3:
                                        raise PortableFault(1, None)
                                    value_177 = value_176._read(1)
                                    if value_177 is None:
                                        raise PortableFault(1, None)
                                    value_178 = value_177.get()
                                    value_175 = value_178
                                except PortableFault as value_179:
                                    value_174 = value_179
                                    value_175 = None
                                value_180 = local_t2p_l1183_8fe28f77ba_1.get()
                                value_181 = value_180
                                if math.isnan(value_181):
                                    value_181 = 0
                                elif math.isinf(value_181):
                                    value_181 = ((1 << 64) - 1) if value_181 > 0 else 0
                                else:
                                    value_181 = int(value_181)
                                value_182 = int(value_181) & ((1 << 64) - 1)
                                if value_174 is not None:
                                    raise value_174
                                if value_182 < 0 or value_182 >= len(value_175.cells):
                                    raise PortableFault(1, None)
                                value_175.cells[value_182].value = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            with _roots.heap.statement_context:
                                value_183 = local_t2p_l1183_8fe28f77ba_1.get()
                                value_184 = local_t2p_l1185_7b73861719_7
                                if value_184.tag != 3:
                                    raise PortableFault(1, None)
                                value_185 = value_184._read(0)
                                _stmt_stack[-1].append(value_185)
                                if value_185 is None:
                                    raise PortableFault(1, None)
                                value_186 = value_185.get()
                                _stmt_stack[-1].append(value_186)
                                value_187 = len(value_186.cells)
                                value_188 = int(value_187) & ((1 << 64) - 1)
                                value_189 = float(value_188)
                                value_190 = value_183 == value_189
                                if value_190:
                                    _stmt_stack.append([])
                                    try:
                                        value_191 = local_t2p_l1185_7b73861719_7
                                        if value_191.tag != 3:
                                            raise PortableFault(1, None)
                                        value_192 = value_191._read(0)
                                        _stmt_stack[-1].append(value_192)
                                        if value_192 is None:
                                            raise PortableFault(1, None)
                                        value_193 = value_192.get()
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = local_t2p_l1184_b10d0301a2_2.get()
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = _storage._copy_722c8d56560652(value_194, False)
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = value_193.capacity
                                        try:
                                            value_193.cells.append(_Cell(value_195))
                                            value_197 = len(value_193.cells)
                                            value_193.capacity = value_196 if value_197 <= value_196 else max(value_197, max(1, value_196 * 2))
                                            if value_193.capacity != value_196:
                                                value_193.owner = object()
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
                                        value_198 = local_t2p_l1185_7b73861719_7
                                        if value_198.tag != 3:
                                            raise PortableFault(1, None)
                                        value_199 = value_198._read(1)
                                        _stmt_stack[-1].append(value_199)
                                        if value_199 is None:
                                            raise PortableFault(1, None)
                                        value_200 = value_199.get()
                                        _stmt_stack[-1].append(value_200)
                                        value_201 = value_200.capacity
                                        try:
                                            value_200.cells.append(_Cell(True))
                                            value_202 = len(value_200.cells)
                                            value_200.capacity = value_201 if value_202 <= value_201 else max(value_202, max(1, value_201 * 2))
                                            if value_200.capacity != value_201:
                                                value_200.owner = object()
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
                                    with _roots.heap.statement_context:
                                        value_203 = local_t2p_l1182_251035fd7c_0.get()
                                        _stmt_stack[-1].append(value_203)
                                        if value_203 is None:
                                            raise PortableFault(1, None)
                                        value_204 = value_203.get()
                                        _stmt_stack[-1].append(value_204)
                                        value_205 = (value_204._fields[3].get() if value_204._addressed & (1 << 3) else value_204._fields[3])
                                        _stmt_stack[-1].append(value_205)
                                        if value_205 is None:
                                            raise PortableFault(1, None)
                                        value_206 = value_205.get()
                                        _stmt_stack[-1].append(value_206)
                                        def value_207():
                                            nonlocal local_t2p_l1186_950a6d2e5f_29, local_t2p_l1188_6e0034f751_43
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_208 = local_t2p_l1183_8fe28f77ba_1.get()
                                                            local_t2p_l1194_eb8a6869ea_208 = value_208
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_210 = local_t2p_l1194_eb8a6869ea_208
                                                        value_211 = value_210 == 0.0
                                                        if value_211:
                                                            value_212 = "0"
                                                        else:
                                                            value_213 = local_t2p_l1194_eb8a6869ea_208
                                                            value_214 = _roots.keep(_t2p_float_text(value_213, 64, "Decimal"))
                                                            value_212 = value_214
                                                        value_215 = _roots.keep(value_212)
                                                    value_216 = "" + value_215
                                                    value_217 = value_216
                                                    value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_217,))
                                                    _stmt_stack[-1].append(value_218)
                                                    state._heap.poll()
                                                    value_219 = local_t2p_l1184_b10d0301a2_2.get()
                                                    _stmt_stack[-1].append(value_219)
                                                    value_220 = _storage._copy_722c8d56560652(value_219, False)
                                                    _stmt_stack[-1].append(value_220)
                                                    value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_221)
                                                    state._heap.poll()
                                                    value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_222)
                                                    state._heap.poll()
                                                    value_223 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_218, value_220, value_221, value_222, False, True, True, True, ""))
                                                    local_t2p_l1195_3eea0226e0_223 = _roots.bind(_Cell(value_223))
                                                value_225 = _roots.keep(local_t2p_l1195_3eea0226e0_223)
                                                value_226 = value_225
                                            return value_226
                                        value_227 = _roots.keep(value_207())
                                        value_228 = value_206.capacity
                                        try:
                                            value_206.cells.append(_Cell(value_227))
                                            value_229 = len(value_206.cells)
                                            value_206.capacity = value_228 if value_229 <= value_228 else max(value_229, max(1, value_228 * 2))
                                            if value_206.capacity != value_228:
                                                value_206.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
            _stmt_stack.append([])
            try:
                value_230 = local_t2p_l1183_8fe28f77ba_1.get()
                value_231 = local_t2p_l1185_7b73861719_7
                if value_231.tag != 3:
                    raise PortableFault(1, None)
                value_232 = value_231._read(2)
                _stmt_stack[-1].append(value_232)
                if value_232 is None:
                    raise PortableFault(1, None)
                value_233 = value_232.get()
                _stmt_stack[-1].append(value_233)
                value_234 = (value_233._fields[0].get() if value_233._addressed & (1 << 0) else value_233._fields[0])
                value_235 = value_230 > value_234
                if value_235:
                    try:
                        value_236 = None
                        try:
                            value_238 = local_t2p_l1185_7b73861719_7
                            if value_238.tag != 3:
                                raise PortableFault(1, None)
                            value_239 = value_238._read(2)
                            if value_239 is None:
                                raise PortableFault(1, None)
                            value_240 = value_239.get()
                            value_237 = value_240
                        except PortableFault as value_241:
                            value_236 = value_241
                            value_237 = None
                        if value_236 is not None:
                            raise value_236
                        value_237._cell(1).value = False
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
                value_242 = local_t2p_l1183_8fe28f77ba_1.get()
                value_243 = local_t2p_l1185_7b73861719_7
                if value_243.tag != 3:
                    raise PortableFault(1, None)
                value_244 = value_243._read(2)
                _stmt_stack[-1].append(value_244)
                if value_244 is None:
                    raise PortableFault(1, None)
                value_245 = value_244.get()
                _stmt_stack[-1].append(value_245)
                value_246 = (value_245._fields[0].get() if value_245._addressed & (1 << 0) else value_245._fields[0])
                value_247 = value_242 >= value_246
                if value_247:
                    try:
                        value_248 = None
                        try:
                            value_250 = local_t2p_l1185_7b73861719_7
                            if value_250.tag != 3:
                                raise PortableFault(1, None)
                            value_251 = value_250._read(2)
                            if value_251 is None:
                                raise PortableFault(1, None)
                            value_252 = value_251.get()
                            value_249 = value_252
                        except PortableFault as value_253:
                            value_248 = value_253
                            value_249 = None
                        value_254 = local_t2p_l1183_8fe28f77ba_1.get()
                        value_255 = value_254 + 1.0
                        if value_248 is not None:
                            raise value_248
                        value_249._cell(0).value = value_255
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

_linked_fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1 = False
def fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1(state, local_t2p_l1446_00fdbe6111_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1"
    global _linked_fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1 = True
    with state._heap.frame(state, (local_t2p_l1446_00fdbe6111_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1446_00fdbe6111_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 != 7
                value_5 = value_4
                if not value_4:
                    value_6 = state.global_t2p_rt_core_ts_sourceDerivedClasses_8620_8b8f53a77c.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = local_t2p_l1446_00fdbe6111_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7.tag != 7:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _stmt_stack[-1].append(value_8)
                    if not isinstance(value_6, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_6.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
                    value_9 = id(value_8) in value_6.entries
                    value_10 = not (value_9)
                    value_5 = value_10
                if value_5:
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
                value_11 = local_t2p_l1446_00fdbe6111_0.get()
                if value_11.tag != 7:
                    raise PortableFault(1, None)
                value_12 = value_11._read(0)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
                value_15 = _storage._copy_bd2038ed2e069f(value_14, False)
                local_t2p_l1447_d40dc0db3a_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1447_d40dc0db3a_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1447_d40dc0db3a_15
                value_18 = _storage._read_tag_bd2038ed2e069f(value_17, _roots.operands[-1])
                value_19 = value_18 == 11
                if value_19:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l1447_d40dc0db3a_15
                            if value_20.tag != 11:
                                raise PortableFault(1, None)
                            value_21 = value_20._read(2)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _storage._read_tag_722c8d56560652(value_21, _roots.operands[-1])
                            value_23 = value_22 == 7
                            if value_23:
                                value_25 = local_t2p_l1447_d40dc0db3a_15
                                if value_25.tag != 11:
                                    raise PortableFault(1, None)
                                value_26 = value_25._read(2)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _storage._copy_722c8d56560652(value_26, False)
                                _stmt_stack[-1].append(value_27)
                                value_24 = value_27
                            else:
                                value_28 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_29)
                                _stmt_stack[-1].append(value_30)
                                value_24 = value_30
                            local_t2p_l1448_57f6fbc394_30 = value_24
                            _roots.scopes[-1].append(local_t2p_l1448_57f6fbc394_30)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l1446_00fdbe6111_0.get()
                            _stmt_stack[-1].append(value_32)
                            if value_32.tag != 7:
                                raise PortableFault(1, None)
                            value_33 = value_32._read(0)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l1448_57f6fbc394_30
                            value_38 = _storage._copy_722c8d56560652(value_37, False)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_36, value_39)
                            value_41 = not (value_40)
                            if value_41:
                                _stmt_stack.append([])
                                try:
                                    value_42 = _Cell("t2p: changed source superclass needs its dynamic constructor selection protocol")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_42)
                                    _stmt_stack[-1].append(value_43)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_requireDerivedPrototype_8_4242a1dd95 = False
def fn_t2p_rt_core_ts_requireDerivedPrototype_8_4242a1dd95(state, local_t2p_l1449_bccc8241d6_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_requireDerivedPrototype_8_4242a1dd95"
    global _linked_fn_t2p_rt_core_ts_requireDerivedPrototype_8_4242a1dd95, unit_232313f05355, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_requireDerivedPrototype_8_4242a1dd95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_requireDerivedPrototype_8_4242a1dd95 = True
    with state._heap.frame(state, (local_t2p_l1449_bccc8241d6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1449_bccc8241d6_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l1449_bccc8241d6_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 7:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._read_tag_bd2038ed2e069f(value_9, _roots.operands[-1])
                    value_11 = value_10 != 1
                    value_5 = value_11
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1449_bccc8241d6_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12.tag != 7:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("prototype")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_14, value_15)
                        local_t2p_l1450_b5967a632e_16 = value_16
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1450_b5967a632e_16
                        value_19 = value_18 >= 0.0
                        if value_19:
                            with _roots.heap.scope_context:
                                try:
                                    value_20 = local_t2p_l1449_bccc8241d6_0.get()
                                    if value_20.tag != 7:
                                        raise PortableFault(1, None)
                                    value_21 = value_20._read(0)
                                    if value_21 is None:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.get()
                                    value_23 = (value_22._fields[3].get() if value_22._addressed & (1 << 3) else value_22._fields[3])
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = local_t2p_l1450_b5967a632e_16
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
                                    local_t2p_l1451_1d76c18c75_28 = value_28
                                    _roots.scopes[-1].append(local_t2p_l1451_1d76c18c75_28)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l1451_1d76c18c75_28
                                    if value_30 is None:
                                        raise PortableFault(1, None)
                                    value_31 = value_30.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
                                    value_33 = not (value_32)
                                    value_34 = value_33
                                    if value_33:
                                        value_35 = local_t2p_l1451_1d76c18c75_28
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = (value_36._fields[7].get() if value_36._addressed & (1 << 7) else value_36._fields[7])
                                        value_38 = not (value_37)
                                        value_34 = value_38
                                    value_39 = value_34
                                    if value_34:
                                        value_40 = local_t2p_l1451_1d76c18c75_28
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = (value_41._fields[6].get() if value_41._addressed & (1 << 6) else value_41._fields[6])
                                        value_43 = not (value_42)
                                        value_39 = value_43
                                    value_44 = value_39
                                    if value_39:
                                        value_45 = local_t2p_l1451_1d76c18c75_28
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_46 = value_45.get()
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = (value_46._fields[8].get() if value_46._addressed & (1 << 8) else value_46._fields[8])
                                        value_48 = value_47 == ""
                                        value_44 = value_48
                                    value_49 = value_44
                                    if value_44:
                                        value_50 = local_t2p_l1451_1d76c18c75_28
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_51 = value_50.get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _storage._read_tag_722c8d56560652(value_52, _roots.operands[-1])
                                        value_54 = value_53 == 7
                                        value_49 = value_54
                                    if value_49:
                                        def value_55():
                                            nonlocal local_t2p_l1450_b5967a632e_16
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_55()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_56 = _Cell("t2p: derived construction needs an immutable own newTarget prototype until delayed allocation is admitted")
                _stmt_stack[-1].append(value_56)
                value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_56)
                _stmt_stack[-1].append(value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_installErrorStack_108939__c6428cc8b7 = False
def fn_t2p_rt_core_ts_installErrorStack_108939__c6428cc8b7(state, local_t2p_l1612_1332455529_0, local_t2p_l1613_74a1aac59d_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_installErrorStack_108939__c6428cc8b7"
    global _linked_fn_t2p_rt_core_ts_installErrorStack_108939__c6428cc8b7, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_installErrorStack_108939__c6428cc8b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_installErrorStack_108939__c6428cc8b7 = True
    with state._heap.frame(state, (local_t2p_l1612_1332455529_0, local_t2p_l1613_74a1aac59d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1612_1332455529_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1613_74a1aac59d_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                state._heap.poll()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l1614_dc3e676bc8_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l1614_dc3e676bc8_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_installStackSlot_108324___297dc06d33(state, value_4, value_5, value_8, value_10, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb = False
def fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb(state, local_t2p_l1626_4b7331ba58_0):
    "Generated function: fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb"
    global _linked_fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb, unit_4d89f1d7a209, unit_51fda80c043a, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb = True
    with state._heap.frame(state, (local_t2p_l1626_4b7331ba58_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1626_4b7331ba58_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5(state, value_3, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1627_840b758a66_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1627_840b758a66_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1627_840b758a66_9
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("prototype")
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1628_92e2eb1007_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1628_92e2eb1007_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1628_92e2eb1007_15
                value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                value_19 = value_18 == 7
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l1628_92e2eb1007_15
                        if value_20.tag != 7:
                            raise PortableFault(1, None)
                        value_21 = value_20._read(0)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("name")
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1626_4b7331ba58_0.get()
                        value_25 = value_24
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(True)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(True)
                        _stmt_stack[-1].append(value_30)
                        value_31 = fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_22, value_23, value_27, value_28, value_29, value_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l1628_92e2eb1007_15
                        if value_32.tag != 7:
                            raise PortableFault(1, None)
                        value_33 = value_32._read(0)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("message")
                        _stmt_stack[-1].append(value_35)
                        value_36 = ""
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(False)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(True)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(True)
                        _stmt_stack[-1].append(value_41)
                        value_42 = fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_34, value_35, value_38, value_39, value_40, value_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_43 = local_t2p_l1627_840b758a66_9
                value_44 = _storage._read_tag_722c8d56560652(value_43, _roots.operands[-1])
                value_45 = value_44 == 7
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l1627_840b758a66_9
                        if value_46.tag != 7:
                            raise PortableFault(1, None)
                        value_47 = value_46._read(0)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l1626_4b7331ba58_0.get()
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_48, value_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_52 = local_t2p_l1627_840b758a66_9
                value_53 = _storage._copy_722c8d56560652(value_52, False)
                _roots.operands[0].append(value_53)
                return value_53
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

_linked_fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07 = False
def fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07(state, local_t2p_l1629_225115dc4e_0, local_t2p_l1630_53c0918757_1):
    "Generated function: fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07"
    global _linked_fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07 = True
    with state._heap.frame(state, (local_t2p_l1629_225115dc4e_0, local_t2p_l1630_53c0918757_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1629_225115dc4e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1630_53c0918757_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(2.0)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _roots.keep(_Vector([value_10], 1))
                        local_t2p_l1631_2c12d76c13_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l1631_2c12d76c13_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1(state, value_5, value_15)
                _stmt_stack[-1].append(value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1629_225115dc4e_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                value_19 = value_18 == 7
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l1629_225115dc4e_0.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20.tag != 7:
                            raise PortableFault(1, None)
                        value_21 = value_20._read(0)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("error")
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1630_53c0918757_1.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(0.0)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(True)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(True)
                        _stmt_stack[-1].append(value_31)
                        value_32 = fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_22, value_23, value_28, value_29, value_30, value_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l1629_225115dc4e_0.get()
                        _stmt_stack[-1].append(value_33)
                        if value_33.tag != 7:
                            raise PortableFault(1, None)
                        value_34 = value_33._read(0)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("suppressed")
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l1630_53c0918757_1.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(1.0)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(False)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(True)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(True)
                        _stmt_stack[-1].append(value_44)
                        value_45 = fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_35, value_36, value_41, value_42, value_43, value_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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

_linked_fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de = False
def fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, local_t2p_l1662_2eeae88397_0, local_t2p_l1663_6fcafa651f_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de"
    global _linked_fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de = True
    with state._heap.frame(state, (local_t2p_l1662_2eeae88397_0, local_t2p_l1663_6fcafa651f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_3 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_3:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_4 = local_t2p_l1662_2eeae88397_0.get()
                                _stmt_stack[-1].append(value_4)
                                value_5 = _storage._copy_722c8d56560652(value_4, False)
                                _stmt_stack[-1].append(value_5)
                                value_6 = _Cell(value_5)
                                _stmt_stack[-1].append(value_6)
                                value_7 = local_t2p_l1663_6fcafa651f_1.get()
                                _stmt_stack[-1].append(value_7)
                                value_8 = _storage._copy_722c8d56560652(value_7, False)
                                _stmt_stack[-1].append(value_8)
                                value_9 = _Cell(value_8)
                                _stmt_stack[-1].append(value_9)
                                value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPrimitiveEqual_116942___1296138085(state, value_6, value_9)
                                if value_10:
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
                                value_11 = local_t2p_l1662_2eeae88397_0.get()
                                _stmt_stack[-1].append(value_11)
                                value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                                value_13 = value_12 == 1
                                value_14 = value_13
                                if not value_13:
                                    value_15 = local_t2p_l1662_2eeae88397_0.get()
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _storage._read_tag_722c8d56560652(value_15, _roots.operands[-1])
                                    value_17 = value_16 == 0
                                    value_14 = value_17
                                if value_14:
                                    try:
                                        value_18 = local_t2p_l1663_6fcafa651f_1.get()
                                        value_19 = _storage._read_tag_722c8d56560652(value_18, None)
                                        value_20 = value_19 == 1
                                        value_21 = value_20
                                        if not value_20:
                                            value_22 = local_t2p_l1663_6fcafa651f_1.get()
                                            value_23 = _storage._read_tag_722c8d56560652(value_22, None)
                                            value_24 = value_23 == 0
                                            value_21 = value_24
                                        return value_21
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
                                value_25 = local_t2p_l1663_6fcafa651f_1.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                                value_27 = value_26 == 1
                                value_28 = value_27
                                if not value_27:
                                    value_29 = local_t2p_l1663_6fcafa651f_1.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _storage._read_tag_722c8d56560652(value_29, _roots.operands[-1])
                                    value_31 = value_30 == 0
                                    value_28 = value_31
                                if value_28:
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
                                value_32 = local_t2p_l1662_2eeae88397_0.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = _storage._read_tag_722c8d56560652(value_32, _roots.operands[-1])
                                value_34 = value_33 == 2
                                if value_34:
                                    _stmt_stack.append([])
                                    try:
                                        value_35 = local_t2p_l1662_2eeae88397_0.get()
                                        _stmt_stack[-1].append(value_35)
                                        if value_35.tag != 2:
                                            raise PortableFault(1, None)
                                        value_36 = value_35._read(0)
                                        if value_36:
                                            value_37 = 1.0
                                        else:
                                            value_37 = 0.0
                                        value_38 = value_37
                                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
                                        _stmt_stack[-1].append(value_39)
                                        state._heap.poll()
                                        local_t2p_l1662_2eeae88397_0.value = _storage._store_722c8d56560652(local_t2p_l1662_2eeae88397_0.value, value_39)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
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
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l1663_6fcafa651f_1.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = _storage._read_tag_722c8d56560652(value_40, _roots.operands[-1])
                                value_42 = value_41 == 2
                                if value_42:
                                    _stmt_stack.append([])
                                    try:
                                        value_43 = local_t2p_l1663_6fcafa651f_1.get()
                                        _stmt_stack[-1].append(value_43)
                                        if value_43.tag != 2:
                                            raise PortableFault(1, None)
                                        value_44 = value_43._read(0)
                                        if value_44:
                                            value_45 = 1.0
                                        else:
                                            value_45 = 0.0
                                        value_46 = value_45
                                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_46,))
                                        _stmt_stack[-1].append(value_47)
                                        state._heap.poll()
                                        local_t2p_l1663_6fcafa651f_1.value = _storage._store_722c8d56560652(local_t2p_l1663_6fcafa651f_1.value, value_47)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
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
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l1662_2eeae88397_0.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = _storage._read_tag_722c8d56560652(value_48, _roots.operands[-1])
                                value_50 = value_49 == 3
                                value_51 = value_50
                                if value_50:
                                    value_52 = local_t2p_l1663_6fcafa651f_1.get()
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _storage._read_tag_722c8d56560652(value_52, _roots.operands[-1])
                                    value_54 = value_53 == 4
                                    value_51 = value_54
                                if value_51:
                                    _stmt_stack.append([])
                                    try:
                                        value_55 = local_t2p_l1663_6fcafa651f_1.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _storage._copy_722c8d56560652(value_55, False)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_57)
                                        value_59 = value_58
                                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
                                        _stmt_stack[-1].append(value_60)
                                        state._heap.poll()
                                        local_t2p_l1663_6fcafa651f_1.value = _storage._store_722c8d56560652(local_t2p_l1663_6fcafa651f_1.value, value_60)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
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
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l1662_2eeae88397_0.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = _storage._read_tag_722c8d56560652(value_61, _roots.operands[-1])
                                value_63 = value_62 == 4
                                value_64 = value_63
                                if value_63:
                                    value_65 = local_t2p_l1663_6fcafa651f_1.get()
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _storage._read_tag_722c8d56560652(value_65, _roots.operands[-1])
                                    value_67 = value_66 == 3
                                    value_64 = value_67
                                if value_64:
                                    _stmt_stack.append([])
                                    try:
                                        value_68 = local_t2p_l1662_2eeae88397_0.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _storage._copy_722c8d56560652(value_68, False)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_70)
                                        value_72 = value_71
                                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_72,))
                                        _stmt_stack[-1].append(value_73)
                                        state._heap.poll()
                                        local_t2p_l1662_2eeae88397_0.value = _storage._store_722c8d56560652(local_t2p_l1662_2eeae88397_0.value, value_73)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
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
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_74 = local_t2p_l1662_2eeae88397_0.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = _storage._read_tag_722c8d56560652(value_74, _roots.operands[-1])
                                value_76 = value_75 == 8
                                value_77 = value_76
                                if not value_76:
                                    value_78 = local_t2p_l1663_6fcafa651f_1.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _storage._read_tag_722c8d56560652(value_78, _roots.operands[-1])
                                    value_80 = value_79 == 8
                                    value_77 = value_80
                                if value_77:
                                    with _roots.heap.statement_context:
                                        value_81 = local_t2p_l1662_2eeae88397_0.get()
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = _storage._read_tag_722c8d56560652(value_81, _roots.operands[-1])
                                        value_83 = value_82 == 7
                                        value_84 = value_83
                                        if not value_83:
                                            value_85 = local_t2p_l1663_6fcafa651f_1.get()
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = _storage._read_tag_722c8d56560652(value_85, _roots.operands[-1])
                                            value_87 = value_86 == 7
                                            value_84 = value_87
                                        if value_84:
                                            def value_88():
                                                with _roots.heap.statement_context:
                                                    value_89 = local_t2p_l1662_2eeae88397_0.get()
                                                    _stmt_stack[-1].append(value_89)
                                                    value_90 = _storage._read_tag_722c8d56560652(value_89, _roots.operands[-1])
                                                    value_91 = value_90 == 7
                                                    if value_91:
                                                        with _roots.heap.statement_context:
                                                            value_92 = local_t2p_l1662_2eeae88397_0.get()
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = _storage._copy_722c8d56560652(value_92, False)
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = _Cell(value_93)
                                                            _stmt_stack[-1].append(value_94)
                                                            value_95 = _Cell("default")
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_94, value_95)
                                                            _stmt_stack[-1].append(value_96)
                                                            local_t2p_l1662_2eeae88397_0.value = _storage._store_722c8d56560652(local_t2p_l1662_2eeae88397_0.value, value_96)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_97 = local_t2p_l1663_6fcafa651f_1.get()
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = _storage._copy_722c8d56560652(value_97, False)
                                                            _stmt_stack[-1].append(value_98)
                                                            value_99 = _Cell(value_98)
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = _Cell("default")
                                                            _stmt_stack[-1].append(value_100)
                                                            value_101 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_99, value_100)
                                                            _stmt_stack[-1].append(value_101)
                                                            local_t2p_l1663_6fcafa651f_1.value = _storage._store_722c8d56560652(local_t2p_l1663_6fcafa651f_1.value, value_101)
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
                                            value_88()
                                        else:
                                            pass
                                    _stmt_stack.append([])
                                    try:
                                        value_102 = local_t2p_l1662_2eeae88397_0.get()
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = _storage._copy_722c8d56560652(value_102, False)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = _Cell(value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l1663_6fcafa651f_1.get()
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = _storage._copy_722c8d56560652(value_105, False)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = _Cell(value_106)
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = unit_232313f05355.fn_t2p_rt_core_ts_bigintCompareValues_14377_4e266209cf(state, value_104, value_107)
                                        value_109 = value_108 == 0.0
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
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                value_110 = local_t2p_l1662_2eeae88397_0.get()
                                _stmt_stack[-1].append(value_110)
                                value_111 = _storage._read_tag_722c8d56560652(value_110, _roots.operands[-1])
                                value_112 = value_111 == 7
                                value_113 = value_112
                                if value_112:
                                    value_114 = local_t2p_l1663_6fcafa651f_1.get()
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _storage._read_tag_722c8d56560652(value_114, _roots.operands[-1])
                                    value_116 = value_115 != 7
                                    value_113 = value_116
                                if value_113:
                                    _stmt_stack.append([])
                                    try:
                                        value_117 = local_t2p_l1662_2eeae88397_0.get()
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = _storage._copy_722c8d56560652(value_117, False)
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = _Cell(value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = _Cell("default")
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_119, value_120)
                                        _stmt_stack[-1].append(value_121)
                                        local_t2p_l1662_2eeae88397_0.value = _storage._store_722c8d56560652(local_t2p_l1662_2eeae88397_0.value, value_121)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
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
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_122 = local_t2p_l1663_6fcafa651f_1.get()
                                _stmt_stack[-1].append(value_122)
                                value_123 = _storage._read_tag_722c8d56560652(value_122, _roots.operands[-1])
                                value_124 = value_123 == 7
                                value_125 = value_124
                                if value_124:
                                    value_126 = local_t2p_l1662_2eeae88397_0.get()
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _storage._read_tag_722c8d56560652(value_126, _roots.operands[-1])
                                    value_128 = value_127 != 7
                                    value_125 = value_128
                                if value_125:
                                    _stmt_stack.append([])
                                    try:
                                        value_129 = local_t2p_l1663_6fcafa651f_1.get()
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = _storage._copy_722c8d56560652(value_129, False)
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = _Cell(value_130)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = _Cell("default")
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_131, value_132)
                                        _stmt_stack[-1].append(value_133)
                                        local_t2p_l1663_6fcafa651f_1.value = _storage._store_722c8d56560652(local_t2p_l1663_6fcafa651f_1.value, value_133)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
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
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsDefineComputedMethod_12_3129c41c27 = False
def fn_t2p_rt_core_ts_jsDefineComputedMethod_12_3129c41c27(state, local_t2p_l1737_c8d83a8490_0, local_t2p_l1738_b927b68822_1, local_t2p_l1739_18e2cbe73b_2, local_t2p_l1740_c799d710c8_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineComputedMethod_12_3129c41c27"
    global _linked_fn_t2p_rt_core_ts_jsDefineComputedMethod_12_3129c41c27, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsDefineComputedMethod_12_3129c41c27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsDefineComputedMethod_12_3129c41c27 = True
    with state._heap.frame(state, (local_t2p_l1737_c8d83a8490_0, local_t2p_l1738_b927b68822_1, local_t2p_l1739_18e2cbe73b_2, local_t2p_l1740_c799d710c8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1737_c8d83a8490_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1738_b927b68822_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1739_18e2cbe73b_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1740_c799d710c8_3.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_defineComputedMethod_1303_cc7e05c694(state, value_7, value_10, value_13, value_15, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, local_t2p_l1795_d9fa071600_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb"
    with state._heap.frame(state, (local_t2p_l1795_d9fa071600_0,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _descriptor_index.truthy(local_t2p_l1795_d9fa071600_0)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    value_2 = local_t2p_l1795_d9fa071600_0.get()
                    value_3 = _storage._read_tag_722c8d56560652(value_2, None)
                    local_t2p_l1796_098da13589_3 = value_3
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_5 = local_t2p_l1796_098da13589_3
                    value_6 = value_5 == 0
                    value_7 = value_6
                    if not value_6:
                        value_8 = local_t2p_l1796_098da13589_3
                        value_9 = value_8 == 1
                        value_7 = value_9
                    if value_7:
                        try:
                            return False
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    else:
                        with _roots.heap.statement_context:
                            value_10 = local_t2p_l1796_098da13589_3
                            value_11 = value_10 == 2
                            if value_11:
                                try:
                                    value_12 = local_t2p_l1795_d9fa071600_0.get()
                                    if value_12.tag != 2:
                                        raise PortableFault(1, None)
                                    value_13 = value_12._read(0)
                                    return value_13
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                with _roots.heap.statement_context:
                                    value_14 = local_t2p_l1796_098da13589_3
                                    value_15 = value_14 == 3
                                    if value_15:
                                        def value_16():
                                            nonlocal local_t2p_l1796_098da13589_3
                                            with _roots.heap.statement_context:
                                                value_17 = local_t2p_l1795_d9fa071600_0.get()
                                                _stmt_stack[-1].append(value_17)
                                                if value_17.tag != 3:
                                                    raise PortableFault(1, None)
                                                value_18 = value_17._read(0)
                                                value_19 = value_18 != 0.0
                                                value_20 = value_19
                                                if value_19:
                                                    value_21 = local_t2p_l1795_d9fa071600_0.get()
                                                    _stmt_stack[-1].append(value_21)
                                                    if value_21.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_22 = value_21._read(0)
                                                    value_23 = local_t2p_l1795_d9fa071600_0.get()
                                                    _stmt_stack[-1].append(value_23)
                                                    if value_23.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_24 = value_23._read(0)
                                                    value_25 = value_22 == value_24
                                                    value_20 = value_25
                                                return (value_20,)
                                        _forwarded = value_16()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_26():
                                            nonlocal local_t2p_l1796_098da13589_3
                                            with _roots.heap.statement_context:
                                                value_27 = local_t2p_l1796_098da13589_3
                                                value_28 = value_27 == 5
                                                if value_28:
                                                    with _roots.heap.statement_context:
                                                        return (True,)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_29 = local_t2p_l1796_098da13589_3
                                                        value_30 = value_29 == 4
                                                        if value_30:
                                                            with _roots.heap.statement_context:
                                                                value_31 = local_t2p_l1795_d9fa071600_0.get()
                                                                _stmt_stack[-1].append(value_31)
                                                                if value_31.tag != 4:
                                                                    raise PortableFault(1, None)
                                                                value_32 = value_31._read(0)
                                                                value_33 = value_32 != ""
                                                                return (value_33,)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_34 = local_t2p_l1796_098da13589_3
                                                                value_35 = value_34 == 8
                                                                if value_35:
                                                                    with _roots.heap.statement_context:
                                                                        value_36 = local_t2p_l1795_d9fa071600_0.get()
                                                                        _stmt_stack[-1].append(value_36)
                                                                        if value_36.tag != 8:
                                                                            raise PortableFault(1, None)
                                                                        value_37 = value_36._read(0)
                                                                        value_38 = value_37 != "0"
                                                                        return (value_38,)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_39 = local_t2p_l1796_098da13589_3
                                                                        value_40 = value_39 == 6
                                                                        value_41 = value_40
                                                                        if not value_40:
                                                                            value_42 = local_t2p_l1796_098da13589_3
                                                                            value_43 = value_42 == 7
                                                                            value_41 = value_43
                                                                        if value_41:
                                                                            with _roots.heap.statement_context:
                                                                                return (True,)
                                                                        else:
                                                                            pass
                                        _forwarded = value_26()
                                        if _forwarded is not None:
                                            return _forwarded[0]
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_bigintCompareNumber_14278_556765a4bf = False
def fn_t2p_rt_core_ts_bigintCompareNumber_14278_556765a4bf(state, local_t2p_l1868_f25c87dba6_0, local_t2p_l1869_cfd063d77a_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_bigintCompareNumber_14278_556765a4bf"
    global _linked_fn_t2p_rt_core_ts_bigintCompareNumber_14278_556765a4bf, unit_51fda80c043a, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_bigintCompareNumber_14278_556765a4bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_bigintCompareNumber_14278_556765a4bf = True
    with state._heap.frame(state, (local_t2p_l1868_f25c87dba6_0, local_t2p_l1869_cfd063d77a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1869_cfd063d77a_1.get()
                value_4 = local_t2p_l1869_cfd063d77a_1.get()
                value_5 = value_3 != value_4
                if value_5:
                    try:
                        if 0.0 == 0.0:
                            value_6 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_6 = 0.0 / 0.0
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
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1869_cfd063d77a_1.get()
                if 0.0 == 0.0:
                    value_8 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_8 = 1.0 / 0.0
                value_9 = value_7 == value_8
                if value_9:
                    try:
                        value_10 = -(1.0)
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
                value_11 = local_t2p_l1869_cfd063d77a_1.get()
                value_12 = -(1.0)
                if 0.0 == 0.0:
                    value_13 = float('nan') if value_12 == 0.0 or math.isnan(value_12) else math.copysign(float('inf'), value_12 * math.copysign(1.0, 0.0))
                else:
                    value_13 = value_12 / 0.0
                value_14 = value_11 == value_13
                if value_14:
                    try:
                        return 1.0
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
                value_15 = local_t2p_l1869_cfd063d77a_1.get()
                if 1.0 == 0.0:
                    value_16 = float('nan')
                else:
                    try:
                        value_16 = math.fmod(value_15, 1.0)
                    except ValueError:
                        value_16 = float('nan')
                local_t2p_l1870_dd6130e573_16 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l1870_dd6130e573_16
                value_19 = value_18 < 0.0
                if value_19:
                    value_21 = local_t2p_l1869_cfd063d77a_1.get()
                    value_22 = local_t2p_l1870_dd6130e573_16
                    value_23 = value_21 - value_22
                    value_24 = value_23 - 1.0
                    value_20 = value_24
                else:
                    value_25 = local_t2p_l1869_cfd063d77a_1.get()
                    value_26 = local_t2p_l1870_dd6130e573_16
                    value_27 = value_25 - value_26
                    value_20 = value_27
                local_t2p_l1871_31683406bd_27 = value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l1871_31683406bd_27
                value_30 = value_29 > 9007199254740992.0
                value_31 = value_30
                if not value_30:
                    value_32 = local_t2p_l1871_31683406bd_27
                    value_33 = -(9007199254740992.0)
                    value_34 = value_32 < value_33
                    value_31 = value_34
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l1868_f25c87dba6_0.get()
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf(state, value_36)
                        local_t2p_l1872_ea13bd2ce0_37 = value_37
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l1872_ea13bd2ce0_37
                        value_40 = local_t2p_l1869_cfd063d77a_1.get()
                        value_41 = value_39 < value_40
                        if value_41:
                            try:
                                value_42 = -(1.0)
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
                        value_43 = local_t2p_l1872_ea13bd2ce0_37
                        value_44 = local_t2p_l1869_cfd063d77a_1.get()
                        value_45 = value_43 > value_44
                        if value_45:
                            try:
                                return 1.0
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
                        value_46 = _Cell("t2p: comparing a BigInt with the number it rounds to beyond 2^53 is not translated yet")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_46)
                        _stmt_stack[-1].append(value_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_48 = local_t2p_l1868_f25c87dba6_0.get()
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l1871_31683406bd_27
                value_51 = value_50 == 0.0
                if value_51:
                    value_52 = 0.0
                else:
                    value_53 = local_t2p_l1871_31683406bd_27
                    value_52 = value_53
                value_54 = value_52
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_54,))
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_56)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_bigintCompareText_142424__dbd9f81ac0(state, value_49, value_58)
                local_t2p_l1873_5d89422a0c_59 = value_59
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l1873_5d89422a0c_59
                value_62 = value_61 != 0.0
                if value_62:
                    try:
                        value_63 = local_t2p_l1873_5d89422a0c_59
                        return value_63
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
                value_64 = local_t2p_l1870_dd6130e573_16
                value_65 = value_64 == 0.0
                if value_65:
                    value_66 = 0.0
                else:
                    value_67 = -(1.0)
                    value_66 = value_67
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

_linked_fn_t2p_rt_core_ts_bigintLeftByAbsolute_1514_80adcc0082 = False
def fn_t2p_rt_core_ts_bigintLeftByAbsolute_1514_80adcc0082(state, local_t2p_l1944_e286f8afbd_0, local_t2p_l1945_c177fcdab3_1):
    "Generated function: fn_t2p_rt_core_ts_bigintLeftByAbsolute_1514_80adcc0082"
    global _linked_fn_t2p_rt_core_ts_bigintLeftByAbsolute_1514_80adcc0082, unit_524762336638, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_bigintLeftByAbsolute_1514_80adcc0082:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_bigintLeftByAbsolute_1514_80adcc0082 = True
    with state._heap.frame(state, (local_t2p_l1944_e286f8afbd_0, local_t2p_l1945_c177fcdab3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1945_c177fcdab3_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792(state, value_4)
                local_t2p_l1946_3867da3718_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1946_3867da3718_5
                value_8 = value_7 < 0.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37(state)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1944_e286f8afbd_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magBitLength_565_d055cdd1d2(state, value_13)
                value_15 = local_t2p_l1946_3867da3718_5
                value_16 = value_14 + value_15
                local_t2p_l1947_7d23d56ec0_16 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l1947_7d23d56ec0_16
                value_19 = value_18 + 63.0
                value_20 = local_t2p_l1947_7d23d56ec0_16
                value_21 = value_20 + 63.0
                if 64.0 == 0.0:
                    value_22 = float('nan')
                else:
                    try:
                        value_22 = math.fmod(value_21, 64.0)
                    except ValueError:
                        value_22 = float('nan')
                value_23 = value_19 - value_22
                if 64.0 == 0.0:
                    value_24 = float('nan') if value_23 == 0.0 or math.isnan(value_23) else math.copysign(float('inf'), value_23 * math.copysign(1.0, 64.0))
                else:
                    value_24 = value_23 / 64.0
                value_25 = state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__1f5d2e0577.get()
                value_26 = value_24 > value_25
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = unit_de618a50001c.fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37(state)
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
                value_28 = local_t2p_l1944_e286f8afbd_0.get()
                _stmt_stack[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l1944_e286f8afbd_0.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l1946_3867da3718_5
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftLeft_587_78158362b8(state, value_35, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_31, value_39)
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_str_162896____156a474e89 = False
def fn_t2p_rt_core_ts_str_162896____156a474e89(state, local_t2p_l2044_452e0118f2_0, local_t2p_l2045_ad1b40c91f_1, local_t2p_l2046_ee3d8f2565_2):
    "Generated function: fn_t2p_rt_core_ts_str_162896____156a474e89"
    global _linked_fn_t2p_rt_core_ts_str_162896____156a474e89, unit_232313f05355, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_str_162896____156a474e89:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_str_162896____156a474e89 = True
    with state._heap.frame(state, (local_t2p_l2044_452e0118f2_0, local_t2p_l2045_ad1b40c91f_1, local_t2p_l2046_ee3d8f2565_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    value_4 = local_t2p_l2045_ad1b40c91f_1.get()
                    local_t2p_l2047_e24c85f04c_4 = value_4
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l2047_e24c85f04c_4
                            value_7 = local_t2p_l2046_ee3d8f2565_2.get()
                            value_8 = value_6 < value_7
                            value_9 = value_8
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_9:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_10 = local_t2p_l2044_452e0118f2_0.get()
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = local_t2p_l2047_e24c85f04c_4
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l2046_ee3d8f2565_2.get()
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_unpaired_160080____39e68c669e(state, value_11, value_13, value_15)
                                if value_16:
                                    with _roots.heap.statement_context:
                                        value_17 = local_t2p_l2044_452e0118f2_0.get()
                                        _stmt_stack[-1].append(value_17)
                                        value_18 = _Cell(value_17)
                                        _stmt_stack[-1].append(value_18)
                                        value_19 = local_t2p_l2045_ad1b40c91f_1.get()
                                        value_20 = _Cell(value_19)
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = local_t2p_l2046_ee3d8f2565_2.get()
                                        value_22 = _Cell(value_21)
                                        _stmt_stack[-1].append(value_22)
                                        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_encodeUnits_159657____c3df17fbfa(state, value_18, value_20, value_22)
                                        value_24 = value_23
                                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(5, (value_24,))
                                        _stmt_stack[-1].append(value_25)
                                        _roots.operands[0].append(value_25)
                                        return value_25
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l2044_452e0118f2_0.get()
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l2047_e24c85f04c_4
                                value_29 = value_28
                                if math.isnan(value_29):
                                    value_29 = 0
                                elif math.isinf(value_29):
                                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                else:
                                    value_29 = int(value_29)
                                value_30 = int(value_29) & ((1 << 64) - 1)
                                if value_30 < 0 or value_30 >= len(value_27.cells):
                                    raise PortableFault(1, None)
                                value_31 = value_27.cells[value_30].get()
                                value_32 = value_31 >= 55296.0
                                value_33 = value_32
                                if value_32:
                                    value_34 = local_t2p_l2044_452e0118f2_0.get()
                                    _stmt_stack[-1].append(value_34)
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l2047_e24c85f04c_4
                                    value_37 = value_36
                                    if math.isnan(value_37):
                                        value_37 = 0
                                    elif math.isinf(value_37):
                                        value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                    else:
                                        value_37 = int(value_37)
                                    value_38 = int(value_37) & ((1 << 64) - 1)
                                    if value_38 < 0 or value_38 >= len(value_35.cells):
                                        raise PortableFault(1, None)
                                    value_39 = value_35.cells[value_38].get()
                                    value_40 = value_39 <= 56319.0
                                    value_33 = value_40
                                if value_33:
                                    try:
                                        value_41 = local_t2p_l2047_e24c85f04c_4
                                        value_42 = value_41 + 1.0
                                        local_t2p_l2047_e24c85f04c_4 = value_42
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
                                value_43 = local_t2p_l2047_e24c85f04c_4
                                value_44 = value_43 + 1.0
                                local_t2p_l2047_e24c85f04c_4 = value_44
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
                value_45 = local_t2p_l2044_452e0118f2_0.get()
                _stmt_stack[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l2045_ad1b40c91f_1.get()
                value_48 = value_47
                if math.isnan(value_48):
                    value_48 = 0
                elif math.isinf(value_48):
                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                else:
                    value_48 = int(value_48)
                value_49 = int(value_48) & ((1 << 64) - 1)
                value_50 = local_t2p_l2046_ee3d8f2565_2.get()
                value_51 = value_50
                if math.isnan(value_51):
                    value_51 = 0
                elif math.isinf(value_51):
                    value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                else:
                    value_51 = int(value_51)
                value_52 = int(value_51) & ((1 << 64) - 1)
                if value_49 < 0 or value_52 < value_49 or value_52 > len(value_46.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_53 = _roots.keep(bytearray())
                for value_54 in range(value_49, value_52):
                    value_55 = _roots.keep(value_46.cells[value_54].get())
                    if not (0 <= value_55 <= 65535) or int(value_55) != value_55:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_56 = int(value_55)
                    value_53.append(value_56 & 255)
                    value_53.append(value_56 >> 8)
                try:
                    value_57 = value_53.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_58 = value_57
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                _stmt_stack[-1].append(value_59)
                _roots.operands[0].append(value_59)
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20 = False
def fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20(state, local_t2p_l2151_c22b369a8e_0, local_t2p_l2152_c7ee8a98fe_1, local_t2p_l2153_4c8d611b52_2, local_t2p_l2154_e34bf3a406_3):
    "Generated function: fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20"
    global _linked_fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20 = True
    with state._heap.frame(state, (local_t2p_l2151_c22b369a8e_0, local_t2p_l2152_c7ee8a98fe_1, local_t2p_l2153_4c8d611b52_2, local_t2p_l2154_e34bf3a406_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2151_c22b369a8e_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2152_c7ee8a98fe_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2155_4d58ccb075_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2155_4d58ccb075_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2156_3417de69d5_11 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l2155_4d58ccb075_10
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = len(value_14.cells)
                value_16 = int(value_15) & ((1 << 64) - 1)
                value_17 = float(value_16)
                local_t2p_l2157_93a8b1c3f5_17 = value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l2153_4c8d611b52_2.get()
                if value_19:
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l2156_3417de69d5_11
                                value_21 = local_t2p_l2157_93a8b1c3f5_17
                                value_22 = value_20 < value_21
                                value_23 = value_22
                                if value_22:
                                    value_24 = local_t2p_l2155_4d58ccb075_10
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l2156_3417de69d5_11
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
                                    value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_30)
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
                                    value_33 = local_t2p_l2156_3417de69d5_11
                                    value_34 = value_33 + 1.0
                                    local_t2p_l2156_3417de69d5_11 = value_34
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
                value_35 = local_t2p_l2154_e34bf3a406_3.get()
                if value_35:
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_36 = local_t2p_l2157_93a8b1c3f5_17
                                value_37 = local_t2p_l2156_3417de69d5_11
                                value_38 = value_36 > value_37
                                value_39 = value_38
                                if value_38:
                                    value_40 = local_t2p_l2155_4d58ccb075_10
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l2157_93a8b1c3f5_17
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
                                    value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_47)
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
                                    value_50 = local_t2p_l2157_93a8b1c3f5_17
                                    value_51 = value_50 - 1.0
                                    local_t2p_l2157_93a8b1c3f5_17 = value_51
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
                value_52 = local_t2p_l2155_4d58ccb075_10
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l2156_3417de69d5_11
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l2157_93a8b1c3f5_17
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_53, value_55, value_57)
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

_linked_fn_t2p_rt_core_ts_casedNeighbor_190388____5083b7ba4d = False
def fn_t2p_rt_core_ts_casedNeighbor_190388____5083b7ba4d(state, local_t2p_l2370_461196f39a_0, local_t2p_l2371_133c64f571_1, local_t2p_l2372_3a7d05a3f5_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_casedNeighbor_190388____5083b7ba4d"
    global _linked_fn_t2p_rt_core_ts_casedNeighbor_190388____5083b7ba4d, unit_51fda80c043a, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_casedNeighbor_190388____5083b7ba4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_casedNeighbor_190388____5083b7ba4d = True
    with state._heap.frame(state, (local_t2p_l2370_461196f39a_0, local_t2p_l2371_133c64f571_1, local_t2p_l2372_3a7d05a3f5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = state.global_t2p_rt_core_ts_casedRanges_189385____4bc2f5ae27.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 == 0.0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("Cased")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        state.global_t2p_rt_core_ts_casedRanges_189385____4bc2f5ae27.value = value_11
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("Case_Ignorable")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        state.global_t2p_rt_core_ts_ignorableRanges_189416____0a468fbcbc.value = value_13
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                    value_14 = local_t2p_l2371_133c64f571_1.get()
                    value_15 = local_t2p_l2372_3a7d05a3f5_2.get()
                    value_16 = value_14 + value_15
                    local_t2p_l2373_178bcb7a1e_16 = value_16
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_18 = local_t2p_l2373_178bcb7a1e_16
                            value_19 = value_18 >= 0.0
                            value_20 = value_19
                            if value_19:
                                value_21 = local_t2p_l2373_178bcb7a1e_16
                                value_22 = local_t2p_l2370_461196f39a_0.get()
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                value_24 = len(value_23.cells)
                                value_25 = int(value_24) & ((1 << 64) - 1)
                                value_26 = float(value_25)
                                value_27 = value_21 < value_26
                                value_20 = value_27
                            value_28 = value_20
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_28:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_29 = state.global_t2p_rt_core_ts_ignorableRanges_189416____0a468fbcbc.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l2370_461196f39a_0.get()
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l2373_178bcb7a1e_16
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
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_caseRangeContains_190053__45911be943(state, value_30, value_37)
                                value_39 = not (value_38)
                                if value_39:
                                    with _roots.heap.statement_context:
                                        value_40 = state.global_t2p_rt_core_ts_casedRanges_189385____4bc2f5ae27.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l2370_461196f39a_0.get()
                                        _stmt_stack[-1].append(value_42)
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_42.get()
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = local_t2p_l2373_178bcb7a1e_16
                                        value_45 = value_44
                                        if math.isnan(value_45):
                                            value_45 = 0
                                        elif math.isinf(value_45):
                                            value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                        else:
                                            value_45 = int(value_45)
                                        value_46 = int(value_45) & ((1 << 64) - 1)
                                        if value_46 < 0 or value_46 >= len(value_43.cells):
                                            raise PortableFault(1, None)
                                        value_47 = value_43.cells[value_46].get()
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_caseRangeContains_190053__45911be943(state, value_41, value_48)
                                        return value_49
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_50 = local_t2p_l2373_178bcb7a1e_16
                                value_51 = local_t2p_l2372_3a7d05a3f5_2.get()
                                value_52 = value_50 + value_51
                                local_t2p_l2373_178bcb7a1e_16 = value_52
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

_linked_fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde = False
def fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde(state, local_t2p_l2381_bec785af05_0, local_t2p_l2382_e4f1ef2514_1, local_t2p_l2383_20d39dd500_2):
    "Generated function: fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde"
    global _linked_fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde = True
    with state._heap.frame(state, (local_t2p_l2381_bec785af05_0, local_t2p_l2382_e4f1ef2514_1, local_t2p_l2383_20d39dd500_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2381_bec785af05_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2382_e4f1ef2514_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_codePoints_188173____f64c827379(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2384_b454300488_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l2385_29702a686e_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l2385_29702a686e_13)
                    value_16 = value_15
                local_t2p_l2386_da0dc383be_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l2387_6edb331aa4_17 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_19 = local_t2p_l2387_6edb331aa4_17
                            value_20 = local_t2p_l2384_b454300488_11.get()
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
                            try:
                                value_27 = local_t2p_l2384_b454300488_11.get()
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                value_29 = local_t2p_l2387_6edb331aa4_17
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
                                local_t2p_l2388_ad22449c8c_32 = value_32
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_34 = local_t2p_l2388_ad22449c8c_32
                                value_35 = value_34 < 128.0
                                if value_35:
                                    _stmt_stack.append([])
                                    try:
                                        value_36 = local_t2p_l2386_da0dc383be_16.get()
                                        _stmt_stack[-1].append(value_36)
                                        if value_36 is None:
                                            raise PortableFault(1, None)
                                        value_37 = value_36.get()
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = local_t2p_l2383_20d39dd500_2.get()
                                        if value_38:
                                            value_40 = local_t2p_l2388_ad22449c8c_32
                                            value_41 = _Cell(value_40)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_upperOf_185113____faad94308d(state, value_41)
                                            value_39 = value_42
                                        else:
                                            value_43 = local_t2p_l2388_ad22449c8c_32
                                            value_44 = _Cell(value_43)
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_lowerOf_186610____462a37894e(state, value_44)
                                            value_39 = value_45
                                        value_46 = value_37.capacity
                                        try:
                                            value_37.cells.append(_Cell(value_39))
                                            value_47 = len(value_37.cells)
                                            value_37.capacity = value_46 if value_47 <= value_46 else max(value_47, max(1, value_46 * 2))
                                            if value_37.capacity != value_46:
                                                value_37.owner = object()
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
                                    with _roots.heap.statement_context:
                                        value_48 = local_t2p_l2383_20d39dd500_2.get()
                                        value_49 = not (value_48)
                                        value_50 = value_49
                                        if value_49:
                                            value_51 = local_t2p_l2388_ad22449c8c_32
                                            value_52 = value_51 == 931.0
                                            value_50 = value_52
                                        if value_50:
                                            def value_53():
                                                nonlocal local_t2p_l2387_6edb331aa4_17, local_t2p_l2388_ad22449c8c_32
                                                with _roots.heap.statement_context:
                                                    value_54 = local_t2p_l2384_b454300488_11.get()
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = _Cell(value_54)
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = local_t2p_l2387_6edb331aa4_17
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = -(1.0)
                                                    value_59 = _Cell(value_58)
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = fn_t2p_rt_core_ts_casedNeighbor_190388____5083b7ba4d(state, value_55, value_57, value_59)
                                                    value_61 = value_60
                                                    if value_60:
                                                        value_62 = local_t2p_l2384_b454300488_11.get()
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = _Cell(value_62)
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = local_t2p_l2387_6edb331aa4_17
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = fn_t2p_rt_core_ts_casedNeighbor_190388____5083b7ba4d(state, value_63, value_65, value_66)
                                                        value_68 = not (value_67)
                                                        value_61 = value_68
                                                    local_t2p_l2389_f3d10a2b0c_68 = value_61
                                                with _roots.heap.statement_context:
                                                    value_70 = local_t2p_l2386_da0dc383be_16.get()
                                                    _stmt_stack[-1].append(value_70)
                                                    if value_70 is None:
                                                        raise PortableFault(1, None)
                                                    value_71 = value_70.get()
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = local_t2p_l2389_f3d10a2b0c_68
                                                    if value_72:
                                                        value_73 = 962.0
                                                    else:
                                                        value_73 = 963.0
                                                    value_74 = value_71.capacity
                                                    try:
                                                        value_71.cells.append(_Cell(value_73))
                                                        value_75 = len(value_71.cells)
                                                        value_71.capacity = value_74 if value_75 <= value_74 else max(value_75, max(1, value_74 * 2))
                                                        if value_71.capacity != value_74:
                                                            value_71.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_53()
                                        else:
                                            def value_76():
                                                nonlocal local_t2p_l2387_6edb331aa4_17, local_t2p_l2388_ad22449c8c_32
                                                _stmt_stack.append([])
                                                try:
                                                    value_77 = local_t2p_l2386_da0dc383be_16.get()
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = _Cell(value_77)
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = local_t2p_l2383_20d39dd500_2.get()
                                                    value_80 = _Cell(value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_caseRows_189457____517e127cda(state, value_80)
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = _Cell(value_81)
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = local_t2p_l2388_ad22449c8c_32
                                                    value_84 = _Cell(value_83)
                                                    _stmt_stack[-1].append(value_84)
                                                    value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_appendCase_190806____003dc5512e(state, value_78, value_82, value_84)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_76()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_86 = local_t2p_l2387_6edb331aa4_17
                                value_87 = value_86 + 1.0
                                local_t2p_l2387_6edb331aa4_17 = value_87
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
                value_88 = local_t2p_l2386_da0dc383be_16.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(0.0)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l2386_da0dc383be_16.get()
                _stmt_stack[-1].append(value_91)
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91.get()
                _stmt_stack[-1].append(value_92)
                value_93 = len(value_92.cells)
                value_94 = int(value_93) & ((1 << 64) - 1)
                value_95 = float(value_94)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_89, value_90, value_96)
                _stmt_stack[-1].append(value_97)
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

_linked_fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501 = False
def fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501(state, local_t2p_l2412_688feffcb4_0, local_t2p_l2413_9752f6d49a_1):
    "Generated function: fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501"
    global _linked_fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501 = True
    with state._heap.frame(state, (local_t2p_l2412_688feffcb4_0, local_t2p_l2413_9752f6d49a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l2414_3b0b36a685_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l2414_3b0b36a685_3)
                    value_6 = value_5
                local_t2p_l2415_94af04defd_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2415_94af04defd_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2416_b193d931da_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l2416_b193d931da_7
                            value_10 = local_t2p_l2413_9752f6d49a_1.get()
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
                                value_17 = local_t2p_l2413_9752f6d49a_1.get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l2416_b193d931da_7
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
                                value_23 = _storage._copy_722c8d56560652(value_22, False)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_24)
                                local_t2p_l2417_81cac4db57_25 = value_25
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l2417_81cac4db57_25
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_73e301235121.fn_t2p_rt_core_ts_isIntegral_51758____9264900b58(state, value_28)
                                value_30 = not (value_29)
                                value_31 = value_30
                                if not value_30:
                                    value_32 = local_t2p_l2417_81cac4db57_25
                                    value_33 = value_32 < 0.0
                                    value_31 = value_33
                                value_34 = value_31
                                if not value_31:
                                    value_35 = local_t2p_l2417_81cac4db57_25
                                    value_36 = value_35 > 1114111.0
                                    value_34 = value_36
                                if value_34:
                                    with _roots.heap.statement_context:
                                        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        def value_39():
                                            nonlocal local_t2p_l2416_b193d931da_7, local_t2p_l2417_81cac4db57_25
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_40 = local_t2p_l2417_81cac4db57_25
                                                    local_t2p_l2418_b1236133c1_40 = value_40
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_42 = local_t2p_l2418_b1236133c1_40
                                                value_43 = value_42 == 0.0
                                                if value_43:
                                                    value_44 = "0"
                                                else:
                                                    value_45 = local_t2p_l2418_b1236133c1_40
                                                    value_46 = _roots.keep(_t2p_float_text(value_45, 64, "Decimal"))
                                                    value_44 = value_46
                                                value_47 = _roots.keep(value_44)
                                            return value_47
                                        value_48 = _roots.keep(value_39())
                                        value_49 = value_48 + ""
                                        value_50 = "Invalid code point " + value_49
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_38, value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_53)
                                        _stmt_stack[-1].append(value_54)
                                        _roots.operands[0].append(value_54)
                                        return value_54
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l2415_94af04defd_6
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l2417_81cac4db57_25
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_pushCodePoint_187879____b69742f87f(state, value_56, value_58)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_60 = local_t2p_l2416_b193d931da_7
                                value_61 = value_60 + 1.0
                                local_t2p_l2416_b193d931da_7 = value_61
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
                value_62 = local_t2p_l2415_94af04defd_6
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(0.0)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l2415_94af04defd_6
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _stmt_stack[-1].append(value_66)
                value_67 = len(value_66.cells)
                value_68 = int(value_67) & ((1 << 64) - 1)
                value_69 = float(value_68)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_63, value_64, value_70)
                _stmt_stack[-1].append(value_71)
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

_linked_fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918 = False
def fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918(state, local_t2p_l2446_64ab0a8afa_0, local_t2p_l2447_a7ea26a893_1):
    "Generated function: fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918"
    global _linked_fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918 = True
    with state._heap.frame(state, (local_t2p_l2446_64ab0a8afa_0, local_t2p_l2447_a7ea26a893_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2446_64ab0a8afa_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5)
                local_t2p_l2448_150f760444_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2448_150f760444_6
                value_9 = value_8 == 0.0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l2446_64ab0a8afa_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("length")
                        _stmt_stack[-1].append(value_13)
                        value_14 = 0.0
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        state._heap.poll()
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_12, value_13, value_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
            try:
                local_t2p_l2449_b8a9244297_18 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2446_64ab0a8afa_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._read_tag_722c8d56560652(value_20, _roots.operands[-1])
                value_22 = value_21 == 7
                value_23 = value_22
                if value_22:
                    value_24 = local_t2p_l2446_64ab0a8afa_0.get()
                    _stmt_stack[-1].append(value_24)
                    if value_24.tag != 7:
                        raise PortableFault(1, None)
                    value_25 = value_24._read(0)
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = (value_26._fields[6].get() if value_26._addressed & (1 << 6) else value_26._fields[6])
                    _stmt_stack[-1].append(value_27)
                    value_28 = _storage._read_tag_bd2038ed2e069f(value_27, _roots.operands[-1])
                    value_29 = value_28 == 3
                    value_23 = value_29
                if value_23:
                    try:
                        value_30 = local_t2p_l2446_64ab0a8afa_0.get()
                        if value_30.tag != 7:
                            raise PortableFault(1, None)
                        value_31 = value_30._read(0)
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        value_33 = (value_32._fields[6].get() if value_32._addressed & (1 << 6) else value_32._fields[6])
                        if value_33.tag != 3:
                            raise PortableFault(1, None)
                        value_34 = value_33._read(2)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                        local_t2p_l2449_b8a9244297_18 = value_36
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
                value_37 = local_t2p_l2446_64ab0a8afa_0.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _storage._copy_722c8d56560652(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l2448_150f760444_6
                value_41 = value_40 - 1.0
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_39, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l2450_94a4688321_43 = value_43
                _roots.scopes[-1].append(local_t2p_l2450_94a4688321_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l2446_64ab0a8afa_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _storage._copy_722c8d56560652(value_45, False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                with _roots.heap.scope_context:
                    try:
                        value_48 = local_t2p_l2448_150f760444_6
                        value_49 = value_48 - 1.0
                        local_t2p_l2451_e67bed8ef2_49 = value_49
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = local_t2p_l2451_e67bed8ef2_49
                    value_52 = value_51 == 0.0
                    if value_52:
                        value_53 = "0"
                    else:
                        value_54 = local_t2p_l2451_e67bed8ef2_49
                        value_55 = _roots.keep(_t2p_float_text(value_54, 64, "Decimal"))
                        value_53 = value_55
                    value_56 = _roots.keep(value_53)
                value_57 = "" + value_56
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDelete_396741____4688717993(state, value_47, value_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l2446_64ab0a8afa_0.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _storage._copy_722c8d56560652(value_60, False)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("length")
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l2448_150f760444_6
                value_65 = value_64 - 1.0
                value_66 = value_65
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_66,))
                _stmt_stack[-1].append(value_67)
                state._heap.poll()
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_62, value_63, value_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l2446_64ab0a8afa_0.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _storage._read_tag_722c8d56560652(value_70, _roots.operands[-1])
                value_72 = value_71 == 7
                value_73 = value_72
                if value_72:
                    value_74 = local_t2p_l2446_64ab0a8afa_0.get()
                    _stmt_stack[-1].append(value_74)
                    if value_74.tag != 7:
                        raise PortableFault(1, None)
                    value_75 = value_74._read(0)
                    _stmt_stack[-1].append(value_75)
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75.get()
                    _stmt_stack[-1].append(value_76)
                    value_77 = (value_76._fields[6].get() if value_76._addressed & (1 << 6) else value_76._fields[6])
                    _stmt_stack[-1].append(value_77)
                    value_78 = _storage._read_tag_bd2038ed2e069f(value_77, _roots.operands[-1])
                    value_79 = value_78 == 3
                    value_73 = value_79
                value_80 = value_73
                if value_73:
                    value_81 = local_t2p_l2449_b8a9244297_18
                    value_80 = value_81
                if value_80:
                    try:
                        value_82 = None
                        try:
                            value_84 = local_t2p_l2446_64ab0a8afa_0.get()
                            if value_84.tag != 7:
                                raise PortableFault(1, None)
                            value_85 = value_84._read(0)
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85.get()
                            value_87 = (value_86._fields[6].get() if value_86._addressed & (1 << 6) else value_86._fields[6])
                            if value_87.tag != 3:
                                raise PortableFault(1, None)
                            value_88 = value_87._read(2)
                            if value_88 is None:
                                raise PortableFault(1, None)
                            value_89 = value_88.get()
                            value_83 = value_89
                        except PortableFault as value_90:
                            value_82 = value_90
                            value_83 = None
                        if value_82 is not None:
                            raise value_82
                        value_83._cell(1).value = True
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
                value_91 = local_t2p_l2450_94a4688321_43
                value_92 = _storage._copy_722c8d56560652(value_91, False)
                _roots.operands[0].append(value_92)
                return value_92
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

_linked_fn_t2p_rt_core_ts_arrayFlatMapAppend_201392_ebdd149dfd = False
def fn_t2p_rt_core_ts_arrayFlatMapAppend_201392_ebdd149dfd(state, local_t2p_l2509_1ef07e09bb_0, local_t2p_l2510_bf52f78d02_1, local_t2p_l2511_967afc32c6_2, local_t2p_l2512_7a89aa214d_3) -> float:
    "Generated function: fn_t2p_rt_core_ts_arrayFlatMapAppend_201392_ebdd149dfd"
    global _linked_fn_t2p_rt_core_ts_arrayFlatMapAppend_201392_ebdd149dfd, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_arrayFlatMapAppend_201392_ebdd149dfd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_arrayFlatMapAppend_201392_ebdd149dfd = True
    with state._heap.frame(state, (local_t2p_l2509_1ef07e09bb_0, local_t2p_l2510_bf52f78d02_1, local_t2p_l2511_967afc32c6_2, local_t2p_l2512_7a89aa214d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2510_bf52f78d02_1.get()
                value_6 = value_5 >= 9007199254740991.0
                if value_6:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_7 = local_t2p_l2512_7a89aa214d_3.get()
                                local_t2p_l2513_fb6ed2aafc_7 = value_7
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_9 = local_t2p_l2513_fb6ed2aafc_7
                            value_10 = value_9 == 0.0
                            if value_10:
                                value_11 = "0"
                            else:
                                value_12 = local_t2p_l2513_fb6ed2aafc_7
                                value_13 = _roots.keep(_t2p_float_text(value_12, 64, "Decimal"))
                                value_11 = value_13
                            value_14 = _roots.keep(value_11)
                        value_15 = "Flattening " + value_14
                        with _roots.heap.scope_context:
                            try:
                                value_16 = local_t2p_l2510_bf52f78d02_1.get()
                                local_t2p_l2514_d404c8bb22_16 = value_16
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = local_t2p_l2514_d404c8bb22_16
                            value_19 = value_18 == 0.0
                            if value_19:
                                value_20 = "0"
                            else:
                                value_21 = local_t2p_l2514_d404c8bb22_16
                                value_22 = _roots.keep(_t2p_float_text(value_21, 64, "Decimal"))
                                value_20 = value_22
                            value_23 = _roots.keep(value_20)
                        value_24 = value_23 + " is disallowed, as the total surpasses 2**53-1"
                        value_25 = " elements on an array-like of length " + value_24
                        value_26 = value_15 + value_25
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_27)
                        _stmt_stack[-1].append(value_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_29 = local_t2p_l2510_bf52f78d02_1.get()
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
                value_30 = local_t2p_l2509_1ef07e09bb_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                with _roots.heap.scope_context:
                    try:
                        value_33 = local_t2p_l2510_bf52f78d02_1.get()
                        local_t2p_l2515_c880718888_33 = value_33
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l2515_c880718888_33
                    value_36 = value_35 == 0.0
                    if value_36:
                        value_37 = "0"
                    else:
                        value_38 = local_t2p_l2515_c880718888_33
                        value_39 = _roots.keep(_t2p_float_text(value_38, 64, "Decimal"))
                        value_37 = value_39
                    value_40 = _roots.keep(value_37)
                value_41 = "" + value_40
                value_42 = value_41
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                _stmt_stack[-1].append(value_43)
                state._heap.poll()
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l2511_967afc32c6_2.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _storage._copy_722c8d56560652(value_45, False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_32, value_44, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_49 = local_t2p_l2510_bf52f78d02_1.get()
                value_50 = value_49 + 1.0
                return value_50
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

_linked_fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213 = False
def fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213(state, local_t2p_l2676_d621fb9f8b_0, local_t2p_l2677_c0b0a795d2_1):
    "Generated function: fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213"
    global _linked_fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213 = True
    with state._heap.frame(state, (local_t2p_l2676_d621fb9f8b_0, local_t2p_l2677_c0b0a795d2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2676_d621fb9f8b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_5)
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
                value_7 = local_t2p_l2676_d621fb9f8b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 != 7
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: concat primitive boxing needs its source object protocol")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_10)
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
                value_12 = local_t2p_l2676_d621fb9f8b_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_arraySpeciesCreate_199152_13b497f421(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l2678_e604e47136_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2679_6bc98fd03f_17 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    value_19 = -(1.0)
                    local_t2p_l2680_bff87c0e41_19 = value_19
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = local_t2p_l2680_bff87c0e41_19
                            value_22 = local_t2p_l2677_c0b0a795d2_1.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_21 < value_26
                            value_28 = value_27
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_28:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l2680_bff87c0e41_19
                                    value_30 = value_29 < 0.0
                                    if value_30:
                                        value_32 = local_t2p_l2676_d621fb9f8b_0.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                                        _stmt_stack[-1].append(value_33)
                                        value_31 = value_33
                                    else:
                                        value_34 = local_t2p_l2677_c0b0a795d2_1.get()
                                        _stmt_stack[-1].append(value_34)
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = local_t2p_l2680_bff87c0e41_19
                                        value_37 = value_36
                                        if math.isnan(value_37):
                                            value_37 = 0
                                        elif math.isinf(value_37):
                                            value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                        else:
                                            value_37 = int(value_37)
                                        value_38 = int(value_37) & ((1 << 64) - 1)
                                        if value_38 < 0 or value_38 >= len(value_35.cells):
                                            raise PortableFault(1, None)
                                        value_39 = value_35.cells[value_38].get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _storage._copy_722c8d56560652(value_39, False)
                                        _stmt_stack[-1].append(value_40)
                                        value_31 = value_40
                                    local_t2p_l2681_1849d71306_40 = _roots.bind(_Cell(value_31))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l2682_caff49f910_41 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_43 = local_t2p_l2681_1849d71306_40.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _storage._read_tag_722c8d56560652(value_43, _roots.operands[-1])
                                    value_45 = value_44 == 7
                                    if value_45:
                                        def value_46():
                                            nonlocal local_t2p_l2679_6bc98fd03f_17, local_t2p_l2680_bff87c0e41_19, local_t2p_l2682_caff49f910_41
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_47 = local_t2p_l2681_1849d71306_40.get()
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = _storage._copy_722c8d56560652(value_47, False)
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = _Cell(value_48)
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = _Cell("isConcatSpreadable")
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_49, value_52)
                                                    _stmt_stack[-1].append(value_53)
                                                    local_t2p_l2683_2c4d508d0a_53 = value_53
                                                    _roots.scopes[-1].append(local_t2p_l2683_2c4d508d0a_53)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_55 = local_t2p_l2683_2c4d508d0a_53
                                                    value_56 = _storage._read_tag_722c8d56560652(value_55, _roots.operands[-1])
                                                    value_57 = value_56 == 0
                                                    if value_57:
                                                        value_59 = local_t2p_l2681_1849d71306_40.get()
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = _storage._copy_722c8d56560652(value_59, False)
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = _Cell(value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_61)
                                                        value_58 = value_62
                                                    else:
                                                        value_63 = local_t2p_l2683_2c4d508d0a_53
                                                        value_64 = _storage._copy_722c8d56560652(value_63, False)
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_65)
                                                        value_58 = value_66
                                                    local_t2p_l2682_caff49f910_41 = value_58
                                        value_46()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_67 = local_t2p_l2682_caff49f910_41
                                    if value_67:
                                        def value_68():
                                            nonlocal local_t2p_l2679_6bc98fd03f_17, local_t2p_l2680_bff87c0e41_19, local_t2p_l2682_caff49f910_41
                                            _stmt_stack.append([])
                                            try:
                                                value_69 = local_t2p_l2681_1849d71306_40.get()
                                                _stmt_stack[-1].append(value_69)
                                                value_70 = _storage._copy_722c8d56560652(value_69, False)
                                                _stmt_stack[-1].append(value_70)
                                                value_71 = _Cell(value_70)
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = _Cell("length")
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, value_72)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = _Cell(value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_74)
                                                local_t2p_l2684_a256f8fb03_75 = value_75
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_77 = local_t2p_l2684_a256f8fb03_75
                                                value_78 = value_77 < 0.0
                                                if value_78:
                                                    try:
                                                        local_t2p_l2684_a256f8fb03_75 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_79 = local_t2p_l2684_a256f8fb03_75
                                                value_80 = local_t2p_l2679_6bc98fd03f_17
                                                value_81 = 9007199254740991.0 - value_80
                                                value_82 = value_79 > value_81
                                                if value_82:
                                                    with _roots.heap.statement_context:
                                                        value_83 = _Cell("Invalid array length")
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_83)
                                                        _stmt_stack[-1].append(value_84)
                                                        raise _Return(value_84)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l2685_0a225134e0_84 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_86 = local_t2p_l2685_0a225134e0_84
                                                            value_87 = local_t2p_l2684_a256f8fb03_75
                                                            value_88 = value_86 < value_87
                                                            value_89 = value_88
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_89:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_90 = local_t2p_l2681_1849d71306_40.get()
                                                                    _stmt_stack[-1].append(value_90)
                                                                    value_91 = _storage._read_tag_722c8d56560652(value_90, _roots.operands[-1])
                                                                    value_92 = value_91 == 7
                                                                    if value_92:
                                                                        value_94 = local_t2p_l2681_1849d71306_40.get()
                                                                        _stmt_stack[-1].append(value_94)
                                                                        if value_94.tag != 7:
                                                                            raise PortableFault(1, None)
                                                                        value_95 = value_94._read(0)
                                                                        _stmt_stack[-1].append(value_95)
                                                                        if value_95 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_96 = value_95.get()
                                                                        _stmt_stack[-1].append(value_96)
                                                                        value_97 = (value_96._fields[6].get() if value_96._addressed & (1 << 6) else value_96._fields[6])
                                                                        _stmt_stack[-1].append(value_97)
                                                                        value_98 = _storage._copy_bd2038ed2e069f(value_97, False)
                                                                        _stmt_stack[-1].append(value_98)
                                                                        value_93 = value_98
                                                                    else:
                                                                        value_99 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                                                                        _stmt_stack[-1].append(value_99)
                                                                        if value_99 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_100 = value_99.get()
                                                                        _stmt_stack[-1].append(value_100)
                                                                        value_101 = (value_100._fields[6].get() if value_100._addressed & (1 << 6) else value_100._fields[6])
                                                                        _stmt_stack[-1].append(value_101)
                                                                        value_102 = _storage._copy_bd2038ed2e069f(value_101, False)
                                                                        _stmt_stack[-1].append(value_102)
                                                                        value_93 = value_102
                                                                    local_t2p_l2686_8b4b91ee4f_102 = value_93
                                                                    _roots.scopes[-1].append(local_t2p_l2686_8b4b91ee4f_102)
                                                                with _roots.heap.statement_context:
                                                                    value_104 = local_t2p_l2686_8b4b91ee4f_102
                                                                    value_105 = _storage._read_tag_bd2038ed2e069f(value_104, _roots.operands[-1])
                                                                    value_106 = value_105 == 3
                                                                    value_107 = value_106
                                                                    if value_106:
                                                                        value_108 = local_t2p_l2685_0a225134e0_84
                                                                        value_109 = local_t2p_l2686_8b4b91ee4f_102
                                                                        if value_109.tag != 3:
                                                                            raise PortableFault(1, None)
                                                                        value_110 = value_109._read(0)
                                                                        _stmt_stack[-1].append(value_110)
                                                                        if value_110 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_111 = value_110.get()
                                                                        _stmt_stack[-1].append(value_111)
                                                                        value_112 = len(value_111.cells)
                                                                        value_113 = int(value_112) & ((1 << 64) - 1)
                                                                        value_114 = float(value_113)
                                                                        value_115 = value_108 < value_114
                                                                        value_107 = value_115
                                                                    value_116 = value_107
                                                                    if value_107:
                                                                        value_117 = local_t2p_l2686_8b4b91ee4f_102
                                                                        if value_117.tag != 3:
                                                                            raise PortableFault(1, None)
                                                                        value_118 = value_117._read(1)
                                                                        _stmt_stack[-1].append(value_118)
                                                                        if value_118 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_119 = value_118.get()
                                                                        _stmt_stack[-1].append(value_119)
                                                                        value_120 = local_t2p_l2685_0a225134e0_84
                                                                        value_121 = value_120
                                                                        if math.isnan(value_121):
                                                                            value_121 = 0
                                                                        elif math.isinf(value_121):
                                                                            value_121 = ((1 << 64) - 1) if value_121 > 0 else 0
                                                                        else:
                                                                            value_121 = int(value_121)
                                                                        value_122 = int(value_121) & ((1 << 64) - 1)
                                                                        if value_122 < 0 or value_122 >= len(value_119.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_123 = value_119.cells[value_122].get()
                                                                        value_116 = value_123
                                                                    if value_116:
                                                                        with _roots.heap.statement_context:
                                                                            value_124 = local_t2p_l2678_e604e47136_16.get()
                                                                            _stmt_stack[-1].append(value_124)
                                                                            value_125 = _storage._copy_722c8d56560652(value_124, False)
                                                                            _stmt_stack[-1].append(value_125)
                                                                            value_126 = _Cell(value_125)
                                                                            _stmt_stack[-1].append(value_126)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_127 = local_t2p_l2679_6bc98fd03f_17
                                                                                    local_t2p_l2687_833913b5b0_127 = value_127
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_129 = local_t2p_l2687_833913b5b0_127
                                                                                value_130 = value_129 == 0.0
                                                                                if value_130:
                                                                                    value_131 = "0"
                                                                                else:
                                                                                    value_132 = local_t2p_l2687_833913b5b0_127
                                                                                    value_133 = _roots.keep(_t2p_float_text(value_132, 64, "Decimal"))
                                                                                    value_131 = value_133
                                                                                value_134 = _roots.keep(value_131)
                                                                            value_135 = "" + value_134
                                                                            value_136 = value_135
                                                                            value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
                                                                            _stmt_stack[-1].append(value_137)
                                                                            state._heap.poll()
                                                                            value_138 = _Cell(value_137)
                                                                            _stmt_stack[-1].append(value_138)
                                                                            value_139 = local_t2p_l2686_8b4b91ee4f_102
                                                                            if value_139.tag != 3:
                                                                                raise PortableFault(1, None)
                                                                            value_140 = value_139._read(0)
                                                                            _stmt_stack[-1].append(value_140)
                                                                            if value_140 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_141 = value_140.get()
                                                                            _stmt_stack[-1].append(value_141)
                                                                            value_142 = local_t2p_l2685_0a225134e0_84
                                                                            value_143 = value_142
                                                                            if math.isnan(value_143):
                                                                                value_143 = 0
                                                                            elif math.isinf(value_143):
                                                                                value_143 = ((1 << 64) - 1) if value_143 > 0 else 0
                                                                            else:
                                                                                value_143 = int(value_143)
                                                                            value_144 = int(value_143) & ((1 << 64) - 1)
                                                                            if value_144 < 0 or value_144 >= len(value_141.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_145 = value_141.cells[value_144].get()
                                                                            _stmt_stack[-1].append(value_145)
                                                                            value_146 = _storage._copy_722c8d56560652(value_145, False)
                                                                            _stmt_stack[-1].append(value_146)
                                                                            value_147 = _Cell(value_146)
                                                                            _stmt_stack[-1].append(value_147)
                                                                            value_148 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_126, value_138, value_147)
                                                                    else:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_149 = local_t2p_l2685_0a225134e0_84
                                                                                        local_t2p_l2688_9dd6769180_149 = value_149
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_151 = local_t2p_l2688_9dd6769180_149
                                                                                    value_152 = value_151 == 0.0
                                                                                    if value_152:
                                                                                        value_153 = "0"
                                                                                    else:
                                                                                        value_154 = local_t2p_l2688_9dd6769180_149
                                                                                        value_155 = _roots.keep(_t2p_float_text(value_154, 64, "Decimal"))
                                                                                        value_153 = value_155
                                                                                    value_156 = _roots.keep(value_153)
                                                                                value_157 = "" + value_156
                                                                                value_158 = value_157
                                                                                value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                                                                                _stmt_stack[-1].append(value_159)
                                                                                state._heap.poll()
                                                                                local_t2p_l2689_4888c41ba6_159 = _roots.bind(_Cell(value_159))
                                                                            with _roots.heap.statement_context:
                                                                                value_161 = local_t2p_l2681_1849d71306_40.get()
                                                                                _stmt_stack[-1].append(value_161)
                                                                                value_162 = _storage._copy_722c8d56560652(value_161, False)
                                                                                _stmt_stack[-1].append(value_162)
                                                                                value_163 = _Cell(value_162)
                                                                                _stmt_stack[-1].append(value_163)
                                                                                value_164 = local_t2p_l2689_4888c41ba6_159.get()
                                                                                _stmt_stack[-1].append(value_164)
                                                                                value_165 = _storage._copy_722c8d56560652(value_164, False)
                                                                                _stmt_stack[-1].append(value_165)
                                                                                value_166 = _Cell(value_165)
                                                                                _stmt_stack[-1].append(value_166)
                                                                                value_167 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_163, value_166)
                                                                                if value_167:
                                                                                    def value_168():
                                                                                        nonlocal local_t2p_l2679_6bc98fd03f_17, local_t2p_l2680_bff87c0e41_19, local_t2p_l2682_caff49f910_41, local_t2p_l2684_a256f8fb03_75, local_t2p_l2685_0a225134e0_84
                                                                                        with _roots.heap.statement_context:
                                                                                            value_169 = local_t2p_l2678_e604e47136_16.get()
                                                                                            _stmt_stack[-1].append(value_169)
                                                                                            value_170 = _storage._copy_722c8d56560652(value_169, False)
                                                                                            _stmt_stack[-1].append(value_170)
                                                                                            value_171 = _Cell(value_170)
                                                                                            _stmt_stack[-1].append(value_171)
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_172 = local_t2p_l2679_6bc98fd03f_17
                                                                                                    local_t2p_l2690_7126d51fa9_172 = value_172
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_174 = local_t2p_l2690_7126d51fa9_172
                                                                                                value_175 = value_174 == 0.0
                                                                                                if value_175:
                                                                                                    value_176 = "0"
                                                                                                else:
                                                                                                    value_177 = local_t2p_l2690_7126d51fa9_172
                                                                                                    value_178 = _roots.keep(_t2p_float_text(value_177, 64, "Decimal"))
                                                                                                    value_176 = value_178
                                                                                                value_179 = _roots.keep(value_176)
                                                                                            value_180 = "" + value_179
                                                                                            value_181 = value_180
                                                                                            value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_181,))
                                                                                            _stmt_stack[-1].append(value_182)
                                                                                            state._heap.poll()
                                                                                            value_183 = _Cell(value_182)
                                                                                            _stmt_stack[-1].append(value_183)
                                                                                            value_184 = local_t2p_l2681_1849d71306_40.get()
                                                                                            _stmt_stack[-1].append(value_184)
                                                                                            value_185 = _storage._copy_722c8d56560652(value_184, False)
                                                                                            _stmt_stack[-1].append(value_185)
                                                                                            value_186 = _Cell(value_185)
                                                                                            _stmt_stack[-1].append(value_186)
                                                                                            value_187 = local_t2p_l2689_4888c41ba6_159.get()
                                                                                            _stmt_stack[-1].append(value_187)
                                                                                            value_188 = _storage._copy_722c8d56560652(value_187, False)
                                                                                            _stmt_stack[-1].append(value_188)
                                                                                            value_189 = _Cell(value_188)
                                                                                            _stmt_stack[-1].append(value_189)
                                                                                            value_190 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_186, value_189)
                                                                                            _stmt_stack[-1].append(value_190)
                                                                                            value_191 = _Cell(value_190)
                                                                                            _stmt_stack[-1].append(value_191)
                                                                                            value_192 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_171, value_183, value_191)
                                                                                    value_168()
                                                                                else:
                                                                                    def value_193():
                                                                                        nonlocal local_t2p_l2679_6bc98fd03f_17, local_t2p_l2680_bff87c0e41_19, local_t2p_l2682_caff49f910_41, local_t2p_l2684_a256f8fb03_75, local_t2p_l2685_0a225134e0_84
                                                                                        with _roots.heap.statement_context:
                                                                                            value_194 = local_t2p_l2678_e604e47136_16.get()
                                                                                            _stmt_stack[-1].append(value_194)
                                                                                            value_195 = _storage._copy_722c8d56560652(value_194, False)
                                                                                            _stmt_stack[-1].append(value_195)
                                                                                            value_196 = _Cell(value_195)
                                                                                            _stmt_stack[-1].append(value_196)
                                                                                            value_197 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_missingArraySpeciesElemen_d6a630d534(state, value_196)
                                                                                    value_193()
                                                                try:
                                                                    value_198 = local_t2p_l2679_6bc98fd03f_17
                                                                    value_199 = value_198 + 1.0
                                                                    local_t2p_l2679_6bc98fd03f_17 = value_199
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
                                                                value_200 = local_t2p_l2685_0a225134e0_84
                                                                value_201 = value_200 + 1.0
                                                                local_t2p_l2685_0a225134e0_84 = value_201
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        value_68()
                                    else:
                                        def value_202():
                                            nonlocal local_t2p_l2679_6bc98fd03f_17, local_t2p_l2680_bff87c0e41_19, local_t2p_l2682_caff49f910_41
                                            with _roots.heap.statement_context:
                                                value_203 = local_t2p_l2678_e604e47136_16.get()
                                                _stmt_stack[-1].append(value_203)
                                                value_204 = _storage._copy_722c8d56560652(value_203, False)
                                                _stmt_stack[-1].append(value_204)
                                                value_205 = _Cell(value_204)
                                                _stmt_stack[-1].append(value_205)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_206 = local_t2p_l2679_6bc98fd03f_17
                                                        local_t2p_l2691_ee8c6adba1_206 = value_206
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_208 = local_t2p_l2691_ee8c6adba1_206
                                                    value_209 = value_208 == 0.0
                                                    if value_209:
                                                        value_210 = "0"
                                                    else:
                                                        value_211 = local_t2p_l2691_ee8c6adba1_206
                                                        value_212 = _roots.keep(_t2p_float_text(value_211, 64, "Decimal"))
                                                        value_210 = value_212
                                                    value_213 = _roots.keep(value_210)
                                                value_214 = "" + value_213
                                                value_215 = value_214
                                                value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                                                _stmt_stack[-1].append(value_216)
                                                state._heap.poll()
                                                value_217 = _Cell(value_216)
                                                _stmt_stack[-1].append(value_217)
                                                value_218 = local_t2p_l2681_1849d71306_40.get()
                                                _stmt_stack[-1].append(value_218)
                                                value_219 = _storage._copy_722c8d56560652(value_218, False)
                                                _stmt_stack[-1].append(value_219)
                                                value_220 = _Cell(value_219)
                                                _stmt_stack[-1].append(value_220)
                                                value_221 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_205, value_217, value_220)
                                            try:
                                                value_222 = local_t2p_l2679_6bc98fd03f_17
                                                value_223 = value_222 + 1.0
                                                local_t2p_l2679_6bc98fd03f_17 = value_223
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_202()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_224 = local_t2p_l2680_bff87c0e41_19
                                value_225 = value_224 + 1.0
                                local_t2p_l2680_bff87c0e41_19 = value_225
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
                value_226 = local_t2p_l2678_e604e47136_16.get()
                _stmt_stack[-1].append(value_226)
                value_227 = _storage._copy_722c8d56560652(value_226, False)
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell("length")
                _stmt_stack[-1].append(value_229)
                value_230 = local_t2p_l2679_6bc98fd03f_17
                value_231 = value_230
                value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_231,))
                _stmt_stack[-1].append(value_232)
                state._heap.poll()
                value_233 = _Cell(value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_228, value_229, value_233)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_235 = local_t2p_l2678_e604e47136_16.get()
                value_236 = _storage._copy_722c8d56560652(value_235, False)
                _roots.operands[0].append(value_236)
                return value_236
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

_linked_fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911 = False
def fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911(state, local_t2p_l2963_2048be8036_0, local_t2p_l2964_14861fe307_1, local_t2p_l2965_732eec0d1f_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911"
    global _linked_fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911 = True
    with state._heap.frame(state, (local_t2p_l2963_2048be8036_0, local_t2p_l2964_14861fe307_1, local_t2p_l2965_732eec0d1f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2963_2048be8036_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 7
                if value_6:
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
                value_7 = local_t2p_l2963_2048be8036_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7.tag != 7:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._read_tag_bd2038ed2e069f(value_10, _roots.operands[-1])
                value_12 = value_11 == 1
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l2963_2048be8036_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l2964_14861fe307_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l2965_732eec0d1f_2.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _storage._copy_722c8d56560652(value_19, False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyDefine_255811____5744f84604(state, value_15, value_18, value_21)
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
                value_23 = local_t2p_l2963_2048be8036_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_ordinaryPropertyTarget_23_e72588f73c(state, value_25)
                value_27 = not (value_26)
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = _Cell("t2p: Reflect descriptor writes on this exotic object need their native profile")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_28)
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
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_30)
                state._heap.poll()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                with _roots.heap.scope_context:
                    try:
                        value_32 = local_t2p_l2963_2048be8036_0.get()
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        value_34 = _Cell(value_33)
                        value_35 = local_t2p_l2964_14861fe307_1.get()
                        value_36 = _storage._copy_722c8d56560652(value_35, False)
                        value_37 = _Cell(value_36)
                        value_38 = _Vector([value_34, value_37], 2)
                        local_t2p_l2966_87a1a1fcc1_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l2966_87a1a1fcc1_38)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_31, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l2967_7e3f89cce7_43 = value_43
                _roots.scopes[-1].append(local_t2p_l2967_7e3f89cce7_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l2967_7e3f89cce7_43
                value_46 = _storage._copy_722c8d56560652(value_45, False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l2965_732eec0d1f_2.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _storage._copy_722c8d56560652(value_48, False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l2963_2048be8036_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _storage._copy_722c8d56560652(value_51, False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_53)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4(state, value_47, value_50, value_55)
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
                value_58 = local_t2p_l2963_2048be8036_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _storage._copy_722c8d56560652(value_58, False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l2964_14861fe307_1.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _storage._copy_722c8d56560652(value_61, False)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l2965_732eec0d1f_2.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _storage._copy_722c8d56560652(value_64, False)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b(state, value_60, value_63, value_66)
                _stmt_stack[-1].append(value_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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

_linked_fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874 = False
def fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874(state, local_t2p_l2972_0f3ca9c1b4_0, local_t2p_l2973_800e7dcfd4_1, local_t2p_l2974_b2c5e57c59_2, local_t2p_l2975_9375acc5e4_3, local_t2p_l2976_bea3835ac1_4) -> bool:
    "Generated function: fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874"
    global _linked_fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874 = True
    with state._heap.frame(state, (local_t2p_l2972_0f3ca9c1b4_0, local_t2p_l2973_800e7dcfd4_1, local_t2p_l2974_b2c5e57c59_2, local_t2p_l2975_9375acc5e4_3, local_t2p_l2976_bea3835ac1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2972_0f3ca9c1b4_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                value_8 = value_7 != 7
                if value_8:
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
                value_9 = local_t2p_l2972_0f3ca9c1b4_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._read_tag_bd2038ed2e069f(value_12, _roots.operands[-1])
                value_14 = value_13 == 1
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l2972_0f3ca9c1b4_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l2973_800e7dcfd4_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l2974_b2c5e57c59_2.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l2975_9375acc5e4_3.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l2976_bea3835ac1_4.get()
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67(state, value_17, value_20, value_23, value_26, value_28)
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
                value_30 = local_t2p_l2972_0f3ca9c1b4_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_ordinaryPropertyTarget_23_e72588f73c(state, value_32)
                value_34 = not (value_33)
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = _Cell("t2p: Reflect.set on this exotic target needs its native profile")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_35)
                        _stmt_stack[-1].append(value_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_37)
                state._heap.poll()
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                with _roots.heap.scope_context:
                    try:
                        value_39 = local_t2p_l2972_0f3ca9c1b4_0.get()
                        value_40 = _storage._copy_722c8d56560652(value_39, False)
                        value_41 = _Cell(value_40)
                        value_42 = local_t2p_l2973_800e7dcfd4_1.get()
                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                        value_44 = _Cell(value_43)
                        value_45 = _Vector([value_41, value_44], 2)
                        local_t2p_l2977_4caf908b11_45 = _roots.bind(_Cell(value_45))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = _roots.keep(local_t2p_l2977_4caf908b11_45)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_38, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l2978_0c2ec2ebfe_50 = value_50
                _roots.scopes[-1].append(local_t2p_l2978_0c2ec2ebfe_50)
            except (_Return, _Thrown) as _stmt_error:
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
                value_52 = local_t2p_l2978_0c2ec2ebfe_50
                value_53 = _storage._read_tag_722c8d56560652(value_52, _roots.operands[-1])
                value_54 = value_53 == 0
                if value_54:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_55 = local_t2p_l2972_0f3ca9c1b4_0.get()
                            _stmt_stack[-1].append(value_55)
                            if value_55.tag != 7:
                                raise PortableFault(1, None)
                            value_56 = value_55._read(0)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_57)
                            _stmt_stack[-1].append(value_58)
                            local_t2p_l2979_e598ed5474_58 = value_58
                            _roots.scopes[-1].append(local_t2p_l2979_e598ed5474_58)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_60 = local_t2p_l2979_e598ed5474_58
                            value_61 = _storage._read_tag_722c8d56560652(value_60, _roots.operands[-1])
                            value_62 = value_61 == 7
                            if value_62:
                                _stmt_stack.append([])
                                try:
                                    value_63 = local_t2p_l2979_e598ed5474_58
                                    value_64 = _storage._copy_722c8d56560652(value_63, False)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = local_t2p_l2973_800e7dcfd4_1.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _storage._copy_722c8d56560652(value_66, False)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l2974_b2c5e57c59_2.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _storage._copy_722c8d56560652(value_69, False)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = local_t2p_l2975_9375acc5e4_3.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _storage._copy_722c8d56560652(value_72, False)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l2976_bea3835ac1_4.get()
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874(state, value_65, value_68, value_71, value_74, value_76)
                                    return value_77
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                    with _roots.heap.statement_context:
                        value_78 = local_t2p_l2978_0c2ec2ebfe_50
                        value_79 = _storage._copy_722c8d56560652(value_78, False)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("set")
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_80, value_81)
                        value_83 = value_82
                        if not value_82:
                            value_84 = local_t2p_l2978_0c2ec2ebfe_50
                            value_85 = _storage._copy_722c8d56560652(value_84, False)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell("get")
                            _stmt_stack[-1].append(value_87)
                            value_88 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_86, value_87)
                            value_83 = value_88
                        if value_83:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l2978_0c2ec2ebfe_50
                                    value_90 = _storage._copy_722c8d56560652(value_89, False)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("set")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_91, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    local_t2p_l2980_0caf4e797e_93 = value_93
                                    _roots.scopes[-1].append(local_t2p_l2980_0caf4e797e_93)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_95 = local_t2p_l2980_0caf4e797e_93
                                    value_96 = _storage._read_tag_722c8d56560652(value_95, _roots.operands[-1])
                                    value_97 = value_96 == 0
                                    if value_97:
                                        def value_98():
                                            with _roots.heap.statement_context:
                                                value_99 = local_t2p_l2976_bea3835ac1_4.get()
                                                if value_99:
                                                    with _roots.heap.statement_context:
                                                        value_100 = local_t2p_l2973_800e7dcfd4_1.get()
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = _storage._copy_722c8d56560652(value_100, False)
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = _Cell(value_101)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_102)
                                                        value_104 = "Cannot set property " + value_103
                                                        value_105 = value_104 + " of "
                                                        value_106 = local_t2p_l2975_9375acc5e4_3.get()
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _storage._copy_722c8d56560652(value_106, False)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = _Cell(value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = unit_51fda80c043a.fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382(state, value_108)
                                                        value_110 = value_105 + value_109
                                                        value_111 = value_110 + " which has only a getter"
                                                        value_112 = _Cell(value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        value_113 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_112)
                                                        _stmt_stack[-1].append(value_113)
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                return (False,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_98()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_114 = local_t2p_l2980_0caf4e797e_93
                                    value_115 = _storage._copy_722c8d56560652(value_114, False)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = local_t2p_l2975_9375acc5e4_3.get()
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _storage._copy_722c8d56560652(value_117, False)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_120 = local_t2p_l2974_b2c5e57c59_2.get()
                                            value_121 = _storage._copy_722c8d56560652(value_120, False)
                                            value_122 = _Cell(value_121)
                                            value_123 = _Vector([value_122], 1)
                                            local_t2p_l2981_b24843ea65_123 = _roots.bind(_Cell(value_123))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_125 = _roots.keep(local_t2p_l2981_b24843ea65_123)
                                        value_126 = value_125
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_116, value_119, value_127)
                                    _stmt_stack[-1].append(value_128)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                            _stmt_stack.append([])
                            try:
                                value_129 = local_t2p_l2978_0c2ec2ebfe_50
                                value_130 = _storage._copy_722c8d56560652(value_129, False)
                                _stmt_stack[-1].append(value_130)
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell("writable")
                                _stmt_stack[-1].append(value_132)
                                value_133 = fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_131, value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_134)
                                value_136 = not (value_135)
                                if value_136:
                                    _stmt_stack.append([])
                                    try:
                                        value_137 = local_t2p_l2976_bea3835ac1_4.get()
                                        if value_137:
                                            def value_138():
                                                _stmt_stack.append([])
                                                try:
                                                    value_139 = local_t2p_l2975_9375acc5e4_3.get()
                                                    _stmt_stack[-1].append(value_139)
                                                    value_140 = _storage._copy_722c8d56560652(value_139, False)
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = _Cell(value_140)
                                                    _stmt_stack[-1].append(value_141)
                                                    value_142 = local_t2p_l2973_800e7dcfd4_1.get()
                                                    _stmt_stack[-1].append(value_142)
                                                    value_143 = _storage._copy_722c8d56560652(value_142, False)
                                                    _stmt_stack[-1].append(value_143)
                                                    value_144 = _Cell(value_143)
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = unit_de618a50001c.fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657(state, value_141, value_144)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_138()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_146 = local_t2p_l2975_9375acc5e4_3.get()
                _stmt_stack[-1].append(value_146)
                value_147 = _storage._read_tag_722c8d56560652(value_146, _roots.operands[-1])
                value_148 = value_147 != 7
                if value_148:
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
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_149)
                state._heap.poll()
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                with _roots.heap.scope_context:
                    try:
                        value_151 = local_t2p_l2975_9375acc5e4_3.get()
                        value_152 = _storage._copy_722c8d56560652(value_151, False)
                        value_153 = _Cell(value_152)
                        value_154 = local_t2p_l2973_800e7dcfd4_1.get()
                        value_155 = _storage._copy_722c8d56560652(value_154, False)
                        value_156 = _Cell(value_155)
                        value_157 = _Vector([value_153, value_156], 2)
                        local_t2p_l2982_bd5ce9c8b0_157 = _roots.bind(_Cell(value_157))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_159 = _roots.keep(local_t2p_l2982_bd5ce9c8b0_157)
                    value_160 = value_159
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_150, value_161)
                _stmt_stack[-1].append(value_162)
                local_t2p_l2983_3faeab1e86_162 = value_162
                _roots.scopes[-1].append(local_t2p_l2983_3faeab1e86_162)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_164)
                state._heap.poll()
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_165, value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_169)
                _stmt_stack[-1].append(value_170)
                local_t2p_l2984_cbe4bb373e_170 = value_170
                _roots.scopes[-1].append(local_t2p_l2984_cbe4bb373e_170)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_172 = local_t2p_l2983_3faeab1e86_162
                value_173 = _storage._read_tag_722c8d56560652(value_172, _roots.operands[-1])
                value_174 = value_173 != 0
                if value_174:
                    _stmt_stack.append([])
                    try:
                        value_175 = local_t2p_l2983_3faeab1e86_162
                        value_176 = _storage._copy_722c8d56560652(value_175, False)
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell("get")
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_177, value_178)
                        value_180 = value_179
                        if not value_179:
                            value_181 = local_t2p_l2983_3faeab1e86_162
                            value_182 = _storage._copy_722c8d56560652(value_181, False)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell("set")
                            _stmt_stack[-1].append(value_184)
                            value_185 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_183, value_184)
                            value_180 = value_185
                        value_186 = value_180
                        if not value_180:
                            value_187 = local_t2p_l2983_3faeab1e86_162
                            value_188 = _storage._copy_722c8d56560652(value_187, False)
                            _stmt_stack[-1].append(value_188)
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = _Cell("writable")
                            _stmt_stack[-1].append(value_190)
                            value_191 = fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_189, value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_192)
                            value_194 = not (value_193)
                            value_186 = value_194
                        if value_186:
                            _stmt_stack.append([])
                            try:
                                value_195 = local_t2p_l2976_bea3835ac1_4.get()
                                if value_195:
                                    with _roots.heap.statement_context:
                                        value_196 = _Cell("t2p: strict Proxy receiver descriptor rejection needs its native diagnostic profile")
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_196)
                                        _stmt_stack[-1].append(value_197)
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                    _stmt_stack.append([])
                    try:
                        value_198 = local_t2p_l2984_cbe4bb373e_170
                        value_199 = _storage._copy_722c8d56560652(value_198, False)
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell("writable")
                        _stmt_stack[-1].append(value_201)
                        value_202 = True
                        value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_202,))
                        _stmt_stack[-1].append(value_203)
                        state._heap.poll()
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_200, value_201, value_204)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_206 = local_t2p_l2984_cbe4bb373e_170
                        value_207 = _storage._copy_722c8d56560652(value_206, False)
                        _stmt_stack[-1].append(value_207)
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell("enumerable")
                        _stmt_stack[-1].append(value_209)
                        value_210 = True
                        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_210,))
                        _stmt_stack[-1].append(value_211)
                        state._heap.poll()
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_208, value_209, value_212)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_214 = local_t2p_l2984_cbe4bb373e_170
                        value_215 = _storage._copy_722c8d56560652(value_214, False)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell("configurable")
                        _stmt_stack[-1].append(value_217)
                        value_218 = True
                        value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_218,))
                        _stmt_stack[-1].append(value_219)
                        state._heap.poll()
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_216, value_217, value_220)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_222 = local_t2p_l2984_cbe4bb373e_170
                value_223 = _storage._copy_722c8d56560652(value_222, False)
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell("value")
                _stmt_stack[-1].append(value_225)
                value_226 = local_t2p_l2974_b2c5e57c59_2.get()
                _stmt_stack[-1].append(value_226)
                value_227 = _storage._copy_722c8d56560652(value_226, False)
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_224, value_225, value_228)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_230 = local_t2p_l2976_bea3835ac1_4.get()
                if value_230:
                    _stmt_stack.append([])
                    try:
                        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_231)
                        state._heap.poll()
                        value_232 = _Cell(value_231)
                        _stmt_stack[-1].append(value_232)
                        with _roots.heap.scope_context:
                            try:
                                value_233 = local_t2p_l2975_9375acc5e4_3.get()
                                value_234 = _storage._copy_722c8d56560652(value_233, False)
                                value_235 = _Cell(value_234)
                                value_236 = local_t2p_l2973_800e7dcfd4_1.get()
                                value_237 = _storage._copy_722c8d56560652(value_236, False)
                                value_238 = _Cell(value_237)
                                value_239 = local_t2p_l2984_cbe4bb373e_170
                                value_240 = _storage._copy_722c8d56560652(value_239, False)
                                value_241 = _Cell(value_240)
                                value_242 = _Vector([value_235, value_238, value_241], 3)
                                local_t2p_l2985_684f23c99a_242 = _roots.bind(_Cell(value_242))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_244 = _roots.keep(local_t2p_l2985_684f23c99a_242)
                            value_245 = value_244
                        value_246 = _Cell(value_245)
                        _stmt_stack[-1].append(value_246)
                        value_247 = unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_3381_71cfe43d57(state, value_232, value_246)
                        _stmt_stack[-1].append(value_247)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_248 = local_t2p_l2975_9375acc5e4_3.get()
                _stmt_stack[-1].append(value_248)
                value_249 = _storage._copy_722c8d56560652(value_248, False)
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = local_t2p_l2973_800e7dcfd4_1.get()
                _stmt_stack[-1].append(value_251)
                value_252 = _storage._copy_722c8d56560652(value_251, False)
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = local_t2p_l2984_cbe4bb373e_170
                value_255 = _storage._copy_722c8d56560652(value_254, False)
                _stmt_stack[-1].append(value_255)
                value_256 = _Cell(value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911(state, value_250, value_253, value_256)
                return value_257
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_requireProxyKey_260454____cda4b558c2 = False
def fn_t2p_rt_core_ts_requireProxyKey_260454____cda4b558c2(state, local_t2p_l3148_6f6045b7e7_0, local_t2p_l3149_b822c2e052_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_requireProxyKey_260454____cda4b558c2"
    global _linked_fn_t2p_rt_core_ts_requireProxyKey_260454____cda4b558c2, unit_51fda80c043a, unit_7b3fe7ddb961, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_requireProxyKey_260454____cda4b558c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_requireProxyKey_260454____cda4b558c2 = True
    with state._heap.frame(state, (local_t2p_l3148_6f6045b7e7_0, local_t2p_l3149_b822c2e052_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3148_6f6045b7e7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l3149_b822c2e052_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_4, value_7)
                value_9 = value_8 < 0.0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l3149_b822c2e052_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_12)
                        value_14 = "'ownKeys' on proxy: trap result did not include '" + value_13
                        value_15 = value_14 + "'"
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16)
                        _stmt_stack[-1].append(value_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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

_linked_fn_t2p_rt_core_ts_proxySetPrototype_261877__93ffa084a8 = False
def fn_t2p_rt_core_ts_proxySetPrototype_261877__93ffa084a8(state, local_t2p_l3165_b1fa7984a6_0, local_t2p_l3166_51f7872747_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxySetPrototype_261877__93ffa084a8"
    global _linked_fn_t2p_rt_core_ts_proxySetPrototype_261877__93ffa084a8, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_proxySetPrototype_261877__93ffa084a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_proxySetPrototype_261877__93ffa084a8 = True
    with state._heap.frame(state, (local_t2p_l3165_b1fa7984a6_0, local_t2p_l3166_51f7872747_1,)) as _roots:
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
                        value_5 = local_t2p_l3165_b1fa7984a6_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("setPrototypeOf")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyFallback_248162____df0db35a93(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l3166_51f7872747_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _storage._copy_722c8d56560652(value_11, False)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _roots.keep(_Vector([value_10, value_13], 2))
                        local_t2p_l3167_bb8f56a009_14 = _roots.bind(_Cell(value_14))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l3167_bb8f56a009_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb(state, value_4, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20)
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

_linked_fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a = False
def fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a(state, local_t2p_l3183_acf21de5dd_0, local_t2p_l3184_c8889b45c8_1):
    "Generated function: fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a"
    global _linked_fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a, unit_232313f05355, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a = True
    with state._heap.frame(state, (local_t2p_l3183_acf21de5dd_0, local_t2p_l3184_c8889b45c8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3184_c8889b45c8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_createProxy_263221____1b7d2494c4(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l3185_a63379f993_5 = value_5
                _roots.scopes[-1].append(local_t2p_l3185_a63379f993_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_7 = local_t2p_l3185_a63379f993_5
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ProxyRevocation_263775____71ff71e294(value_8)
                        local_t2p_l3186_8ceb180a2d_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l3186_8ceb180a2d_9)
                    value_12 = value_11
                local_t2p_l3187_dca8c4f939_12 = value_12
                _roots.scopes[-1].append(local_t2p_l3187_dca8c4f939_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_16 = local_t2p_l3187_dca8c4f939_12
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1, argument2):
                        return unit_232313f05355.fn_t2p_rt_core_ts_t2p_static_fn_263986____0aec4e1318(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_t2p_static_fn_263986____0aec4e1318, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_t2p_static_fn_263986____0aec4e1318), (state, capture0,))
                value_21 = _roots.keep(value_18(value_17))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_14, value_15, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l3188_4fe2df96cb_23 = value_23
                _roots.scopes[-1].append(local_t2p_l3188_4fe2df96cb_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_25)
                local_t2p_l3189_a2b5e28346_25 = value_25
                _roots.scopes[-1].append(local_t2p_l3189_a2b5e28346_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l3189_a2b5e28346_25
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("proxy")
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3185_a63379f993_5
                value_32 = _storage._copy_722c8d56560652(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_29, value_30, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l3189_a2b5e28346_25
                value_36 = _storage._copy_722c8d56560652(value_35, False)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("revoke")
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l3188_4fe2df96cb_23
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_37, value_38, value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_43 = local_t2p_l3189_a2b5e28346_25
                value_44 = _storage._copy_722c8d56560652(value_43, False)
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

_linked_fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2 = False
def fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2(state, local_t2p_l3190_f6a9bad66b_0, local_t2p_l3191_8c5e46d609_1):
    "Generated function: fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2"
    global _linked_fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2 = True
    with state._heap.frame(state, (local_t2p_l3190_f6a9bad66b_0, local_t2p_l3191_8c5e46d609_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Constructor Proxy requires 'new'")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271328____15eb628768 = False
def fn_t2p_rt_core_ts_t2p_top_271328____15eb628768(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271328____15eb628768"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271328____15eb628768, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271328____15eb628768:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271328____15eb628768 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("valueOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272180____aff95481b0 = False
def fn_t2p_rt_core_ts_t2p_top_272180____aff95481b0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272180____aff95481b0"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272180____aff95481b0, unit_232313f05355, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272180____aff95481b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272180____aff95481b0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("toString")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_51fda80c043a.fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272931____a1a7af1e54 = False
def fn_t2p_rt_core_ts_t2p_top_272931____a1a7af1e54(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272931____a1a7af1e54"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272931____a1a7af1e54, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272931____a1a7af1e54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272931____a1a7af1e54 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("filter")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_arrayFilter_200840____0db95e6633(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_arrayFilter_200840____0db95e6633, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_arrayFilter_200840____0db95e6633), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273711____97eebbc5fa = False
def fn_t2p_rt_core_ts_t2p_top_273711____97eebbc5fa(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273711____97eebbc5fa"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273711____97eebbc5fa, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273711____97eebbc5fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_273711____97eebbc5fa = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("reduce")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274809____6bb29511c6 = False
def fn_t2p_rt_core_ts_t2p_top_274809____6bb29511c6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274809____6bb29511c6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274809____6bb29511c6, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274809____6bb29511c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274809____6bb29511c6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("trimEnd")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_978244ecfe9e.fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275422____b9351daa21 = False
def fn_t2p_rt_core_ts_t2p_top_275422____b9351daa21(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275422____b9351daa21"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275422____b9351daa21, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275422____b9351daa21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275422____b9351daa21 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("search")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringSearch_179238____55a718a262(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringSearch_179238____55a718a262, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringSearch_179238____55a718a262), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b = False
def fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b(state, local_t2p_l3222_cfa87a9e7e_0):
    "Generated function: fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b"
    global _linked_fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b = True
    with state._heap.frame(state, (local_t2p_l3222_cfa87a9e7e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3222_cfa87a9e7e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_4)
                _stmt_stack[-1].append(value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3222_cfa87a9e7e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                value_8 = value_7 == 7
                if value_8:
                    try:
                        value_9 = local_t2p_l3222_cfa87a9e7e_0.get()
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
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
                value_11 = local_t2p_l3222_cfa87a9e7e_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                value_13 = value_12 == 6
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_14)
                        state._heap.poll()
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = local_t2p_l3222_cfa87a9e7e_0.get()
                                value_17 = _storage._copy_722c8d56560652(value_16, False)
                                value_18 = _Cell(value_17)
                                value_19 = _Vector([value_18], 1)
                                local_t2p_l3223_9d685d90fa_19 = _roots.bind(_Cell(value_19))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_21 = _roots.keep(local_t2p_l3223_9d685d90fa_19)
                            value_22 = value_21
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_15, value_23)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = _Cell("t2p: generic array iterator primitive boxing needs its source object protocol")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_25)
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_stringIterator_278332____74cee05de2 = False
def fn_t2p_rt_core_ts_stringIterator_278332____74cee05de2(state, local_t2p_l3230_face99d4a9_0, local_t2p_l3231_c7aa039632_1):
    "Generated function: fn_t2p_rt_core_ts_stringIterator_278332____74cee05de2"
    global _linked_fn_t2p_rt_core_ts_stringIterator_278332____74cee05de2, unit_4d89f1d7a209, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringIterator_278332____74cee05de2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringIterator_278332____74cee05de2 = True
    with state._heap.frame(state, (local_t2p_l3230_face99d4a9_0, local_t2p_l3231_c7aa039632_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3230_face99d4a9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 5
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l3230_face99d4a9_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("string")
                        _stmt_stack[-1].append(value_9)
                        value_10 = state.global_t2p_rt_core_ts_stringIteratorPrototype_2_1409278f90.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_8, value_9, value_11)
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
                value_13 = local_t2p_l3230_face99d4a9_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("[Symbol.iterator]")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_15, value_16)
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                _stmt_stack[-1].append(value_19)
                state._heap.poll()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("string")
                _stmt_stack[-1].append(value_21)
                value_22 = state.global_t2p_rt_core_ts_stringIteratorPrototype_2_1409278f90.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_20, value_21, value_23)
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

_linked_fn_t2p_rt_core_ts_newEntries_303749____42251fbd17 = False
def fn_t2p_rt_core_ts_newEntries_303749____42251fbd17(state):
    "Generated function: fn_t2p_rt_core_ts_newEntries_303749____42251fbd17"
    global _linked_fn_t2p_rt_core_ts_newEntries_303749____42251fbd17, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_newEntries_303749____42251fbd17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_newEntries_303749____42251fbd17 = True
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
                                local_t2p_l3415_db84b79d22_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l3415_db84b79d22_1)
                            value_4 = value_3
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l3416_442bdf858d_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l3416_442bdf858d_5)
                            value_8 = value_7
                        with _roots.heap.scope_context:
                            try:
                                value_9 = _Vector([], 0)
                                local_t2p_l3417_de4d0dd0af_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_11 = _roots.keep(local_t2p_l3417_de4d0dd0af_9)
                            value_12 = value_11
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd._empty_0
                        _stmt_stack[-1].append(value_13)
                        value_14 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14122____a15426aa6a(value_4, value_8, value_12, 0.0, value_13))
                        local_t2p_l3418_bb84134dcd_14 = _roots.bind(_Cell(value_14))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l3418_bb84134dcd_14)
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

_linked_fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984 = False
def fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984(state, local_t2p_l3641_2218f13ef3_0, local_t2p_l3642_382eb4bc2c_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984"
    global _linked_fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984 = True
    with state._heap.frame(state, (local_t2p_l3641_2218f13ef3_0, local_t2p_l3642_382eb4bc2c_1,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _descriptor_index.has_own(local_t2p_l3641_2218f13ef3_0, local_t2p_l3642_382eb4bc2c_1)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3641_2218f13ef3_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3643_507f0858b8_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3643_507f0858b8_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3643_507f0858b8_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 4
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l3642_382eb4bc2c_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                        value_13 = value_12 == 4
                        if value_13:
                            value_15 = local_t2p_l3642_382eb4bc2c_1.get()
                            _stmt_stack[-1].append(value_15)
                            if value_15.tag != 4:
                                raise PortableFault(1, None)
                            value_16 = value_15._read(0)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_17)
                            value_14 = value_18
                        else:
                            value_19 = -(1.0)
                            value_14 = value_19
                        local_t2p_l3644_6c97c1463e_19 = value_14
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l3642_382eb4bc2c_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("length")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_23, value_24)
                        value_26 = value_25
                        if not value_25:
                            value_27 = local_t2p_l3644_6c97c1463e_19
                            value_28 = value_27 >= 0.0
                            value_29 = value_28
                            if value_28:
                                value_30 = local_t2p_l3644_6c97c1463e_19
                                value_31 = local_t2p_l3643_507f0858b8_6
                                if value_31.tag != 4:
                                    raise PortableFault(1, None)
                                value_32 = value_31._read(0)
                                value_33 = _roots.keep(len(value_32.encode('utf-16-le')) // 2)
                                value_34 = int(value_33) & ((1 << 64) - 1)
                                value_35 = float(value_34)
                                value_36 = value_30 < value_35
                                value_29 = value_36
                            value_26 = value_29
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
                value_37 = local_t2p_l3643_507f0858b8_6
                value_38 = _storage._read_tag_722c8d56560652(value_37, _roots.operands[-1])
                value_39 = value_38 != 7
                if value_39:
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
                value_40 = local_t2p_l3643_507f0858b8_6
                if value_40.tag != 7:
                    raise PortableFault(1, None)
                value_41 = value_40._read(0)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                value_43 = (value_42._fields[6].get() if value_42._addressed & (1 << 6) else value_42._fields[6])
                value_44 = _storage._copy_bd2038ed2e069f(value_43, False)
                local_t2p_l3645_6f77e07672_44 = value_44
                _roots.scopes[-1].append(local_t2p_l3645_6f77e07672_44)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l3645_6f77e07672_44
                value_47 = _storage._read_tag_bd2038ed2e069f(value_46, _roots.operands[-1])
                value_48 = value_47 == 1
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l3643_507f0858b8_6
                        value_50 = _storage._copy_722c8d56560652(value_49, False)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l3642_382eb4bc2c_1.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _storage._copy_722c8d56560652(value_52, False)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131(state, value_51, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = value_55.tag
                        value_57 = value_56 != 0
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
                value_58 = local_t2p_l3645_6f77e07672_44
                value_59 = _storage._read_tag_bd2038ed2e069f(value_58, _roots.operands[-1])
                value_60 = value_59 == 30
                value_61 = value_60
                if value_60:
                    value_62 = local_t2p_l3642_382eb4bc2c_1.get()
                    _stmt_stack[-1].append(value_62)
                    value_63 = _storage._read_tag_722c8d56560652(value_62, _roots.operands[-1])
                    value_64 = value_63 == 4
                    value_61 = value_64
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l3645_6f77e07672_44
                        if value_65.tag != 30:
                            raise PortableFault(1, None)
                        value_66 = value_65._read(1)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l3642_382eb4bc2c_1.get()
                        _stmt_stack[-1].append(value_68)
                        if value_68.tag != 4:
                            raise PortableFault(1, None)
                        value_69 = value_68._read(0)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_67, value_70)
                        local_t2p_l3646_44624b2281_71 = value_71
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l3646_44624b2281_71
                        value_74 = value_73 < 0.0
                        if value_74:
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
                        value_75 = local_t2p_l3645_6f77e07672_44
                        if value_75.tag != 30:
                            raise PortableFault(1, None)
                        value_76 = value_75._read(0)
                        _stmt_stack[-1].append(value_76)
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l3646_44624b2281_71
                        value_79 = value_78
                        if math.isnan(value_79):
                            value_79 = 0
                        elif math.isinf(value_79):
                            value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                        else:
                            value_79 = int(value_79)
                        value_80 = int(value_79) & ((1 << 64) - 1)
                        if value_80 < 0 or value_80 >= len(value_77.cells):
                            raise PortableFault(1, None)
                        value_81 = value_77.cells[value_80].get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(True)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_82, value_83)
                        _stmt_stack[-1].append(value_84)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_85 = local_t2p_l3645_6f77e07672_44
                value_86 = _storage._read_tag_bd2038ed2e069f(value_85, _roots.operands[-1])
                value_87 = value_86 == 3
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l3642_382eb4bc2c_1.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _storage._read_tag_722c8d56560652(value_88, _roots.operands[-1])
                        value_90 = value_89 == 4
                        if value_90:
                            value_92 = local_t2p_l3642_382eb4bc2c_1.get()
                            _stmt_stack[-1].append(value_92)
                            if value_92.tag != 4:
                                raise PortableFault(1, None)
                            value_93 = value_92._read(0)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_94)
                            value_91 = value_95
                        else:
                            value_96 = -(1.0)
                            value_91 = value_96
                        local_t2p_l3647_1bed75e947_96 = value_91
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l3642_382eb4bc2c_1.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _storage._copy_722c8d56560652(value_98, False)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("length")
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_100, value_101)
                        value_103 = value_102
                        if not value_102:
                            value_104 = local_t2p_l3647_1bed75e947_96
                            value_105 = value_104 >= 0.0
                            value_106 = value_105
                            if value_105:
                                value_107 = local_t2p_l3647_1bed75e947_96
                                value_108 = local_t2p_l3645_6f77e07672_44
                                if value_108.tag != 3:
                                    raise PortableFault(1, None)
                                value_109 = value_108._read(0)
                                _stmt_stack[-1].append(value_109)
                                if value_109 is None:
                                    raise PortableFault(1, None)
                                value_110 = value_109.get()
                                _stmt_stack[-1].append(value_110)
                                value_111 = len(value_110.cells)
                                value_112 = int(value_111) & ((1 << 64) - 1)
                                value_113 = float(value_112)
                                value_114 = value_107 < value_113
                                value_106 = value_114
                            value_115 = value_106
                            if value_106:
                                value_116 = local_t2p_l3645_6f77e07672_44
                                if value_116.tag != 3:
                                    raise PortableFault(1, None)
                                value_117 = value_116._read(1)
                                _stmt_stack[-1].append(value_117)
                                if value_117 is None:
                                    raise PortableFault(1, None)
                                value_118 = value_117.get()
                                _stmt_stack[-1].append(value_118)
                                value_119 = local_t2p_l3647_1bed75e947_96
                                value_120 = value_119
                                if math.isnan(value_120):
                                    value_120 = 0
                                elif math.isinf(value_120):
                                    value_120 = ((1 << 64) - 1) if value_120 > 0 else 0
                                else:
                                    value_120 = int(value_120)
                                value_121 = int(value_120) & ((1 << 64) - 1)
                                if value_121 < 0 or value_121 >= len(value_118.cells):
                                    raise PortableFault(1, None)
                                value_122 = value_118.cells[value_121].get()
                                value_115 = value_122
                            value_103 = value_115
                        if value_103:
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
                value_123 = local_t2p_l3645_6f77e07672_44
                value_124 = _storage._read_tag_bd2038ed2e069f(value_123, _roots.operands[-1])
                value_125 = value_124 == 33
                value_126 = value_125
                if value_125:
                    value_127 = local_t2p_l3645_6f77e07672_44
                    if value_127.tag != 33:
                        raise PortableFault(1, None)
                    value_128 = value_127._read(0)
                    _stmt_stack[-1].append(value_128)
                    value_129 = _Cell(value_128)
                    _stmt_stack[-1].append(value_129)
                    value_130 = local_t2p_l3642_382eb4bc2c_1.get()
                    _stmt_stack[-1].append(value_130)
                    value_131 = _storage._copy_722c8d56560652(value_130, False)
                    _stmt_stack[-1].append(value_131)
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    value_133 = fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_129, value_132)
                    value_134 = -(2.0)
                    value_135 = value_133 != value_134
                    value_126 = value_135
                if value_126:
                    _stmt_stack.append([])
                    try:
                        value_136 = local_t2p_l3643_507f0858b8_6
                        value_137 = _storage._copy_722c8d56560652(value_136, False)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = local_t2p_l3642_382eb4bc2c_1.get()
                        _stmt_stack[-1].append(value_139)
                        value_140 = _storage._copy_722c8d56560652(value_139, False)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(False)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_232313f05355.fn_t2p_rt_core_ts_viewHas_325887____9deb5cd959(state, value_138, value_141, value_142)
                        return value_143
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_144 = local_t2p_l3643_507f0858b8_6
                if value_144.tag != 7:
                    raise PortableFault(1, None)
                value_145 = value_144._read(0)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = local_t2p_l3642_382eb4bc2c_1.get()
                _stmt_stack[-1].append(value_147)
                value_148 = _storage._copy_722c8d56560652(value_147, False)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_146, value_149)
                local_t2p_l3648_a174e131e7_150 = value_150
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_152 = local_t2p_l3648_a174e131e7_150
                value_153 = value_152 >= 0.0
                return value_153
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

_linked_fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_3e84c00de5 = False
def fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_3e84c00de5(state, local_t2p_l3654_2f1269a62e_0):
    "Generated function: fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_3e84c00de5"
    global _linked_fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_3e84c00de5, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_3e84c00de5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_3e84c00de5 = True
    with state._heap.frame(state, (local_t2p_l3654_2f1269a62e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3654_2f1269a62e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_4)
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

_linked_fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba = False
def fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba(state, local_t2p_l3662_61f7a59b07_0, local_t2p_l3663_d4fa74798b_1):
    "Generated function: fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba"
    global _linked_fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba, unit_51fda80c043a, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba = True
    with state._heap.frame(state, (local_t2p_l3662_61f7a59b07_0, local_t2p_l3663_d4fa74798b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3663_d4fa74798b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3664_a724dc8c4a_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3664_a724dc8c4a_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3662_61f7a59b07_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3664_a724dc8c4a_8
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984(state, value_12, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb = False
def fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb(state, local_t2p_l3691_9acec7227e_0, local_t2p_l3692_0d13699563_1):
    "Generated function: fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb"
    global _linked_fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb, unit_51fda80c043a, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb = True
    with state._heap.frame(state, (local_t2p_l3691_9acec7227e_0, local_t2p_l3692_0d13699563_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3692_0d13699563_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3693_7a49d0b60d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3693_7a49d0b60d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3692_0d13699563_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l3694_e27f55dbb3_11 = value_11
                _roots.scopes[-1].append(local_t2p_l3694_e27f55dbb3_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3693_7a49d0b60d_6
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 != 7
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("Reflect.setPrototypeOf called on non-object")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16)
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
                value_18 = local_t2p_l3694_e27f55dbb3_11
                value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                value_20 = value_19 != 7
                value_21 = value_20
                if value_20:
                    value_22 = local_t2p_l3694_e27f55dbb3_11
                    value_23 = _storage._read_tag_722c8d56560652(value_22, _roots.operands[-1])
                    value_24 = value_23 != 1
                    value_21 = value_24
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l3694_e27f55dbb3_11
                        value_26 = _storage._copy_722c8d56560652(value_25, False)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_prototypeArgumentFault_33_f28c001013(state, value_27)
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
                value_29 = local_t2p_l3693_7a49d0b60d_6
                if value_29.tag != 7:
                    raise PortableFault(1, None)
                value_30 = value_29._read(0)
                _stmt_stack[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = (value_31._fields[6].get() if value_31._addressed & (1 << 6) else value_31._fields[6])
                _stmt_stack[-1].append(value_32)
                value_33 = _storage._read_tag_bd2038ed2e069f(value_32, _roots.operands[-1])
                value_34 = value_33 == 1
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l3693_7a49d0b60d_6
                        value_36 = _storage._copy_722c8d56560652(value_35, False)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l3694_e27f55dbb3_11
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = fn_t2p_rt_core_ts_proxySetPrototype_261877__93ffa084a8(state, value_37, value_40)
                        value_42 = value_41
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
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
                value_44 = local_t2p_l3693_7a49d0b60d_6
                if value_44.tag != 7:
                    raise PortableFault(1, None)
                value_45 = value_44._read(0)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l3694_e27f55dbb3_11
                value_50 = _storage._copy_722c8d56560652(value_49, False)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_48, value_51)
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_53 = True
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        state._heap.poll()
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
                value_55 = local_t2p_l3693_7a49d0b60d_6
                if value_55.tag != 7:
                    raise PortableFault(1, None)
                value_56 = value_55._read(0)
                _stmt_stack[-1].append(value_56)
                value_57 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _reference_identity(value_56) == _reference_identity(value_57)
                value_59 = value_58
                if not value_58:
                    value_60 = local_t2p_l3693_7a49d0b60d_6
                    if value_60.tag != 7:
                        raise PortableFault(1, None)
                    value_61 = value_60._read(0)
                    _stmt_stack[-1].append(value_61)
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    _stmt_stack[-1].append(value_62)
                    value_63 = (value_62._fields[6].get() if value_62._addressed & (1 << 6) else value_62._fields[6])
                    _stmt_stack[-1].append(value_63)
                    value_64 = _storage._read_tag_bd2038ed2e069f(value_63, _roots.operands[-1])
                    value_65 = value_64 == 35
                    value_59 = value_65
                value_66 = value_59
                if not value_59:
                    value_67 = local_t2p_l3693_7a49d0b60d_6
                    if value_67.tag != 7:
                        raise PortableFault(1, None)
                    value_68 = value_67._read(0)
                    _stmt_stack[-1].append(value_68)
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68.get()
                    _stmt_stack[-1].append(value_69)
                    value_70 = (value_69._fields[6].get() if value_69._addressed & (1 << 6) else value_69._fields[6])
                    _stmt_stack[-1].append(value_70)
                    value_71 = _storage._read_tag_bd2038ed2e069f(value_70, _roots.operands[-1])
                    value_72 = value_71 == 36
                    value_66 = value_72
                value_73 = value_66
                if not value_66:
                    value_74 = local_t2p_l3693_7a49d0b60d_6
                    if value_74.tag != 7:
                        raise PortableFault(1, None)
                    value_75 = value_74._read(0)
                    _stmt_stack[-1].append(value_75)
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75.get()
                    _stmt_stack[-1].append(value_76)
                    value_77 = (value_76._fields[9].get() if value_76._addressed & (1 << 9) else value_76._fields[9])
                    value_78 = not (value_77)
                    value_73 = value_78
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_79 = False
                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
                        _stmt_stack[-1].append(value_80)
                        state._heap.poll()
                        _roots.operands[0].append(value_80)
                        return value_80
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_81 = local_t2p_l3694_e27f55dbb3_11
                value_82 = _storage._copy_722c8d56560652(value_81, False)
                local_t2p_l3695_f68f722cfb_82 = _roots.bind(_Cell(value_82))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_84 = local_t2p_l3695_f68f722cfb_82.get()
                        value_85 = _storage._read_tag_722c8d56560652(value_84, None)
                        value_86 = value_85 == 7
                        value_87 = value_86
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_87:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_88 = local_t2p_l3695_f68f722cfb_82.get()
                            _stmt_stack[-1].append(value_88)
                            value_89 = _storage._copy_722c8d56560652(value_88, False)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l3693_7a49d0b60d_6
                            value_92 = _storage._copy_722c8d56560652(value_91, False)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_90, value_93)
                            if value_94:
                                _stmt_stack.append([])
                                try:
                                    value_95 = False
                                    value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_95,))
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
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_97 = local_t2p_l3695_f68f722cfb_82.get()
                            _stmt_stack[-1].append(value_97)
                            if value_97.tag != 7:
                                raise PortableFault(1, None)
                            value_98 = value_97._read(0)
                            _stmt_stack[-1].append(value_98)
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = (value_99._fields[6].get() if value_99._addressed & (1 << 6) else value_99._fields[6])
                            _stmt_stack[-1].append(value_100)
                            value_101 = _storage._read_tag_bd2038ed2e069f(value_100, _roots.operands[-1])
                            value_102 = value_101 == 1
                            if value_102:
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                            value_103 = local_t2p_l3695_f68f722cfb_82.get()
                            _stmt_stack[-1].append(value_103)
                            if value_103.tag != 7:
                                raise PortableFault(1, None)
                            value_104 = value_103._read(0)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_105)
                            _stmt_stack[-1].append(value_106)
                            local_t2p_l3695_f68f722cfb_82.value = _storage._store_722c8d56560652(local_t2p_l3695_f68f722cfb_82.value, value_106)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_107 = None
                try:
                    value_109 = local_t2p_l3693_7a49d0b60d_6
                    if value_109.tag != 7:
                        raise PortableFault(1, None)
                    value_110 = value_109._read(0)
                    if value_110 is None:
                        raise PortableFault(1, None)
                    value_111 = value_110.get()
                    value_108 = value_111
                except PortableFault as value_112:
                    value_107 = value_112
                    value_108 = None
                value_113 = local_t2p_l3694_e27f55dbb3_11
                value_114 = _storage._copy_722c8d56560652(value_113, False)
                if value_107 is not None:
                    raise value_107
                value_108._cell(0).value = _storage._store_722c8d56560652(value_108._cell(0).value, value_114)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_115 = True
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_115,))
                _stmt_stack[-1].append(value_116)
                state._heap.poll()
                _roots.operands[0].append(value_116)
                return value_116
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a = False
def fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a(state, local_t2p_l3703_e8ba2872d7_0, local_t2p_l3704_39d18b219f_1):
    "Generated function: fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a"
    global _linked_fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a, unit_51fda80c043a, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a = True
    with state._heap.frame(state, (local_t2p_l3703_e8ba2872d7_0, local_t2p_l3704_39d18b219f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3704_39d18b219f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3705_091cac394d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3705_091cac394d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3705_091cac394d_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Object.defineProperties called on non-object")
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
                value_13 = local_t2p_l3705_091cac394d_6
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3704_39d18b219f_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_defineProperties_333642___ac5e833959(state, value_15, value_20)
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_testObjectIntegrity_34871_5519a5387d = False
def fn_t2p_rt_core_ts_testObjectIntegrity_34871_5519a5387d(state, local_t2p_l3802_9a035e759e_0, local_t2p_l3803_409e33991c_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_testObjectIntegrity_34871_5519a5387d"
    global _linked_fn_t2p_rt_core_ts_testObjectIntegrity_34871_5519a5387d, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_testObjectIntegrity_34871_5519a5387d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_testObjectIntegrity_34871_5519a5387d = True
    with state._heap.frame(state, (local_t2p_l3802_9a035e759e_0, local_t2p_l3803_409e33991c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3802_9a035e759e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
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
            with _roots.heap.statement_context:
                value_6 = local_t2p_l3802_9a035e759e_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6.tag != 7:
                    raise PortableFault(1, None)
                value_7 = value_6._read(0)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_bd2038ed2e069f(value_9, _roots.operands[-1])
                value_11 = value_10 == 1
                if value_11:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l3802_9a035e759e_0.get()
                            _stmt_stack[-1].append(value_12)
                            value_13 = _storage._copy_722c8d56560652(value_12, False)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_14)
                            if value_15:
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
                            value_16 = local_t2p_l3802_9a035e759e_0.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = _storage._copy_722c8d56560652(value_16, False)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09(state, value_18)
                            _stmt_stack[-1].append(value_19)
                            local_t2p_l3804_9fb21ab27d_19 = _roots.bind(_Cell(value_19))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l3805_5e3206696f_20 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_22 = local_t2p_l3805_5e3206696f_20
                                        value_23 = local_t2p_l3804_9fb21ab27d_19.get()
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
                                        def value_30():
                                            nonlocal local_t2p_l3805_5e3206696f_20
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_31 = local_t2p_l3802_9a035e759e_0.get()
                                                    _stmt_stack[-1].append(value_31)
                                                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                                                    _stmt_stack[-1].append(value_32)
                                                    value_33 = _Cell(value_32)
                                                    _stmt_stack[-1].append(value_33)
                                                    value_34 = local_t2p_l3804_9fb21ab27d_19.get()
                                                    _stmt_stack[-1].append(value_34)
                                                    if value_34 is None:
                                                        raise PortableFault(1, None)
                                                    value_35 = value_34.get()
                                                    _stmt_stack[-1].append(value_35)
                                                    value_36 = local_t2p_l3805_5e3206696f_20
                                                    value_37 = value_36
                                                    if math.isnan(value_37):
                                                        value_37 = 0
                                                    elif math.isinf(value_37):
                                                        value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                                    else:
                                                        value_37 = int(value_37)
                                                    value_38 = int(value_37) & ((1 << 64) - 1)
                                                    if value_38 < 0 or value_38 >= len(value_35.cells):
                                                        raise PortableFault(1, None)
                                                    value_39 = value_35.cells[value_38].get()
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = _storage._copy_722c8d56560652(value_39, False)
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = _Cell(value_40)
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131(state, value_33, value_41)
                                                    _stmt_stack[-1].append(value_42)
                                                    local_t2p_l3806_15eaeeb1c6_42 = value_42
                                                    _roots.scopes[-1].append(local_t2p_l3806_15eaeeb1c6_42)
                                                with _roots.heap.statement_context:
                                                    value_44 = local_t2p_l3806_15eaeeb1c6_42
                                                    value_45 = _storage._read_tag_722c8d56560652(value_44, _roots.operands[-1])
                                                    value_46 = value_45 == 0
                                                    if value_46:
                                                        with _roots.heap.statement_context:
                                                            raise _Continue()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_47 = local_t2p_l3806_15eaeeb1c6_42
                                                    value_48 = _storage._copy_722c8d56560652(value_47, False)
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = _Cell(value_48)
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = _Cell("configurable")
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_49, value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52)
                                                    if value_53:
                                                        with _roots.heap.statement_context:
                                                            raise _Return(False)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_54 = local_t2p_l3803_409e33991c_1.get()
                                                    value_55 = value_54
                                                    if value_54:
                                                        value_56 = local_t2p_l3806_15eaeeb1c6_42
                                                        value_57 = _storage._copy_722c8d56560652(value_56, False)
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = _Cell(value_57)
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = _Cell("writable")
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_58, value_59)
                                                        value_55 = value_60
                                                    value_61 = value_55
                                                    if value_55:
                                                        value_62 = local_t2p_l3806_15eaeeb1c6_42
                                                        value_63 = _storage._copy_722c8d56560652(value_62, False)
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = _Cell(value_63)
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = _Cell("writable")
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = _Cell(value_66)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_67)
                                                        value_61 = value_68
                                                    if value_61:
                                                        with _roots.heap.statement_context:
                                                            raise _Return(False)
                                                    else:
                                                        pass
                                        value_30()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_69():
                                            nonlocal local_t2p_l3805_5e3206696f_20
                                            try:
                                                value_70 = local_t2p_l3805_5e3206696f_20
                                                value_71 = value_70 + 1.0
                                                local_t2p_l3805_5e3206696f_20 = value_71
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_69()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            return True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_72 = local_t2p_l3802_9a035e759e_0.get()
                _stmt_stack[-1].append(value_72)
                if value_72.tag != 7:
                    raise PortableFault(1, None)
                value_73 = value_72._read(0)
                _stmt_stack[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _stmt_stack[-1].append(value_74)
                value_75 = (value_74._fields[9].get() if value_74._addressed & (1 << 9) else value_74._fields[9])
                if value_75:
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
                value_76 = local_t2p_l3802_9a035e759e_0.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _storage._copy_722c8d56560652(value_76, False)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_78)
                _stmt_stack[-1].append(value_79)
                local_t2p_l3807_27974be12e_79 = value_79
                _roots.scopes[-1].append(local_t2p_l3807_27974be12e_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_81 = local_t2p_l3802_9a035e759e_0.get()
                if value_81.tag != 7:
                    raise PortableFault(1, None)
                value_82 = value_81._read(0)
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82.get()
                value_84 = (value_83._fields[6].get() if value_83._addressed & (1 << 6) else value_83._fields[6])
                value_85 = _storage._copy_bd2038ed2e069f(value_84, False)
                local_t2p_l3808_832fb6602a_85 = _roots.bind(_Cell(value_85))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_87 = local_t2p_l3808_832fb6602a_85.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _storage._read_tag_bd2038ed2e069f(value_87, _roots.operands[-1])
                value_89 = value_88 == 3
                if value_89:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l3809_177c7c6a7e_89 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_91 = local_t2p_l3809_177c7c6a7e_89
                                    value_92 = local_t2p_l3808_832fb6602a_85.get()
                                    if value_92.tag != 3:
                                        raise PortableFault(1, None)
                                    value_93 = value_92._read(1)
                                    if value_93 is None:
                                        raise PortableFault(1, None)
                                    value_94 = value_93.get()
                                    value_95 = len(value_94.cells)
                                    value_96 = int(value_95) & ((1 << 64) - 1)
                                    value_97 = float(value_96)
                                    value_98 = value_91 < value_97
                                    value_99 = value_98
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_99:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_100 = local_t2p_l3808_832fb6602a_85.get()
                                        _stmt_stack[-1].append(value_100)
                                        if value_100.tag != 3:
                                            raise PortableFault(1, None)
                                        value_101 = value_100._read(1)
                                        _stmt_stack[-1].append(value_101)
                                        if value_101 is None:
                                            raise PortableFault(1, None)
                                        value_102 = value_101.get()
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = local_t2p_l3809_177c7c6a7e_89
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
                                        value_107 = value_106
                                        if value_106:
                                            value_108 = local_t2p_l3808_832fb6602a_85.get()
                                            _stmt_stack[-1].append(value_108)
                                            if value_108.tag != 3:
                                                raise PortableFault(1, None)
                                            value_109 = value_108._read(2)
                                            _stmt_stack[-1].append(value_109)
                                            if value_109 is None:
                                                raise PortableFault(1, None)
                                            value_110 = value_109.get()
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = (value_110._fields[3].get() if value_110._addressed & (1 << 3) else value_110._fields[3])
                                            value_112 = not (value_111)
                                            value_113 = value_112
                                            if not value_112:
                                                value_114 = local_t2p_l3803_409e33991c_1.get()
                                                value_115 = value_114
                                                if value_114:
                                                    value_116 = local_t2p_l3808_832fb6602a_85.get()
                                                    _stmt_stack[-1].append(value_116)
                                                    if value_116.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_117 = value_116._read(2)
                                                    _stmt_stack[-1].append(value_117)
                                                    if value_117 is None:
                                                        raise PortableFault(1, None)
                                                    value_118 = value_117.get()
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = (value_118._fields[2].get() if value_118._addressed & (1 << 2) else value_118._fields[2])
                                                    value_120 = not (value_119)
                                                    value_115 = value_120
                                                value_113 = value_115
                                            value_107 = value_113
                                        if value_107:
                                            def value_121():
                                                nonlocal local_t2p_l3809_177c7c6a7e_89
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Return(False)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_121()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_122 = local_t2p_l3809_177c7c6a7e_89
                                        value_123 = value_122 + 1.0
                                        local_t2p_l3809_177c7c6a7e_89 = value_123
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3810_4555cb7382_123 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_125 = local_t2p_l3810_4555cb7382_123
                            value_126 = local_t2p_l3807_27974be12e_79
                            if value_126 is None:
                                raise PortableFault(1, None)
                            value_127 = value_126.get()
                            value_128 = len(value_127.cells)
                            value_129 = int(value_128) & ((1 << 64) - 1)
                            value_130 = float(value_129)
                            value_131 = value_125 < value_130
                            value_132 = value_131
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_132:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_133 = local_t2p_l3807_27974be12e_79
                                    if value_133 is None:
                                        raise PortableFault(1, None)
                                    value_134 = value_133.get()
                                    value_135 = local_t2p_l3810_4555cb7382_123
                                    value_136 = value_135
                                    if math.isnan(value_136):
                                        value_136 = 0
                                    elif math.isinf(value_136):
                                        value_136 = ((1 << 64) - 1) if value_136 > 0 else 0
                                    else:
                                        value_136 = int(value_136)
                                    value_137 = int(value_136) & ((1 << 64) - 1)
                                    if value_137 < 0 or value_137 >= len(value_134.cells):
                                        raise PortableFault(1, None)
                                    value_138 = value_134.cells[value_137].get()
                                    value_139 = _storage._copy_722c8d56560652(value_138, False)
                                    local_t2p_l3811_3d0f0b9db5_139 = _roots.bind(_Cell(value_139))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_141 = local_t2p_l3808_832fb6602a_85.get()
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = _storage._read_tag_bd2038ed2e069f(value_141, _roots.operands[-1])
                                    value_143 = value_142 == 30
                                    value_144 = value_143
                                    if value_143:
                                        value_145 = local_t2p_l3811_3d0f0b9db5_139.get()
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = _storage._read_tag_722c8d56560652(value_145, _roots.operands[-1])
                                        value_147 = value_146 == 4
                                        value_144 = value_147
                                    if value_144:
                                        def value_148():
                                            nonlocal local_t2p_l3810_4555cb7382_123
                                            _stmt_stack.append([])
                                            try:
                                                value_149 = local_t2p_l3808_832fb6602a_85.get()
                                                _stmt_stack[-1].append(value_149)
                                                if value_149.tag != 30:
                                                    raise PortableFault(1, None)
                                                value_150 = value_149._read(1)
                                                _stmt_stack[-1].append(value_150)
                                                value_151 = _Cell(value_150)
                                                _stmt_stack[-1].append(value_151)
                                                value_152 = local_t2p_l3811_3d0f0b9db5_139.get()
                                                _stmt_stack[-1].append(value_152)
                                                if value_152.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_153 = value_152._read(0)
                                                value_154 = _Cell(value_153)
                                                _stmt_stack[-1].append(value_154)
                                                value_155 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_151, value_154)
                                                local_t2p_l3812_909b6b106b_155 = value_155
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_157 = local_t2p_l3812_909b6b106b_155
                                                value_158 = value_157 >= 0.0
                                                if value_158:
                                                    with _roots.heap.statement_context:
                                                        value_159 = local_t2p_l3808_832fb6602a_85.get()
                                                        _stmt_stack[-1].append(value_159)
                                                        if value_159.tag != 30:
                                                            raise PortableFault(1, None)
                                                        value_160 = value_159._read(0)
                                                        _stmt_stack[-1].append(value_160)
                                                        if value_160 is None:
                                                            raise PortableFault(1, None)
                                                        value_161 = value_160.get()
                                                        _stmt_stack[-1].append(value_161)
                                                        value_162 = local_t2p_l3812_909b6b106b_155
                                                        value_163 = value_162
                                                        if math.isnan(value_163):
                                                            value_163 = 0
                                                        elif math.isinf(value_163):
                                                            value_163 = ((1 << 64) - 1) if value_163 > 0 else 0
                                                        else:
                                                            value_163 = int(value_163)
                                                        value_164 = int(value_163) & ((1 << 64) - 1)
                                                        if value_164 < 0 or value_164 >= len(value_161.cells):
                                                            raise PortableFault(1, None)
                                                        value_165 = value_161.cells[value_164].get()
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = _Cell(value_165)
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = _Cell(True)
                                                        _stmt_stack[-1].append(value_167)
                                                        value_168 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_166, value_167)
                                                        _stmt_stack[-1].append(value_168)
                                                    with _roots.heap.statement_context:
                                                        value_169 = local_t2p_l3803_409e33991c_1.get()
                                                        if value_169:
                                                            with _roots.heap.statement_context:
                                                                raise _Return(False)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        raise _Continue()
                                                else:
                                                    pass
                                        value_148()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_170 = local_t2p_l3802_9a035e759e_0.get()
                                    _stmt_stack[-1].append(value_170)
                                    if value_170.tag != 7:
                                        raise PortableFault(1, None)
                                    value_171 = value_170._read(0)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = local_t2p_l3811_3d0f0b9db5_139.get()
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = _storage._copy_722c8d56560652(value_173, False)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = _Cell(value_174)
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_172, value_175)
                                    local_t2p_l3813_54c1e1b8cc_176 = value_176
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_178 = local_t2p_l3813_54c1e1b8cc_176
                                    value_179 = value_178 >= 0.0
                                    if value_179:
                                        def value_180():
                                            nonlocal local_t2p_l3810_4555cb7382_123, local_t2p_l3813_54c1e1b8cc_176
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_181 = local_t2p_l3802_9a035e759e_0.get()
                                                    if value_181.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_182 = value_181._read(0)
                                                    if value_182 is None:
                                                        raise PortableFault(1, None)
                                                    value_183 = value_182.get()
                                                    value_184 = (value_183._fields[3].get() if value_183._addressed & (1 << 3) else value_183._fields[3])
                                                    if value_184 is None:
                                                        raise PortableFault(1, None)
                                                    value_185 = value_184.get()
                                                    value_186 = local_t2p_l3813_54c1e1b8cc_176
                                                    value_187 = value_186
                                                    if math.isnan(value_187):
                                                        value_187 = 0
                                                    elif math.isinf(value_187):
                                                        value_187 = ((1 << 64) - 1) if value_187 > 0 else 0
                                                    else:
                                                        value_187 = int(value_187)
                                                    value_188 = int(value_187) & ((1 << 64) - 1)
                                                    if value_188 < 0 or value_188 >= len(value_185.cells):
                                                        raise PortableFault(1, None)
                                                    value_189 = value_185.cells[value_188].get()
                                                    local_t2p_l3814_710ed1b332_189 = value_189
                                                    _roots.scopes[-1].append(local_t2p_l3814_710ed1b332_189)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_191 = local_t2p_l3814_710ed1b332_189
                                                    if value_191 is None:
                                                        raise PortableFault(1, None)
                                                    value_192 = value_191.get()
                                                    _stmt_stack[-1].append(value_192)
                                                    value_193 = (value_192._fields[7].get() if value_192._addressed & (1 << 7) else value_192._fields[7])
                                                    value_194 = value_193
                                                    if not value_193:
                                                        value_195 = local_t2p_l3803_409e33991c_1.get()
                                                        value_196 = value_195
                                                        if value_195:
                                                            value_197 = local_t2p_l3814_710ed1b332_189
                                                            if value_197 is None:
                                                                raise PortableFault(1, None)
                                                            value_198 = value_197.get()
                                                            _stmt_stack[-1].append(value_198)
                                                            value_199 = (value_198._fields[4].get() if value_198._addressed & (1 << 4) else value_198._fields[4])
                                                            value_200 = not (value_199)
                                                            value_196 = value_200
                                                        value_201 = value_196
                                                        if value_196:
                                                            value_202 = local_t2p_l3814_710ed1b332_189
                                                            if value_202 is None:
                                                                raise PortableFault(1, None)
                                                            value_203 = value_202.get()
                                                            _stmt_stack[-1].append(value_203)
                                                            value_204 = (value_203._fields[6].get() if value_203._addressed & (1 << 6) else value_203._fields[6])
                                                            value_201 = value_204
                                                        value_194 = value_201
                                                    if value_194:
                                                        with _roots.heap.statement_context:
                                                            raise _Return(False)
                                                    else:
                                                        pass
                                        value_180()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_205 = local_t2p_l3810_4555cb7382_123
                                value_206 = value_205 + 1.0
                                local_t2p_l3810_4555cb7382_123 = value_206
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

_linked_fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa = False
def fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa(state, local_t2p_l4119_433d2e3278_0, local_t2p_l4120_7a046de6a2_1):
    "Generated function: fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa"
    global _linked_fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa = True
    with state._heap.frame(state, (local_t2p_l4119_433d2e3278_0, local_t2p_l4120_7a046de6a2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l4119_433d2e3278_0.get()
                value_4 = local_t2p_l4120_7a046de6a2_1.get()
                value_5 = value_3 + value_4
                local_t2p_l4121_d223039a50_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l4121_d223039a50_5
                value_8 = local_t2p_l4119_433d2e3278_0.get()
                value_9 = value_7 - value_8
                local_t2p_l4122_5101f5d3d0_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l4121_d223039a50_5
                        value_12 = local_t2p_l4119_433d2e3278_0.get()
                        value_13 = local_t2p_l4121_d223039a50_5
                        value_14 = local_t2p_l4122_5101f5d3d0_9
                        value_15 = value_13 - value_14
                        value_16 = value_12 - value_15
                        value_17 = local_t2p_l4120_7a046de6a2_1.get()
                        value_18 = local_t2p_l4122_5101f5d3d0_9
                        value_19 = value_17 - value_18
                        value_20 = value_16 + value_19
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ExtendedNumber_382091____516e031c32(value_11, value_20)
                        local_t2p_l4123_e08087cbf6_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l4123_e08087cbf6_21)
                    value_24 = value_23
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

_linked_fn_t2p_rt_core_ts_positiveLog_383178____c086122ddf = False
def fn_t2p_rt_core_ts_positiveLog_383178____c086122ddf(state, local_t2p_l4144_a925c78a45_0):
    "Generated function: fn_t2p_rt_core_ts_positiveLog_383178____c086122ddf"
    global _linked_fn_t2p_rt_core_ts_positiveLog_383178____c086122ddf, unit_73e301235121, unit_7b3fe7ddb961, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_positiveLog_383178____c086122ddf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_positiveLog_383178____c086122ddf = True
    with state._heap.frame(state, (local_t2p_l4144_a925c78a45_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l4144_a925c78a45_0.get()
                local_t2p_l4145_8b0ffa2aab_2 = value_2
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l4146_65b59192b6_3 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_5 = local_t2p_l4145_8b0ffa2aab_2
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
                            value_8 = local_t2p_l4145_8b0ffa2aab_2
                            if 2.0 == 0.0:
                                value_9 = float('nan') if value_8 == 0.0 or math.isnan(value_8) else math.copysign(float('inf'), value_8 * math.copysign(1.0, 2.0))
                            else:
                                value_9 = value_8 / 2.0
                            local_t2p_l4145_8b0ffa2aab_2 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_10 = local_t2p_l4146_65b59192b6_3
                            value_11 = value_10 + 1.0
                            local_t2p_l4146_65b59192b6_3 = value_11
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
                        value_12 = local_t2p_l4145_8b0ffa2aab_2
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
                            value_15 = local_t2p_l4145_8b0ffa2aab_2
                            value_16 = value_15 * 2.0
                            local_t2p_l4145_8b0ffa2aab_2 = value_16
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_17 = local_t2p_l4146_65b59192b6_3
                            value_18 = value_17 - 1.0
                            local_t2p_l4146_65b59192b6_3 = value_18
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
                value_19 = local_t2p_l4146_65b59192b6_3
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab(state)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_73e301235121.fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_22, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l4147_15515b1cc0_25 = value_25
                _roots.scopes[-1].append(local_t2p_l4147_15515b1cc0_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l4145_8b0ffa2aab_2
                value_28 = value_27 == 1.0
                if value_28:
                    try:
                        value_29 = local_t2p_l4147_15515b1cc0_25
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
                value_30 = local_t2p_l4145_8b0ffa2aab_2
                value_31 = value_30 - 1.0
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l4145_8b0ffa2aab_2
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(1.0)
                _stmt_stack[-1].append(value_37)
                value_38 = fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_73e301235121.fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a(state, value_34, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l4148_e82a84fde1_40 = value_40
                _roots.scopes[-1].append(local_t2p_l4148_e82a84fde1_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l4148_e82a84fde1_40
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l4148_e82a84fde1_40
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_73e301235121.fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_43, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l4149_999e790ad6_46 = value_46
                _roots.scopes[-1].append(local_t2p_l4149_999e790ad6_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_48)
                _stmt_stack[-1].append(value_49)
                local_t2p_l4150_0ba721710f_49 = _roots.bind(_Cell(value_49))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l4151_292d28aaaf_50 = 45.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_52 = local_t2p_l4151_292d28aaaf_50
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
                                value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = local_t2p_l4151_292d28aaaf_50
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_73e301235121.fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a(state, value_57, value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l4149_999e790ad6_46
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l4150_0ba721710f_49.get()
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_73e301235121.fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_65, value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33(state, value_63, value_69)
                                _stmt_stack[-1].append(value_70)
                                local_t2p_l4150_0ba721710f_49.value = value_70
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_71 = local_t2p_l4151_292d28aaaf_50
                                value_72 = value_71 - 2.0
                                local_t2p_l4151_292d28aaaf_50 = value_72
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
                value_73 = local_t2p_l4147_15515b1cc0_25
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l4148_e82a84fde1_40
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l4150_0ba721710f_49.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_73e301235121.fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_76, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33(state, value_74, value_80)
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

_linked_fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053 = False
def fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053(state, local_t2p_l4207_6dbb198d4e_0, local_t2p_l4208_f232ab0629_1):
    "Generated function: fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053"
    global _linked_fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053, unit_51fda80c043a, unit_524762336638, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053 = True
    with state._heap.frame(state, (local_t2p_l4207_6dbb198d4e_0, local_t2p_l4208_f232ab0629_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4207_6dbb198d4e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("toFixed")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3(state, value_5, value_6)
                local_t2p_l4209_5df677d5dc_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l4208_f232ab0629_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_13)
                local_t2p_l4210_8eb89fc7f6_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l4210_8eb89fc7f6_14
                value_17 = value_16 < 0.0
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l4210_8eb89fc7f6_14
                    value_20 = value_19 > 100.0
                    value_18 = value_20
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("toFixed() digits argument must be between 0 and 100")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_25)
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
                value_27 = local_t2p_l4209_5df677d5dc_7
                value_28 = value_27 < 0.0
                if value_28:
                    value_30 = local_t2p_l4209_5df677d5dc_7
                    value_31 = -(value_30)
                    value_29 = value_31
                else:
                    value_32 = local_t2p_l4209_5df677d5dc_7
                    value_29 = value_32
                local_t2p_l4211_5453d717e4_32 = value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l4211_5453d717e4_32
                value_35 = local_t2p_l4211_5453d717e4_32
                value_36 = value_34 != value_35
                value_37 = value_36
                if not value_36:
                    value_38 = local_t2p_l4211_5453d717e4_32
                    value_39 = value_38 >= 1e21
                    value_37 = value_39
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l4209_5df677d5dc_7
                        value_41 = value_40
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_41,))
                        _stmt_stack[-1].append(value_42)
                        state._heap.poll()
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_43)
                        value_45 = value_44
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_47 = local_t2p_l4210_8eb89fc7f6_14
                local_t2p_l4212_8622373f0d_47 = value_47
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_49 = local_t2p_l4211_5453d717e4_32
                        value_50 = value_49 >= 9007199254740992.0
                        value_51 = value_50
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_51:
                        break
                    try:
                        try:
                            value_52 = local_t2p_l4211_5453d717e4_32
                            if 2.0 == 0.0:
                                value_53 = float('nan') if value_52 == 0.0 or math.isnan(value_52) else math.copysign(float('inf'), value_52 * math.copysign(1.0, 2.0))
                            else:
                                value_53 = value_52 / 2.0
                            local_t2p_l4211_5453d717e4_32 = value_53
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_54 = local_t2p_l4212_8622373f0d_47
                            value_55 = value_54 + 1.0
                            local_t2p_l4212_8622373f0d_47 = value_55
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
                        value_56 = local_t2p_l4211_5453d717e4_32
                        if 1.0 == 0.0:
                            value_57 = float('nan')
                        else:
                            try:
                                value_57 = math.fmod(value_56, 1.0)
                            except ValueError:
                                value_57 = float('nan')
                        value_58 = value_57 != 0.0
                        value_59 = value_58
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_59:
                        break
                    try:
                        try:
                            value_60 = local_t2p_l4211_5453d717e4_32
                            value_61 = value_60 * 2.0
                            local_t2p_l4211_5453d717e4_32 = value_61
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_62 = local_t2p_l4212_8622373f0d_47
                            value_63 = value_62 - 1.0
                            local_t2p_l4212_8622373f0d_47 = value_63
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
                value_64 = local_t2p_l4211_5453d717e4_32
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magFromSmall_129_27f4edd5ac(state, value_65)
                _stmt_stack[-1].append(value_66)
                local_t2p_l4213_33d4b6fa6a_66 = _roots.bind(_Cell(value_66))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l4214_b4eea198d3_67 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_69 = local_t2p_l4214_b4eea198d3_67
                            value_70 = local_t2p_l4210_8eb89fc7f6_14
                            value_71 = value_69 < value_70
                            value_72 = value_71
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_72:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_73 = local_t2p_l4213_33d4b6fa6a_66.get()
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(5.0)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(0.0)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magMulSmallAdd_1_e6426dc3fc(state, value_74, value_75, value_76)
                                _stmt_stack[-1].append(value_77)
                                local_t2p_l4213_33d4b6fa6a_66.value = value_77
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_78 = local_t2p_l4214_b4eea198d3_67
                                value_79 = value_78 + 1.0
                                local_t2p_l4214_b4eea198d3_67 = value_79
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
                value_80 = local_t2p_l4212_8622373f0d_47
                value_81 = value_80 < 0.0
                if value_81:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_82 = _Cell(1.0)
                                    value_83 = _Vector([value_82], 1)
                                    local_t2p_l4215_4ac742d6ca_83 = _roots.bind(_Cell(value_83))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_85 = _roots.keep(local_t2p_l4215_4ac742d6ca_83)
                                value_86 = value_85
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l4212_8622373f0d_47
                            value_89 = -(value_88)
                            value_90 = value_89 - 1.0
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftLeft_587_78158362b8(state, value_87, value_91)
                            _stmt_stack[-1].append(value_92)
                            local_t2p_l4216_bfb09e4f81_92 = value_92
                            _roots.scopes[-1].append(local_t2p_l4216_bfb09e4f81_92)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_94 = local_t2p_l4213_33d4b6fa6a_66.get()
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = local_t2p_l4216_bfb09e4f81_92
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magAdd_3331____1ff7b303bb(state, value_95, value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l4212_8622373f0d_47
                            value_101 = -(value_100)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftRight_62_1b3777c68e(state, value_99, value_102)
                            _stmt_stack[-1].append(value_103)
                            local_t2p_l4213_33d4b6fa6a_66.value = value_103
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        value_104 = local_t2p_l4213_33d4b6fa6a_66.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l4212_8622373f0d_47
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftLeft_587_78158362b8(state, value_105, value_107)
                        _stmt_stack[-1].append(value_108)
                        local_t2p_l4213_33d4b6fa6a_66.value = value_108
                    except (_Return, _Thrown) as _stmt_error:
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
                value_109 = local_t2p_l4213_33d4b6fa6a_66.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(10.0)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magToDigits_2296_98ad26e891(state, value_110, value_111)
                _stmt_stack[-1].append(value_112)
                local_t2p_l4217_2a4dca259f_112 = value_112
                _roots.scopes[-1].append(local_t2p_l4217_2a4dca259f_112)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_114 = local_t2p_l4209_5df677d5dc_7
                value_115 = value_114 < 0.0
                if value_115:
                    value_116 = "-"
                else:
                    value_116 = ""
                local_t2p_l4218_9104195bbd_116 = value_116
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                _stmt_stack.append([])
                try:
                    value_118 = local_t2p_l4217_2a4dca259f_112
                    if value_118 is None:
                        raise PortableFault(1, None)
                    value_119 = value_118.get()
                    _stmt_stack[-1].append(value_119)
                    value_120 = len(value_119.cells)
                    value_121 = int(value_120) & ((1 << 64) - 1)
                    value_122 = float(value_121)
                    value_123 = local_t2p_l4210_8eb89fc7f6_14
                    value_124 = value_122 > value_123
                    if value_124:
                        value_125 = 0.0
                    else:
                        value_126 = local_t2p_l4217_2a4dca259f_112
                        if value_126 is None:
                            raise PortableFault(1, None)
                        value_127 = value_126.get()
                        _stmt_stack[-1].append(value_127)
                        value_128 = len(value_127.cells)
                        value_129 = int(value_128) & ((1 << 64) - 1)
                        value_130 = float(value_129)
                        value_131 = local_t2p_l4210_8eb89fc7f6_14
                        value_132 = value_130 - value_131
                        value_133 = value_132 - 1.0
                        value_125 = value_133
                    local_t2p_l4219_a4b7c02d16_133 = value_125
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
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
                            value_135 = local_t2p_l4219_a4b7c02d16_133
                            value_136 = local_t2p_l4217_2a4dca259f_112
                            if value_136 is None:
                                raise PortableFault(1, None)
                            value_137 = value_136.get()
                            value_138 = len(value_137.cells)
                            value_139 = int(value_138) & ((1 << 64) - 1)
                            value_140 = float(value_139)
                            value_141 = value_135 < value_140
                            value_142 = value_141
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_142:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_143 = local_t2p_l4219_a4b7c02d16_133
                                value_144 = local_t2p_l4217_2a4dca259f_112
                                if value_144 is None:
                                    raise PortableFault(1, None)
                                value_145 = value_144.get()
                                _stmt_stack[-1].append(value_145)
                                value_146 = len(value_145.cells)
                                value_147 = int(value_146) & ((1 << 64) - 1)
                                value_148 = float(value_147)
                                value_149 = local_t2p_l4210_8eb89fc7f6_14
                                value_150 = value_148 - value_149
                                value_151 = value_143 == value_150
                                if value_151:
                                    try:
                                        value_152 = local_t2p_l4218_9104195bbd_116
                                        value_153 = value_152 + "."
                                        local_t2p_l4218_9104195bbd_116 = value_153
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
                                value_154 = local_t2p_l4218_9104195bbd_116
                                value_155 = local_t2p_l4219_a4b7c02d16_133
                                value_156 = value_155 < 0.0
                                if value_156:
                                    value_157 = "0"
                                else:
                                    value_158 = local_t2p_l4217_2a4dca259f_112
                                    if value_158 is None:
                                        raise PortableFault(1, None)
                                    value_159 = value_158.get()
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = local_t2p_l4219_a4b7c02d16_133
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
                                    value_164 = value_163
                                    if math.isnan(value_164):
                                        value_164 = 0
                                    elif math.isinf(value_164):
                                        value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                                    else:
                                        value_164 = int(value_164)
                                    value_165 = int(value_164) & ((1 << 64) - 1)
                                    if value_165 < 0 or value_165 >= len("0123456789"):
                                        raise PortableFault(1, None)
                                    value_166 = _roots.keep("0123456789"[value_165])
                                    value_157 = value_166
                                value_167 = value_154 + value_157
                                local_t2p_l4218_9104195bbd_116 = value_167
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_168 = local_t2p_l4219_a4b7c02d16_133
                                value_169 = value_168 + 1.0
                                local_t2p_l4219_a4b7c02d16_133 = value_169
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
                value_170 = local_t2p_l4218_9104195bbd_116
                value_171 = value_170
                value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
                _stmt_stack[-1].append(value_172)
                state._heap.poll()
                _roots.operands[0].append(value_172)
                return value_172
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d = False
def fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d(state, local_t2p_l4226_8d368234c7_0, local_t2p_l4227_b88b0e01ce_1):
    "Generated function: fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d"
    global _linked_fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d = True
    with state._heap.frame(state, (local_t2p_l4226_8d368234c7_0, local_t2p_l4227_b88b0e01ce_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4227_b88b0e01ce_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l4228_d14ce1e9de_6 = value_6
                _roots.scopes[-1].append(local_t2p_l4228_d14ce1e9de_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_8 = local_t2p_l4228_d14ce1e9de_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, None)
                value_10 = value_9 == 3
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l4228_d14ce1e9de_6
                    if value_12.tag != 3:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    value_14 = local_t2p_l4228_d14ce1e9de_6
                    if value_14.tag != 3:
                        raise PortableFault(1, None)
                    value_15 = value_14._read(0)
                    value_16 = value_13 != value_15
                    value_11 = value_16
                value_17 = value_11
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _roots.operands[0].append(value_18)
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

_linked_fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de = False
def fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, local_t2p_l4303_c00054f792_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de"
    global _linked_fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de, unit_3d0c4d3b503e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de = True
    with state._heap.frame(state, (local_t2p_l4303_c00054f792_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4303_c00054f792_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l4304_86f08bc0e3_5 = value_5
                _roots.scopes[-1].append(local_t2p_l4304_86f08bc0e3_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l4304_86f08bc0e3_5
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l4304_86f08bc0e3_5
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                if value_13 is not None:
                    raise value_13
                value_14._cell(0).value = _storage._store_722c8d56560652(value_14._cell(0).value, value_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_19 = None
                try:
                    value_21 = local_t2p_l4304_86f08bc0e3_5
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                if value_19 is not None:
                    raise value_19
                value_20._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsArraySliceFrom_403486___0ac94593bb = False
def fn_t2p_rt_core_ts_jsArraySliceFrom_403486___0ac94593bb(state, local_t2p_l4305_3b4d08c942_0, local_t2p_l4306_2a80341208_1):
    "Generated function: fn_t2p_rt_core_ts_jsArraySliceFrom_403486___0ac94593bb"
    global _linked_fn_t2p_rt_core_ts_jsArraySliceFrom_403486___0ac94593bb, unit_51fda80c043a, unit_ac2a4879f67a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsArraySliceFrom_403486___0ac94593bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsArraySliceFrom_403486___0ac94593bb = True
    with state._heap.frame(state, (local_t2p_l4305_3b4d08c942_0, local_t2p_l4306_2a80341208_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4305_3b4d08c942_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5)
                local_t2p_l4307_437e88982c_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_8 = _Vector([], 0)
                        local_t2p_l4308_d3d6beabab_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l4308_d3d6beabab_8)
                    value_11 = value_10
                local_t2p_l4309_e1aa11c7e6_11 = value_11
                _roots.scopes[-1].append(local_t2p_l4309_e1aa11c7e6_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_13 = local_t2p_l4306_2a80341208_1.get()
                    local_t2p_l4310_dac793c51a_13 = value_13
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_15 = local_t2p_l4310_dac793c51a_13
                            value_16 = local_t2p_l4307_437e88982c_6
                            value_17 = value_15 < value_16
                            value_18 = value_17
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_18:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l4309_e1aa11c7e6_11
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l4305_3b4d08c942_0.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _storage._copy_722c8d56560652(value_21, False)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l4310_dac793c51a_13
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_23, value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = value_20.capacity
                                try:
                                    value_20.cells.append(_Cell(value_26))
                                    value_28 = len(value_20.cells)
                                    value_20.capacity = value_27 if value_28 <= value_27 else max(value_28, max(1, value_27 * 2))
                                    if value_20.capacity != value_27:
                                        value_20.owner = object()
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
                                value_29 = local_t2p_l4310_dac793c51a_13
                                value_30 = value_29 + 1.0
                                local_t2p_l4310_dac793c51a_13 = value_30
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
                value_31 = local_t2p_l4309_e1aa11c7e6_11
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_32)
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_2a0739b2f2 = False
def fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_2a0739b2f2(state, local_t2p_l4331_935fde7894_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_2a0739b2f2"
    global _linked_fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_2a0739b2f2, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_2a0739b2f2:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_2a0739b2f2 = True
    with state._heap.frame(state, (local_t2p_l4331_935fde7894_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l4332_0829010def_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l4332_0829010def_1
                            value_4 = state.global_t2p_rt_core_ts_realmEntryChecks_404689___7b8ae8923f.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = len(value_5.cells)
                            value_7 = int(value_6) & ((1 << 64) - 1)
                            value_8 = float(value_7)
                            value_9 = value_3 < value_8
                            value_10 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_10:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_11 = state.global_t2p_rt_core_ts_realmEntryChecks_404689___7b8ae8923f.get()
                                _stmt_stack[-1].append(value_11)
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                _stmt_stack[-1].append(value_12)
                                value_13 = local_t2p_l4332_0829010def_1
                                value_14 = value_13
                                if math.isnan(value_14):
                                    value_14 = 0
                                elif math.isinf(value_14):
                                    value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                                else:
                                    value_14 = int(value_14)
                                value_15 = int(value_14) & ((1 << 64) - 1)
                                if value_15 < 0 or value_15 >= len(value_12.cells):
                                    raise PortableFault(1, None)
                                value_16 = value_12.cells[value_15].get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l4331_935fde7894_0.get()
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_16.invoke(value_17)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_19 = local_t2p_l4332_0829010def_1
                                value_20 = value_19 + 1.0
                                local_t2p_l4332_0829010def_1 = value_20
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

def fn_t2p_rt_core_ts_t2p_static_fn_88351____013b16d2bf(state, local_t2p_l4365_e0c37aaae7_0, local_t2p_l4366_c156d70470_1, local_t2p_l4367_2e028d1c01_2, local_t2p_l4368_ff458be6b8_3):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_88351____013b16d2bf"
    with state._heap.frame(state, (local_t2p_l4365_e0c37aaae7_0, local_t2p_l4366_c156d70470_1, local_t2p_l4367_2e028d1c01_2, local_t2p_l4368_ff458be6b8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4365_e0c37aaae7_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l4366_c156d70470_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4367_2e028d1c01_2.get()
                _stmt_stack[-1].append(value_8)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_9 = value_5.invoke(value_7, value_8)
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

def fn_t2p_rt_core_ts_indexedCollections_28171__8583dd449d(state):
    "Generated function: fn_t2p_rt_core_ts_indexedCollections_28171__8583dd449d"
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

_linked_fn_t2p_rt_core_ts_stackSetter_107487___init_b7a5928cb7 = False
def fn_t2p_rt_core_ts_stackSetter_107487___init_b7a5928cb7(state):
    "Generated function: fn_t2p_rt_core_ts_stackSetter_107487___init_b7a5928cb7"
    global _linked_fn_t2p_rt_core_ts_stackSetter_107487___init_b7a5928cb7, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stackSetter_107487___init_b7a5928cb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stackSetter_107487___init_b7a5928cb7 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_bigintPrototype_139139____9e4cf0aefc = False
def fn_t2p_rt_core_ts_bigintPrototype_139139____9e4cf0aefc(state):
    "Generated function: fn_t2p_rt_core_ts_bigintPrototype_139139____9e4cf0aefc"
    global _linked_fn_t2p_rt_core_ts_bigintPrototype_139139____9e4cf0aefc, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_bigintPrototype_139139____9e4cf0aefc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_bigintPrototype_139139____9e4cf0aefc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_4, value_6)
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

_linked_fn_t2p_rt_core_ts_stringPrototype_158663____2224a5e35b = False
def fn_t2p_rt_core_ts_stringPrototype_158663____2224a5e35b(state):
    "Generated function: fn_t2p_rt_core_ts_stringPrototype_158663____2224a5e35b"
    global _linked_fn_t2p_rt_core_ts_stringPrototype_158663____2224a5e35b, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringPrototype_158663____2224a5e35b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringPrototype_158663____2224a5e35b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = ""
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(21, [value_7])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_4, value_9)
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

_linked_fn_t2p_rt_core_ts_t2p_top_275020_done___ini_f62903b1f3 = False
def fn_t2p_rt_core_ts_t2p_top_275020_done___ini_f62903b1f3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275020_done___ini_f62903b1f3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275020_done___ini_f62903b1f3, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275020_done___ini_f62903b1f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_275020_done___ini_f62903b1f3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_275020____23d441593d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_275534_done___ini_9ddaa7d40a = False
def fn_t2p_rt_core_ts_t2p_top_275534_done___ini_9ddaa7d40a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275534_done___ini_9ddaa7d40a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275534_done___ini_9ddaa7d40a, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275534_done___ini_9ddaa7d40a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_275534_done___ini_9ddaa7d40a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_275534____87e064a342(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_275650_done___ini_dac906b7ff = False
def fn_t2p_rt_core_ts_t2p_top_275650_done___ini_dac906b7ff(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275650_done___ini_dac906b7ff"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275650_done___ini_dac906b7ff, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275650_done___ini_dac906b7ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_275650_done___ini_dac906b7ff = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_275650____ec7f35689d(state)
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

_linked_fn_t2p_rt_core_ts_mapIteratorPrototype_2768_89ecd3a711 = False
def fn_t2p_rt_core_ts_mapIteratorPrototype_2768_89ecd3a711(state):
    "Generated function: fn_t2p_rt_core_ts_mapIteratorPrototype_2768_89ecd3a711"
    global _linked_fn_t2p_rt_core_ts_mapIteratorPrototype_2768_89ecd3a711, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_mapIteratorPrototype_2768_89ecd3a711:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_mapIteratorPrototype_2768_89ecd3a711 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_iteratorPrototype_66970___03d9f9f713.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_4, value_6)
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

def fn_t2p_rt_core_ts_realmJobCursor_404596___i_e9a6de5430(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_realmJobCursor_404596___i_e9a6de5430"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 0.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_408295_done___ini_9e7403445e = False
def fn_t2p_rt_core_ts_t2p_top_408295_done___ini_9e7403445e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408295_done___ini_9e7403445e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408295_done___ini_9e7403445e, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408295_done___ini_9e7403445e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_408295_done___ini_9e7403445e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_408295____dbf411c4ce(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_408502_done___ini_c09dfcbd3b = False
def fn_t2p_rt_core_ts_t2p_top_408502_done___ini_c09dfcbd3b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408502_done___ini_c09dfcbd3b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408502_done___ini_c09dfcbd3b, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408502_done___ini_c09dfcbd3b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_408502_done___ini_c09dfcbd3b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_408502____9ec0f891b9(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c29e2bd87d = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c29e2bd87d(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c29e2bd87d"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c29e2bd87d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c29e2bd87d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c29e2bd87d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77f6346a3d = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77f6346a3d(state) -> str:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77f6346a3d"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77f6346a3d, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77f6346a3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77f6346a3d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_indexedText_162159___init_3314aa08a6(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_04b7808e16 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_04b7808e16(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_04b7808e16"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_04b7808e16, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_04b7808e16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_04b7808e16 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_273758_done___ini_b9cc3dbc8e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_93bb2d1ad4 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_93bb2d1ad4(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_93bb2d1ad4"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_93bb2d1ad4, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_93bb2d1ad4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_93bb2d1ad4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_274285_done___ini_b0593c150c(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_462d3699fb = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_462d3699fb(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_462d3699fb"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_462d3699fb, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_462d3699fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_462d3699fb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_274967_done___ini_b3f497d2ad(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b39967c723 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b39967c723(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b39967c723"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b39967c723, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b39967c723:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b39967c723 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_275167_done___ini_38e5faba6a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_55eecdd5c8 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_55eecdd5c8(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_55eecdd5c8"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_55eecdd5c8, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_55eecdd5c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_55eecdd5c8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_realmEntryChecks_404689___0a07947b73(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fa954cfa99 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fa954cfa99(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fa954cfa99"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fa954cfa99, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fa954cfa99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fa954cfa99 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_realmExit_404749___initia_38df2d9ed7(state)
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
